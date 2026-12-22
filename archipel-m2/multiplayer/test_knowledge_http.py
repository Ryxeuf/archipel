"""Two independent cookies, real M2 simulator, HTTP and SQLite, controlled time."""
import base64
import copy
import http.client
import json
from pathlib import Path
import subprocess
import tempfile
import threading
from unittest.mock import patch

from dev import PlayHandler
import server


class Quiet(PlayHandler):
    def log_message(self, *args):
        pass


def request(cookie='', payload=None, path='/play'):
    con = http.client.HTTPConnection('127.0.0.1', world.server_port, timeout=10)
    try:
        con.request('POST' if payload else 'GET', '/play/api/sync' if payload else path,
                    json.dumps(payload) if payload else None,
                    {'Cookie': cookie, 'Content-Type': 'application/json'})
        response = con.getresponse()
        raw = response.read()
        assert response.status == 200, (response.status, raw[:200])
        if not payload and path == '/play':
            for private in (b'premiers-vents', b'|chunk|', b'|archipelago|', b'|outpost-block|'):
                assert private not in raw
            boot = json.loads(base64.b64decode(raw.split(b"JSON.parse(atob('")[1].split(b"'")[0]))
            return boot, response.getheader('Set-Cookie')
        assert b'premiers-vents' not in raw
        return json.loads(raw)
    finally:
        con.close()


def places(w):
    return {p['id']: p for group in w['chunks'].values() for p in group}


def private_world(captain):
    with server.connect(database) as db:
        return json.loads(db.execute('SELECT state FROM voyagers WHERE id=?', (captain,)).fetchone()[0])


class Captain:
    def __init__(self):
        boot, cookie = request()
        assert boot['state'] is None
        self.id = boot['id']
        self.cookie = cookie.split(';')[0]
        self.revision = 0
        self.w = copy.deepcopy(legacy)

    def sync(self, *actions, helm=None):
        self.packet = dict(order=str(self.revision), revision=self.revision, world=copy.deepcopy(self.w),
                           crewOrders=[dict(action=a[0], args=a[1:]) for a in actions], helm=helm)
        self.result = request(self.cookie, self.packet)
        self.revision = self.result['revision']
        self.w = self.result['world']
        assert 'seed' not in self.w
        return self.result['notice']

    def resume(self, page=False):
        boot = request(self.cookie)[0] if page else request(self.cookie, path='/play/api/resume')
        assert boot['id'] == self.id
        self.revision, self.w = boot['revision'], json.loads(boot['state'])
        assert 'seed' not in self.w

    def sail(self, destination):
        self.w['playerScene'] = None
        assert not self.sync(helm=dict(kind='course', id=destination['id'], x=999, y=-999))
        target = self.w['ship']['target']
        assert target and all(target[k] == destination[k] for k in ('x', 'y')), target

    def arrive(self, point, seconds=30):
        global clock
        clock += seconds
        self.resume()
        ship = self.w['ship']
        assert ship['target'] is None and all(ship[k] == point[k] for k in ('x', 'y')), ship


def only_home(w):
    assert set(places(w)) == {'p0'} and w['seen'] == {'p0': True}
    assert set(w['chunks']) == {'0,0'} and set(w['local']) <= {'p0'}
    assert 'destination' not in w['missions'][0]
    assert not w['adventure']['treasure'] and not w['combat']['target']
    assert all((n['x']-52)**2+(n['y']-85)**2 <= 65**2 and n['target'] in (None,'p0') for n in w['npcs'])
    assert 'harbor:' not in json.dumps(w)


