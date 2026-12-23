"""Loopback only, ephemeral database and independent browser cookies."""
import http.client
import json
from pathlib import Path
import subprocess
import tempfile
import threading
from unittest.mock import patch
import server

def request(path, headers=None, data=None):
    con = http.client.HTTPConnection('127.0.0.1', srv.server_port, timeout=10)
    try:
        con.request('GET' if data is None else 'POST', path,
                    None if data is None else json.dumps(data),
                    {'Content-Type':'application/json', **(headers or {})})
        response = con.getresponse()
        return response.status, response.headers, response.read()
    finally:
        con.close()

with tempfile.TemporaryDirectory() as tmp:
    srv = server.make_server(('127.0.0.1', 0), tmp+'/world.db')
    thread = threading.Thread(target=srv.serve_forever)
    thread.start()
    try:
        status, headers, body = request('/')
        assert status == 200 and 'WWW-Authenticate' not in headers, 'Player access still requires invitation'
        assert b'playHud' in body and not Path(tmp,'invitation').exists()
        first = {'Cookie':headers['Set-Cookie'].split(';')[0]}
        second = {'Cookie':request('/')[1]['Set-Cookie'].split(';')[0]}
        def resume(h):
            code, _, raw = request('/api/resume', h)
            assert code == 200
            return json.loads(raw)
        a, b = resume(first), resume(second)
        assert a['id'] != b['id']
        for route in ('/admin','/admin/state'):
            assert request(route, first)[0] == 401
            assert request(route, {'Authorization':srv.admin_auth.decode()})[0] == 200
        assert request('/api/sync', {**first,'Origin':'https://example.invalid'}, {})[0] == 403
        assert request('/api/sync', first, {})[0] != 200
        world = json.loads(subprocess.check_output(['node','test_spawn.cjs'],cwd=Path(__file__).parent,timeout=10))
        world['playerScene'] = None
        world.pop('cells')
        order = dict(world=world,order='one',revision=0,fogDelta=True,helm=dict(kind='course',x=245,y=85))
        # Cached Basic credentials must not turn a public game into a login prompt.
        cached = {**first,'Authorization':srv.admin_auth.decode()}
        assert request('/',cached)[0] == 200
        assert request('/api/art/harbor.webp',cached)[0] == 200
        assert resume(cached)['id'] == a['id']
        assert request('/',{**first,'Authorization':'Basic invalid'})[0] == 200
        assert request('/admin/state',{**first,'Authorization':'Basic invalid'})[0] == 401
        assert request('/api/sync',cached,order)[0] == 200
        assert resume(first)['revision'] > a['revision']
        assert resume(second)['revision'] == b['revision']
        # Reset is an authenticated, same-origin operation with explicit confirmation
        # and a compare-and-swap generation; it preserves a coherent archive.
        admin = {'Authorization':srv.admin_auth.decode()}
        def settings():
            return json.loads(request('/admin/state',admin)[2])['settings']
        assert settings()==dict(seed='premiers-vents',generation=0,geography=2,density=2,spacing=100,secondsPerHour=4)
        payload=dict(reset='REINITIALISER',generation=0,seed='nouvel-archipel')
        assert request('/admin/state',first,payload)[0]==401
        assert request('/admin/state',{**admin,'Origin':'https://example.invalid'},payload)[0]==403
        assert request('/admin/state',admin,{**payload,'reset':'oui'})[0]==400
        assert request('/admin/state',admin,{**payload,'seed':'../fuite'})[0]==400
        # Backup failure cannot mutate the live database.
        with patch.object(server.tempfile,'mkstemp',side_effect=OSError('disk full')):
            assert request('/admin/state',admin,payload)[0]==500
        assert settings()['generation']==0
        # Insert shared values to check they are archived and no longer live.
        with server.connect(srv.database) as db:
            db.execute("INSERT INTO supplies VALUES('test-reset',7)")
            db.execute("INSERT INTO proceeds VALUES(?,19)",(a['id'],))
            db.execute("INSERT INTO offers(seller,port,price,good,qty) VALUES(?,?,?,?,?)",
                       (a['id'],'p0',12,'wood',5))
            db.execute("INSERT INTO radio(captain,body) VALUES(?,?)",(a['id'],'test'))
            old = db.execute("SELECT revision,state FROM voyagers WHERE id=?",(a['id'],)).fetchone()
        code,_,raw=request('/admin/state',admin,payload)
        assert code==200,raw
        result=json.loads(raw)
        archive=Path(tmp,result['backup'])
        assert archive.is_file() and archive.stat().st_mode & 0o077 == 0
        with server.connect(archive) as db:
            assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
            assert db.execute("SELECT quantity FROM supplies WHERE name='test-reset'").fetchone()[0]==7
            assert db.execute("SELECT gold FROM proceeds WHERE seller=?",(a['id'],)).fetchone()[0]==19
            assert tuple(db.execute("SELECT revision,state FROM voyagers WHERE id=?",(a['id'],)).fetchone())==tuple(old)
        with server.connect(srv.database) as db:
            for table in ('passages','offers','proceeds','radio'):
                assert db.execute('SELECT count(*) FROM '+table).fetchone()[0]==0
            assert not db.execute("SELECT 1 FROM supplies WHERE name='test-reset'").fetchone()
            assert db.execute("SELECT count(*) FROM voyagers WHERE state IS NOT NULL").fetchone()[0]==0
            assert db.execute("SELECT revision FROM voyagers WHERE id=?",(a['id'],)).fetchone()[0]==old['revision']+1
        assert settings()['seed']=='nouvel-archipel'
        assert settings()['generation']==1
        assert request('/admin/state',admin,payload)[0]==409
        assert request('/api/sync',first,{**order,'revision':old['revision'],'order':'ancien'})[0]==409
        new=resume(first)
        assert new['id']==a['id'] and new['state'] is None
        neworder={**order,'revision':new['revision'],'order':'nouveau','helm':None}
        code,_,raw=request('/api/sync',first,neworder)
        assert code==200,raw[:200]
        assert b'nouvel-archipel' not in raw
        with server.connect(srv.database) as db:
            state=json.loads(db.execute("SELECT state FROM voyagers WHERE id=?",(a['id'],)).fetchone()[0])
            assert state['seed']=='nouvel-archipel'
            server.initialize(db)
            assert server.world_settings(db)['seed']=='nouvel-archipel'

    finally:
        srv.shutdown()
        thread.join()
        srv.server_close()
