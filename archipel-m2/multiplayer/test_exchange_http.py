"""One shared lot, two buyers, retry and resume through the local /play routes."""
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


def request(path, cookie="", payload=None, expected=200):
    con = http.client.HTTPConnection("127.0.0.1", world.server_port, timeout=10)
    try:
        body = json.dumps(payload) if payload is not None else None
        con.request("POST" if body else "GET", "/play" + path, body,
                    {"Cookie": cookie, "Content-Type": "application/json"})
        response = con.getresponse()
        data = response.read()
        assert response.status in (expected if isinstance(expected,tuple) else (expected,)), (path, response.status, data[:150])
        if not path:
            return response.getheader("Set-Cookie").split(";")[0]
        return json.loads(data)
    finally:
        con.close()


def sync(cookie, order, previous=None, **extra):
    packet = dict(order=order, revision=previous["revision"] if previous else 0,
                  world=previous["world"] if previous else initial, **extra)
    return request("/api/sync", cookie, packet)


def balance(state):
    ship = state["ship"]
    return ship["gold"], ship["inv"]["food"]


with tempfile.TemporaryDirectory() as tmp:
    initial = json.loads(subprocess.check_output(
        ["node", "test_spawn.cjs"], cwd=Path(__file__).parent, timeout=10))
    with server.make_server(("127.0.0.1", 0), str(Path(tmp) / "world.sqlite")) as world:
        world.RequestHandlerClass = PlayHandler
        thread = threading.Thread(target=world.serve_forever)
        thread.start()
        try:
            seller, buyer, other = (request("") for _ in range(3))
            listing = sync(seller, "list", exchange=dict(action="list", price=25))
            assert balance(listing["world"]) == (120, 13)
            first, second = sync(buyer, "start"), sync(other, "start")
            offer, = first["settlement"]["book"]
            assert second["settlement"]["book"] == [offer]
            purchase = dict(action="buy", id=offer["id"])
            paid = sync(buyer, "buy", first, exchange=purchase)
            assert balance(paid["world"]) == (95, 23)
            assert sync(buyer, "buy", first, exchange=purchase) == paid
            refused = sync(other, "buy", second, exchange=purchase)
            assert refused["settlement"]["notice"] and not refused["settlement"]["book"]
            assert balance(refused["world"]) == (120, 18)
            credit = sync(seller, "collect", listing)
            assert credit["settlement"]["gold"] == 25
            assert sync(seller, "next", credit)["settlement"]["gold"] == 0
            for cookie, expected in ((seller, (145, 13)), (buyer, (95, 23)), (other, (120, 18))):
                saved = request("/api/resume", cookie)
                assert balance(json.loads(saved["state"])) == expected
            request("/api/sync", buyer, dict(order="old", revision=paid["revision"],
                                             world=paid["world"]), expected=409)
            print("Shared lot, retry, settlement and resume PASS")
        finally:
            world.shutdown()
            thread.join()


# Market orders use an explicit total and port from the displayed quote.
def market_trade(cookie, before, order, side, total, good='wood', port='p0'):
    return sync(cookie, order, before,
                crewOrders=[dict(action='trade', args=[good,side,total,port])])


def market_stock(result, good='wood'):
    return next(port['stock'][good] for chunk in result['world']['chunks'].values()
                for port in chunk if port['id']=='p0')


def wood_balance(result):
    ship=result['world']['ship']
    return ship['gold'],ship['inv']['wood']


def assert_market(result, status, stock, gold, wood, total=None):
    decision,=result['market']
    assert decision['status']==status, decision
    if total is not None:
        assert decision['total']==total, decision
    assert market_stock(result)==stock, market_stock(result)
    assert wood_balance(result)==(gold,wood), wood_balance(result)


