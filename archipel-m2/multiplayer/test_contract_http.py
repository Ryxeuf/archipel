"""Transport contracts: real HTTP orders and receipts on a restartable SQLite world."""
import copy
from concurrent.futures import ThreadPoolExecutor
import http.client
import json
from pathlib import Path
import subprocess
import tempfile
import threading
from unittest.mock import patch

from dev import PlayHandler
import server


def request(cookie='', payload=None, *, resume=False, expected=200):
    con=http.client.HTTPConnection('127.0.0.1', world.server_port, timeout=10)
    path='/api/sync' if payload is not None else '/api/resume' if resume else ''
    try:
        con.request('POST' if payload is not None else 'GET','/play'+path,
                    json.dumps(payload) if payload is not None else None,
                    {'Cookie':cookie,'Content-Type':'application/json'})
        r=con.getresponse()
        raw=r.read()
        assert r.status in (expected if isinstance(expected,tuple) else (expected,)),(r.status,raw[:160])
        return json.loads(raw) if path else r.getheader('Set-Cookie').split(';')[0]
    finally:
        con.close()


def packet(before,name,action=None,args=None,**extra):
    result=dict(order=name,revision=before['revision'],world=copy.deepcopy(before['world']),**extra)
    if action:
        result['crewOrders']=[dict(action=action,args=args or [])]
    return result


def sync(cookie,before,name,action=None,args=None,**extra):
    return request(cookie,packet(before,name,action,args,**extra))


def status(result,expected):
    decision,=result['contracts']
    assert decision['status']==expected,decision


def contract_state(result):
    return result['world']['contracts']


def balances(result):
    ship=result['world']['ship']
    return ship['gold'],copy.deepcopy(ship['inv'])


def stock(port,good):
    with server.connect(world.database) as db:
        return db.execute('SELECT quantity FROM supplies WHERE name=?',(f'port:{port}:{good}',)).fetchone()[0]


def fixture(result,captain,edit):
    # Only for legacy save and low cargo. Never rely on client-side credit creation.
    edit(result['world'])
    with server.connect(world.database) as db:
        # A player response is no longer a complete SQLite save.
        saved,receipt=map(json.loads, db.execute(
            'SELECT state,response FROM voyagers WHERE id=?',(captain,)).fetchone())
        edit(saved)
        edit(receipt['world'])
        db.execute('UPDATE voyagers SET state=?,response=? WHERE id=?',
                   (json.dumps(saved),json.dumps(receipt),captain))


def boot(cookie):
    resumed=request(cookie,resume=True)
    return dict(revision=resumed['revision'],world=json.loads(resumed['state']))


def start(cookie,name):
    return request(cookie,dict(order=name,revision=0,world=copy.deepcopy(initial)))


