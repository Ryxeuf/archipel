"""Loopback only, ephemeral database and independent browser cookies."""
import http.client
import json
from pathlib import Path
import subprocess
import tempfile
import threading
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
        assert request('/api/sync',first,order)[0] == 200
        assert resume(first)['revision'] > a['revision']
        assert resume(second)['revision'] == b['revision']
    finally:
        srv.shutdown()
        thread.join()
        srv.server_close()