with patch('time.time', return_value=1800000000), tempfile.TemporaryDirectory() as tmp:
    with server.make_server(('127.0.0.1', 0), str(Path(tmp) / 'market.sqlite')) as world:
        world.RequestHandlerClass=PlayHandler
        thread=threading.Thread(target=world.serve_forever)
        thread.start()
        try:
            a,b=request(''),request('')
            first,second=sync(a,'start'),sync(b,'start')
            assert market_stock(first)==market_stock(second)==30
            paid=market_trade(a,first,'buy','buy',55)
            assert wood_balance(paid)==(65,9)
            stale=market_trade(b,second,'stale','buy',55)
            assert_market(stale,'price',25,120,4,60)
            assert_market(paid,'done',25,65,9,55)
            assert market_trade(b,second,'stale','buy',55)==stale
            confirmed=market_trade(b,stale,'confirm','buy',60)
            assert_market(confirmed,'done',20,60,9,60)
            assert market_trade(b,stale,'confirm','buy',60)==confirmed

            # Sales use the same live pricing rule and also require confirmation.
            stale_sale=market_trade(a,paid,'stale-sale','sell',40)
            assert_market(stale_sale,'price',20,65,9,45)
            sold=market_trade(a,stale_sale,'sell','sell',45)
            assert_market(sold,'done',25,110,4,45)
            assert market_trade(a,stale_sale,'sell','sell',45)==sold
            assert sold['world']['stats']['trades']==2
            assert confirmed['world']['stats']['trades']==1

            bad_port=market_trade(b,confirmed,'wrong-port','buy',60,port='p1')
            assert_market(bad_port,'unavailable',25,60,9)
            no_goods=market_trade(b,bad_port,'empty-cargo','sell',0,good='iron')
            assert_market(no_goods,'cargo',25,60,9)

            def set_stock(quantity):
                with server.connect(world.database) as db:
                    db.execute("UPDATE supplies SET quantity=? WHERE name='port:p0:wood'",(quantity,))

            set_stock(5)
            poor=market_trade(b,no_goods,'poor','buy',130)
            assert_market(poor,'gold',5,60,9,130)

            # Seed balances directly in the test database, not through browser state.
            def fixture(cookie, previous, captain, gold, iron=0):
                state=sync(cookie,'fixture-'+str(previous['revision']),previous)
                ship=state['world']['ship']
                ship['gold']=gold
                ship['inv']['iron']=iron
                with server.connect(world.database) as db:
                    # Change only the test balances, preserving the private atlas.
                    db.execute('''UPDATE voyagers SET
                        state=json_set(state,'$.ship.gold',?,'$.ship.inv.iron',?),
                        response=json_set(response,'$.world.ship.gold',?,'$.world.ship.inv.iron',?)
                        WHERE id=?''',(gold,iron,gold,iron,captain))
                return state

            full=fixture(b,poor,2,250,65)
            refused=market_trade(b,full,'full','buy',130)
            assert_market(refused,'capacity',5,250,9,130)
            assert refused['world']['ship']['inv']['iron']==65

            states=[sold,refused]
            for turn in ((0,1),(1,0),None):
                set_stock(5)
                before=[fixture(cookie,state,i+1,250)
                        for i,(cookie,state) in enumerate(zip((a,b),states))]
                def last(i):
                    return market_trade((a,b)[i],before[i],
                                        'last-'+str(before[i]['revision']),'buy',130)
                if turn is None:
                    with ThreadPoolExecutor(max_workers=2) as pool:
                        states=list(pool.map(last,(0,1)))
                else:
                    states=[None,None]
                    for i in turn:
                        states[i]=last(i)
                    assert states[turn[0]]['market'][0]['status']=='done'
                assert sorted(state['market'][0]['status'] for state in states)==['done','stock']
                assert sum(wood_balance(state)[0] for state in states)==370
                assert sum(wood_balance(state)[1] for state in states)==5+sum(
                    wood_balance(state)[1] for state in before)
                assert all(market_stock(state)==0 for state in states)
                with server.connect(world.database) as db:
                    assert db.execute("SELECT quantity FROM supplies WHERE name='port:p0:wood'").fetchone()[0]==0
                for i,state in enumerate(states):
                    assert last(i)==state
                    assert state['world']['stats']['trades']==before[i]['world']['stats']['trades']+(
                        state['market'][0]['status']=='done')

            for cookie,state in zip((a,b),states):
                saved=request('/api/resume',cookie)
                assert json.loads(saved['state'])['ship']==state['world']['ship']
                request('/api/sync',cookie,dict(order='old',revision=state['revision'],
                                                world=state['world']),expected=409)
            print('Market quotes, purchase, sale, stock, funds, hold, replay and resume PASS')
        finally:
            world.shutdown()
            thread.join()