initial=json.loads(subprocess.check_output(['node','test_spawn.cjs'],cwd=Path(__file__).parent,timeout=10))
clock=1800000000
with patch('time.time',side_effect=lambda:clock), tempfile.TemporaryDirectory() as tmp:
    database=str(Path(tmp)/'contracts.sqlite')
    for stage in range(3):
        with server.make_server(('127.0.0.1',0),database) as world:
            world.RequestHandlerClass=PlayHandler
            thread=threading.Thread(target=world.serve_forever)
            thread.start()
            try:
                if stage==0:
                    a,b,legacy=(request() for _ in range(3))
                    forged=dict(origin='p0',destination='p0',good='food',qty=1,reward=9999)
                    initial['contracts']=dict(active=forged,completed={'p2':True})
                    first=start(a,'init-a')
                    second=start(b,'init-b')
                    initial['contracts']=dict(active=None,completed={})
                    assert not contract_state(first)['active'] and not contract_state(first)['completed']
                    offer=contract_state(first)['offer']
                    assert offer==dict(origin='p0',destination='p2',good='food',qty=5,reward=50),offer
                    invalid=sync(a,first,'invalid','acceptContract',[forged])
                    status(invalid,'invalid')
                    assert not contract_state(invalid)['active']
                    # A submitted snapshot cannot create, amend or complete a contract.
                    bad=packet(invalid,'fake','deliverContract')
                    bad['world']['contracts']=dict(active=forged,completed={})
                    before=balances(invalid); original_stock=stock('p0','food')
                    refused=request(a,bad)
                    status(refused,'inactive')
                    assert balances(refused)==before and stock('p0','food')==original_stock
                    untransmitted=packet(refused,'not-sent','acceptContract')
                    # Before validation the untransmitted order cannot change anything.
                    claimed=boot(a)
                    assert not contract_state(claimed)['active']
                    request(a,untransmitted,expected=409)
                    accept=packet(claimed,'accept','acceptContract')
                    accept['world']['contracts']['offer']=forged
                    accepted=request(a,accept)  # intentionally discard response on wire
                    status(accepted,'accepted')
                    assert contract_state(accepted)['active']==offer
                    assert balances(accepted)==before
                    # A different captain has his own contract, not a shared reservation.
                    other=sync(b,second,'accept-other','acceptContract')
                    status(other,'accepted')
                    assert contract_state(other)['active']==offer
                    old= start(legacy,'init-legacy')
                    legacy_contract=dict(origin='p0',destination='p1',good='food',qty=5,reward=50)
                    fixture(old,3,lambda w:w.update(contracts=dict(active=legacy_contract,completed={'p2':True})))
                elif stage==1:
                    a1=request(a,accept) # same receipt after server and Node restart
                    assert a1==accepted
                    old=boot(legacy)
                    old=sync(legacy,old,'legacy-resume')
                    assert contract_state(old)['active']==legacy_contract
                    assert contract_state(old)['completed']=={'p2':True}
                    # Legacy contract can be abandoned and reaccepted.
                    abandoned=sync(legacy,old,'abandon','abandonContract')
                    status(abandoned,'abandoned')
                    assert not contract_state(abandoned)['active'] and balances(abandoned)==balances(old)
                    reaccepted=sync(legacy,abandoned,'reaccept','acceptContract')
                    status(reaccepted,'accepted')
                    assert contract_state(reaccepted)['active']==offer
                    repeated=sync(a,a1,'accept-twice','acceptContract')
                    status(repeated,'active')
                    assert balances(repeated)==before
                    tampered=packet(repeated,'wrong-port','deliverContract')
                    tampered['world']['contracts']=dict(active=forged,completed={})
                    refused=request(a,tampered)
                    status(refused,'port')
                    assert balances(refused)==before and stock('p0','food')==original_stock
                    assert contract_state(refused)['active']==offer
                    fixture(refused,1,lambda w:w['ship']['inv'].update(food=3))
                    # Real market purchase, not a client-side addition.
                    # The normal price quote response provides the exact current amount.
                    quote=sync(a,refused,'quote','trade',['food','buy',0,'p0'])
                    price,=quote['market']
                    assert price['status']=='price'
                    purchased=sync(a,quote,'buy','trade',['food','buy',price['total'],'p0'])
                    assert purchased['market'][0]['status']=='done'
                    assert purchased['world']['ship']['inv']['food']==8
                    # Both captains take the ordinary manual route to the marked destination.
                    for cookie,state in ((a,purchased),(b,other)):
                        dest=next(p for p in state['world']['chunks']['0,0'] if p['id']==offer['destination'])
                        course=packet(state,'depart',helm=dict(kind='course',x=dest['x'],y=dest['y']))
                        course['world']['playerScene']=None
                        sailed=request(cookie,course)
                        assert sailed['world']['ship']['target'] and not sailed['notice']
                    clock+=20
                    at_a,at_b=boot(a),boot(b)
                    assert contract_state(at_a)['active']==contract_state(at_b)['active']==offer
                    assert at_a['world']['ship']['target'] is None
                    assert at_a['world']['ship']['x']==dest['x']
                    # Check insufficient cargo at the correct port, without side effects.
                    fixture(at_a,1,lambda w:w['ship']['inv'].update(food=4))
                    old_gold,old_inv=balances(at_a); before_stock=stock(dest['id'],'food')
                    insufficient=sync(a,at_a,'not-enough','deliverContract')
                    status(insufficient,'cargo')
                    assert balances(insufficient)==(old_gold,old_inv) and stock(dest['id'],'food')==before_stock
                    fixture(insufficient,1,lambda w:w['ship']['inv'].update(food=8))
                    # An old tab cannot abandon or deliver after a new revision claims the captain.
                    new=boot(a)
                    request(a,packet(insufficient,'old-tab','abandonContract'),expected=409)
                    request(a,packet(insufficient,'old-delivery','deliverContract'),expected=409)
                    invalid=sync(a,new,'forged-args','deliverContract',[forged])
                    status(invalid,'invalid')
                    assert balances(invalid)==balances(new)
                    untransmitted=packet(invalid,'lost-before','deliverContract')
                    new=boot(a)
                    assert balances(new)==balances(invalid)
                    request(a,untransmitted,expected=409)
                    delivery=packet(new,'deliver','deliverContract')
                    delivery['world']['contracts']['active'].update(reward=9999,qty=1)
                    # Other captain delivers concurrently against the same shared destination.
                    other_delivery=packet(at_b,'deliver-other','deliverContract')
                    before_a,before_b=balances(new),balances(at_b)
                    before_stock=stock(dest['id'],'food')
                    same_revision=copy.deepcopy(delivery)
                    same_revision['order']='simultaneous-tab'
                    # Different orders from the same captain and same revision race;
                    # exactly one is processed. The other captain remains independent.
                    with ThreadPoolExecutor(max_workers=3) as pool:
                        results=list(pool.map(lambda item:request(item[0],item[1],expected=item[2]),
                            [(a,delivery,(200,409)),(a,same_revision,(200,409)),(b,other_delivery,200)]))
                    assert sum('error' in result for result in results[:2])==1
                    index=0 if 'error' not in results[0] else 1
                    delivery=(delivery,same_revision)[index]
                    done,done_b=results[index],results[2]
                    for result,(gold,inv) in ((done,before_a),(done_b,before_b)):
                        status(result,'delivered')
                        assert balances(result)==(gold+offer['reward'],{**inv,'food':inv['food']-5})
                        assert contract_state(result)['active'] is None
                        assert contract_state(result)['completed']['p0'] is True
                        assert contract_state(result)['lastDelivery']==offer
                    assert stock(dest['id'],'food')==before_stock+10
                else:
                    # Lost committed response: persisted receipt and completion survive restart.
                    assert request(a,delivery)==done
                    assert request(b,other_delivery)==done_b
                    current=boot(a)
                    assert contract_state(current)['lastDelivery']==offer
                    assert balances(current)==balances(done)
                    duplicate=packet(current,'repeat-delivery','deliverContract')
                    duplicate['world']['contracts']=dict(active=forged,completed={})
                    rejected=request(a,duplicate)
                    status(rejected,'inactive')
                    assert balances(rejected)==balances(done)
                    assert stock(dest['id'],'food')==before_stock+10
                    assert contract_state(rejected)['completed']['p0'] is True
                    print('Contract authority, legacy, independent captains, stock, retry, concurrency and restart PASS')
            finally:
                world.shutdown()
                thread.join()
