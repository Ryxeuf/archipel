"""A v2 database upgrades in place and switches to v3 only via archived reset."""
import copy
import http.client
import json
from pathlib import Path
import subprocess
import tempfile
import threading
from unittest.mock import patch

import server
import ocean
from dev import PlayHandler

clock=1800000000
initial=json.loads(subprocess.check_output(['node','test_spawn.cjs'],cwd=Path(__file__).parent,timeout=10))

def request(path,cookie='',payload=None,admin=False,expected=200,origin=None):
    con=http.client.HTTPConnection('127.0.0.1',srv.server_port,timeout=15)
    headers={'Cookie':cookie,'Content-Type':'application/json'}
    if admin: headers['Authorization']=srv.admin_auth.decode()
    if origin: headers['Origin']=origin
    try:
        con.request('GET' if payload is None else 'POST',path,json.dumps(payload) if payload is not None else None,headers)
        r=con.getresponse()
        raw=r.read()
        assert r.status==expected,(path,r.status,raw[:200])
        if path=='/play':
            return r.getheader('Set-Cookie').split(';')[0]
        return json.loads(raw) if raw else {}
    finally:
        con.close()

def sync(cookie,before,order,action=None,**extra):
    packet=dict(world=copy.deepcopy(before['world']),revision=before['revision'],order=order,**extra)
    if action: packet['crewOrders']=[dict(action=action,args=[])]
    return request('/play/api/sync',cookie,packet)

def boot(cookie):
    resumed=request('/play/api/resume',cookie)
    assert resumed['geography']==3
    return dict(revision=resumed['revision'],world=json.loads(resumed['state']))

def start(cookie):
    w=copy.deepcopy(initial)
    w.update(geography=3,seed='forged-client',density=3,spacing=80)
    resumed=request('/play/api/resume',cookie)
    assert resumed['state'] is None and resumed['geography']==3
    return request('/play/api/sync',cookie,dict(world=w,revision=resumed['revision'],order='start'))