legacy = json.loads(subprocess.check_output(['node', 'test_spawn.cjs'], cwd=Path(__file__).parent))
clock = 1800000000
with tempfile.TemporaryDirectory() as tmp, patch('time.time', side_effect=lambda: clock):
    database = str(Path(tmp) / 'maps.sqlite')
    for stage in range(2):
        with server.make_server(('127.0.0.1', 0), database) as world:
            world.RequestHandlerClass = Quiet
            thread = threading.Thread(target=world.serve_forever, kwargs={'poll_interval': .05})
            thread.start()
            try:
                if stage == 0:
                    a, b = Captain(), Captain()
                    # First packet can even be an unfiltered old client snapshot.
                    b.w['adventure'].update(stage='treasure', treasure={'id': 'i2'})
                    b.w['missions'][0]['status'] = 'accepted'
                    b.w['seen']['i2'] = True
                    b.w['cartography']['purchased']['i2'] = True
                    b.w['chunks']['-3,1'] = []
                    assert not b.sync()
                    only_home(b.w)
                    assert '-3,1' not in private_world(b.id)['chunks']
                    assert request(b.cookie, b.packet) == b.result
                    b.resume(page=True)
                    only_home(b.w)
                    b.resume()
                    only_home(b.w)
                    # Injected marker + remote sectors cannot authorize a named course.
                    b.w['playerScene'] = None
                    b.w['seed'] = 'client-chosen'
                    b.w['ship'].update(x=209, y=90, gold=9000)
                    b.w['missions'] = [dict(status='accepted', destination=dict(id='i2', x=1, y=2))]
                    b.w['combat'].update(stage='tracking', target=dict(id='i2', x=1, y=2))
                    b.w['adventure'].update(stage='treasure', treasure=dict(id='i2'))
                    b.w['chunks'].update({'-3,1': [], '900,900': []})
                    b.w['seen']['i2'] = True
                    b.w['cells']['999,999'] = 1
                    assert b.sync(helm=dict(kind='course', id='i2')) == 'Destination inconnue.'
                    only_home(b.w)
                    assert b.w['ship']['gold'] == 120 and b.w['ship']['x'] == 52
                    assert private_world(b.id)['seed'] == legacy['seed']
                    assert '999,999' not in b.w['cells']
                    assert {'-3,1','900,900'}.isdisjoint(private_world(b.id)['chunks'])
                    assert not a.sync(('buyChart',))
                    assert a.w['cartography']['purchased'] == {'i0': True}
                    assert not a.w['cartography']['surveyed'].get('i0')
                    assert a.w['cells'] == b.w['cells'] and a.w['ship']['gold'] == 102
                    cliff = places(a.w)['i0']
                    home = places(a.w)['p0']
                    navigator = next(p for p in a.w['hirePools']['p0']['people'] if p['skills']['navigation'] >= 60)
                    assert not a.sync(('recruit', navigator['id']), ('setRole', navigator['id'], 'navigation'))
                    a.sail(cliff)
                    a.arrive(cliff)
                    assert a.w['cartography']['surveyed']['i0']
                    a.w['playerScene'] = 'i0'
                    assert not a.sync()
                    assert not b.sync()
                    only_home(b.w)
                    # i0 is ~71 units away. No coordinates beyond the initial sight of 65.
                    for sample in (b.result, request(b.cookie, path='/play/api/positions')):
                        assert sample['peers'] == []
                    assert not b.sync(helm=dict(kind='course', x=cliff['x'], y=cliff['y']))
                    b.arrive(cliff)
                    assert not a.sync() and not b.sync()
                    for sample in (b.result, request(b.cookie, path='/play/api/positions')):
                        peer, = sample['peers']
                        assert peer['id'] == a.id and peer['scene'] is None and peer['pos'] is None
                    a.sail(home)
                    a.arrive(home)
                    assert places(b.w)['i0'] == cliff and not b.w['cartography']['purchased']
                    assert not a.sync() and a.w['contracts']['offer']
                    assert not a.sync(('acceptContract',))
                    delivery = places(a.w)[a.w['contracts']['active']['destination']]
                    assert delivery['id'] not in a.w['seen'] and 'stock' not in delivery
                    a.sail(delivery)
                    assert not a.sync(helm={'kind':'stop'})
                    assert not a.sync(('acceptMaritimeMission','beyond-known-waters'),('startAdventure',))
                    mission = a.w['missions'][0]['destination']
                    assert mission['id'] not in a.w['seen'] and 'stock' not in places(a.w)[mission['id']]
                    a.sail(mission)
                    assert not a.sync(helm={'kind':'stop'})
                    assert not a.sync(('recoverWreck',))
                    assert a.w['adventure']['stage'] == 'wreck'
                    wreck = a.w['adventure']['wreck']
                    a.sail(wreck)
                    a.arrive(wreck, 100)
                    assert not a.sync(('recoverWreck',))
                    reef = a.w['adventure']['treasure']
                    assert reef['name'] == 'Récif des Sables 150', reef
                    assert reef['id'] not in a.w['seen'] and reef['id'] not in a.w['local']
                    assert '-3,1:0' not in places(a.w)
                    a.sail(reef)
                else:
                    # Restart HTTP, Node and the SQLite connection during the voyage.
                    assert request(a.cookie, a.packet) == a.result
                    a.resume(page=True)
                    assert a.w['cartography']['surveyed']['i0'] and a.w['cartography']['purchased']['i0']
                    assert a.w['ship']['target']['adventureId'] == reef['id']
                    a.arrive(reef, 60)
                    assert a.w['cartography']['surveyed'][reef['id']]
                    b.resume()
                    assert places(b.w)['i0'] == cliff and reef['id'] not in places(b.w)
                    assert 'harbor:' not in json.dumps(b.w)
                    assert not b.w['cartography']['purchased']

                    # A pre-release SQLite state and unfiltered receipt, with a remote
                    # lane, local preview and offer. Neither may leak on first read.
                    old = Captain()
                    saved = copy.deepcopy(legacy)
                    secret = saved['missions'][0]['destination']['id']
                    saved['local'][secret] = [{'kind':'grass','qty':0,'x':0,'y':0}]
                    saved['economy']['ledger']['p0'] = [
                        dict(merchantId='regional:p0|'+secret, counterpart=secret, good='food', qty=5)]
                    saved['economy']['ships'] = [
                        dict(id='regional:p0|'+secret, ends=['p0',secret], target=secret,
                             at=None, x=52, y=85, name='Test', goods='food', qty=5)]
                    saved['ship']['gold'] = 1
                    saved['time'] = a.w['time']
                    receipt = dict(world=saved, revision=1, peers=[])
                    with server.connect(database) as db:
                        db.execute('''UPDATE voyagers SET state=?, response=?, revision=1,
                                   last_order='old' WHERE id=?''',
                                   (json.dumps(saved), json.dumps(receipt), old.id))
                    replay = request(old.cookie, dict(order='old',revision=0))
                    only_home(replay['world'])
                    assert len(replay['world']['economy']['ships']) == 1
                    old.resume(page=True)
                    only_home(old.w)
                    old.w['ship']['gold'] = 100
                    assert not old.sync(('buyChart',))
                    only_home(old.w)
                    assert old.w['ship']['gold'] == 1
                    assert secret in private_world(old.id)['local']
                    # Market stocks refresh on resume. The complete geography stays fixed.
                    def geography(state):
                        return {key:[{k:v for k,v in p.items() if k != 'stock'} for p in group]
                                for key,group in state['chunks'].items()}
                    assert geography(private_world(old.id)) == geography(saved)
            finally:
                world.shutdown()
                thread.join()
print('Personal HTTP charts, forged sectors, markers, purchases, voyages and restart PASS')