# A discarded HTTP response must not be required to recover a committed balance.
# Reopen the same SQLite file and Node simulator, with the original cookie.
with patch('time.time', return_value=1800000000), tempfile.TemporaryDirectory() as tmp:
    database=str(Path(tmp)/'restart.sqlite')
    for restarted in (False, True):
        with server.make_server(('127.0.0.1',0), database) as world:
            world.RequestHandlerClass=PlayHandler
            thread=threading.Thread(target=world.serve_forever)
            thread.start()
            try:
                if not restarted:
                    cookie,other=request(''),request('')
                    first=sync(cookie,'restart-start')
                    other_first=sync(other,'other-start')
                    # The purchase is not transmitted yet; a resume must be unchanged.
                    before=request('/api/resume',cookie)
                    assert wood_balance(dict(world=json.loads(before['state'])))==(120,4)
                    buy=dict(order='lost-buy',revision=before['revision'],
                             world=json.loads(before['state']),
                             crewOrders=[dict(action='trade',args=['wood','buy',55,'p0'])])
                    request('/api/sync',cookie,buy)  # discard committed response
                else:
                    paid=request('/api/sync',cookie,buy)
                    assert_market(paid,'done',25,65,9,55)
                    assert paid['world']['stats']['trades']==1
                    # Another captain changes the common stock while this one is absent.
                    assert_market(market_trade(other,other_first,'other-buy','buy',60),
                                  'done',20,60,9,60)
                    boot=request('/api/resume',cookie)
                    again=request('/api/resume',cookie)
                    assert boot['id']==again['id'] and boot['state']==again['state']
                    assert market_stock(dict(world=json.loads(boot['state'])))==20
                    assert wood_balance(dict(world=json.loads(boot['state'])))==(65,9)
                    request('/api/sync',cookie,buy,expected=409)
                    sale=dict(order='lost-sale',revision=again['revision'],
                              world=json.loads(again['state']),
                              crewOrders=[dict(action='trade',args=['wood','sell',45,'p0'])])
                    request('/api/sync',cookie,sale)
                    # Refresh is a new revision. Neither replay nor a different order
                    # from the previous tab may debit or credit the captain again.
                    resumed=request('/api/resume',cookie)
                    state=json.loads(resumed['state'])
                    assert wood_balance(dict(world=state))==(110,4)
                    assert state['stats']['trades']==2
                    request('/api/sync',cookie,sale,expected=409)
                    request('/api/sync',cookie,{**sale,'order':'old-tab'},expected=409)
                    assert json.loads(request('/api/resume',cookie)['state'])==state
                    # Two tabs submit different orders at the same revision.
                    latest=request('/api/resume',cookie)
                    packet=dict(revision=latest['revision'],world=json.loads(latest['state']),
                                crewOrders=[dict(action='trade',args=['wood','buy',60,'p0'])])
                    with ThreadPoolExecutor(max_workers=2) as pool:
                        results=list(pool.map(lambda order:request('/api/sync',cookie,
                            dict(packet,order=order),expected=(200,409)),('tab-a','tab-b')))
                    accepted,=[r for r in results if 'world' in r]
                    assert_market(accepted,'done',20,50,9,60)
                    assert accepted['world']['stats']['trades']==3
                    assert sum('error' in r for r in results)==1
                    print('Restart, lost receipts, shared stock and stale revisions PASS')
            finally:
                world.shutdown()
                thread.join()