with patch('time.time',side_effect=lambda:clock), tempfile.TemporaryDirectory() as tmp:
    dbpath=str(Path(tmp)/'world.db')
    # Schema exactly as #135, no configuration columns.
    with server.connect(dbpath) as db:
        db.execute("CREATE TABLE world_settings(id INTEGER PRIMARY KEY,seed TEXT NOT NULL,generation INTEGER NOT NULL)")
        db.execute("INSERT INTO world_settings VALUES(1,'old-seed',7)")
    for stage in range(2):
        with server.make_server(('127.0.0.1',0),dbpath) as srv:
            srv.RequestHandlerClass=PlayHandler
            t=threading.Thread(target=srv.serve_forever)
            t.start()
            try:
                if stage==0:
                    admin_state=request('/admin/state',admin=True)
                    assert admin_state['settings']==dict(seed='old-seed',generation=7,geography=2,density=2,spacing=100,secondsPerHour=4)
                    assert admin_state['ports']['p1']['x']==153
                    old=request('/play')
                    assert request('/play/api/resume',old)['geography']==2
                    previous=request('/play/api/sync',old,dict(world=initial,revision=0,order='v2-start'))
                    assert previous['world']['geography']==2
                    cfg=dict(seed='v3-test',geography=3,density=1,spacing=125)
                    preview=dict(preview=True,scope='regional',**cfg)
                    request('/admin/state',payload=preview,expected=401)
                    request('/admin/state',payload=preview,admin=True,origin='https://invalid.example',expected=403)
                    request('/admin/state',payload={**preview,'spacing':200},admin=True,expected=400)
                    atlas=request('/admin/state',payload=preview,admin=True)
                    assert atlas==request('/admin/state',payload=preview,admin=True)
                    assert request('/admin/state',admin=True)['settings']==admin_state['settings']
                    with server.connect(dbpath) as db:
                        assert db.execute('SELECT count(*) FROM voyagers WHERE state IS NOT NULL').fetchone()[0]==1
                    payload=dict(reset='REINITIALISER',generation=7,**cfg)
                    result=request('/admin/state',payload=payload,admin=True)
                    assert result['settings']['geography']==3
                    assert Path(tmp,result['backup']).exists()
                    with server.connect(Path(tmp,result['backup'])) as archive:
                        assert server.world_settings(archive)['geography']==2
                        oldstate=json.loads(archive.execute('SELECT state FROM voyagers WHERE id=1').fetchone()[0])
                        assert oldstate['geography']==2 and oldstate['seed']=='old-seed'
                    request('/play/api/sync',old,dict(world=previous['world'],revision=previous['revision'],order='stale-v2'),expected=409)
                    ports={p['id']:p for p in atlas['places'] if p['port'] and not p['outpost']}
                    actual=request('/admin/state',admin=True)
                    for pid,p in ports.items():
                        assert (actual['ports'][pid]['x'],actual['ports'][pid]['y'])==(p['x'],p['y'])
                    for ship in actual['ships']:
                        assert (ship['x'],ship['y'])==(ports[ship['at']]['x'],ports[ship['at']]['y'])
                    a,b=old,request('/play')
                    first,second=start(a),start(b)
                    for state in (first,second):
                        assert not {'seed','density','spacing'}&state['world'].keys()
                        assert {p['id'] for group in state['world']['chunks'].values() for p in group}=={'p0'}
                    accepted=sync(a,first,'accept','acceptContract')
                    other=sync(b,second,'accept','acceptContract')
                    contract=accepted['world']['contracts']['active']
                    assert contract and other['world']['contracts']['active']==contract
                    dest=ports[contract['destination']]
                    for cookie,state in ((a,accepted),(b,other)):
                        points={p['id']:p for group in state['world']['chunks'].values() for p in group}
                        assert set(points)=={'p0',dest['id']}
                        assert (points[dest['id']]['x'],points[dest['id']]['y'])==(dest['x'],dest['y'])
                        state['world']['playerScene']=None
                        sailed=sync(cookie,state,'sail',helm=dict(kind='course',x=dest['x'],y=dest['y']))
                        assert not sailed['notice'],sailed['notice']
                        assert sailed['world']['ship']['target']['x']==dest['x']
                        assert sailed['world']['ship']['target']['y']==dest['y']
                    clock+=140
                else:
                    # Both players resume an actual long crossing after service restart.
                    for cookie in (a,b):
                        state=boot(cookie)
                        ship=state['world']['ship']
                        assert ship['target'] is None and (ship['x'],ship['y'])==(dest['x'],dest['y']),ship
                        gold=ship['gold']
                        before=ship['inv'][contract['good']]
                        assert before>=5
                        delivered=sync(cookie,state,'deliver','deliverContract')
                        assert delivered['contracts'][0]['status']=='delivered'
                        assert delivered['world']['ship']['gold']==gold+contract['reward']
                        assert delivered['world']['ship']['inv'][contract['good']]==before-5
                        repeated=sync(cookie,delivered,'repeat','deliverContract')
                        assert repeated['contracts'][0]['status']=='inactive'
                        assert repeated['world']['ship']['gold']==gold+contract['reward']
                    # Ordinary safety return, with food and earnings remaining.
                    state=boot(a)
                    state['world']['playerScene']=None
                    sailed=sync(a,state,'return',helm=dict(kind='course',id='p0'))
                    assert not sailed['notice'] and sailed['world']['ship']['target']['portId']=='p0'
                    clock+=140
                    home=boot(a)['world']['ship']
                    assert home['target'] is None and (home['x'],home['y'])==(52,85)
                    assert home['gold']>=120+contract['reward'] and home['inv']['food']>0
                    with server.connect(dbpath) as db:
                        assert ocean.founding_ports(*ocean.configuration(db))=={pid:(p['x'],p['y'],ocean.PORTS[pid][2]) for pid,p in ports.items()}
                        for row in db.execute('SELECT state FROM voyagers WHERE state IS NOT NULL'):
                            w=json.loads(row[0])
                            assert (w['seed'],w['density'],w['spacing'])==('v3-test',1,125)
                            for group in w['chunks'].values():
                                for p in group:
                                    expected={q['id']:q for q in atlas['places']}.get(p['id'])
                                    if expected: assert (p['x'],p['y'])==(expected['x'],expected['y'])
            finally:
                srv.shutdown();t.join()
print('V3 migration, admin preview and reset, private atlas, two captains, restart and delivery PASS')
