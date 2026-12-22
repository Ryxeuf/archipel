"""Real HTTP, independent sessions, controlled clock and a disposable shared SQLite file."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager, closing
import copy
from http.client import HTTPConnection
import json
from pathlib import Path
import subprocess
import tempfile
import threading
from unittest.mock import patch

import server
from dev import PlayHandler


class Quiet(PlayHandler):
    def log_message(self, *args):
        pass


@contextmanager
def running():
    with server.make_server(('127.0.0.1', 0), database) as srv:
        srv.RequestHandlerClass = Quiet
        thread = threading.Thread(target=srv.serve_forever, kwargs=dict(poll_interval=.05))
        thread.start()
        try:
            yield srv
        finally:
            srv.shutdown()
            thread.join()


def http(path, cookie='', data=None, status=200, admin=False):
    with closing(HTTPConnection('127.0.0.1', world.server_port, timeout=10)) as con:
        headers = {'Cookie': cookie, 'Content-Type': 'application/json'}
        if admin:
            headers['Authorization'] = world.admin_auth.decode()
        con.request('GET' if data is None else 'POST', path,
                    None if data is None else json.dumps(data), headers)
        res = con.getresponse()
        raw = res.read()
        assert res.status == status, (path, res.status, raw[:200])
        if path == '/play':
            return res.getheader('Set-Cookie').split(';')[0]
        return json.loads(raw) if raw else None


class Captain:
    def __init__(self):
        self.cookie = http('/play')
        self.revision = 0
        self.w = copy.deepcopy(initial)
        self.sync()
        self.id = http('/play/api/resume', self.cookie)['id']
        self.resume()

    def resume(self):
        boot = http('/play/api/resume', self.cookie)
        assert boot['id'] == self.id
        self.revision = boot['revision']
        self.w = json.loads(boot['state'])

    def sync(self, **args):
        self.packet = dict(order=str(self.revision), revision=self.revision,
                           world=copy.deepcopy(self.w), **args)
        result = self.retry()
        self.revision, self.w = result['revision'], result['world']
        return result

    def retry(self):
        return http('/play/api/sync', self.cookie, self.packet)

    def deal(self, action, **args):
        return self.sync(exchange=dict(action=action, **args))['settlement']

    def balance(self):
        ship = self.w['ship']
        return (ship['gold'], *(ship['inv'][k] for k in ('food','wood','iron')))

    def seed(self, **items):
        with closing(server.connect(database)) as db:
            state = json.loads(db.execute('SELECT state FROM voyagers WHERE id=?',(self.id,)).fetchone()[0])
            state['ship']['inv'].update(items)
            db.execute('UPDATE voyagers SET state=? WHERE id=?',(json.dumps(state),self.id))
        self.resume()


def parallel(first, second):
    barrier = threading.Barrier(2)
    def race(task):
        barrier.wait(timeout=5)
        return task()
    with ThreadPoolExecutor(2) as pool:
        return list(pool.map(race, (first,second)))


def totals():
    return tuple(map(sum, zip(*(p.balance() for p in (a,b,c)))))


initial = json.loads(subprocess.check_output(['node','test_spawn.cjs'],cwd=Path(__file__).parent))
clock = 1800000000
with tempfile.TemporaryDirectory() as tmp, patch('time.time', side_effect=lambda:clock):
    database = str(Path(tmp)/'world.db')
    # Legacy M2 has a fixed lot and a global radio table without audience data.
    with closing(server.connect(database)) as db:
        db.executescript('''
            CREATE TABLE offers(id INTEGER PRIMARY KEY AUTOINCREMENT, seller INTEGER UNIQUE, port TEXT, price INTEGER);
            INSERT INTO offers(seller,port,price) VALUES(7,'p0',12);
            CREATE TABLE radio(id INTEGER PRIMARY KEY,captain INTEGER,body TEXT);
            INSERT INTO radio(captain,body) VALUES(7,'legacy');
        ''')
        server.initialize(db)
        assert tuple(db.execute('SELECT good,qty,price FROM offers').fetchone())==('food',5,12)
        db.execute('DELETE FROM offers')
    with running() as world:
        a,b = Captain(),Captain()
        assert a.id != b.id
        line = '<img src=x onerror=alert(1)>'
        first = a.sync(message=line,captain=b.id)
        assert first['peers'][0]['scene']=='p0'
        assert set(first['peers'][0])=={'id','x','y','scene','pos','radio'}
        assert a.retry()==first
        with closing(server.connect(database)) as db:
            assert all(line not in row[0] for row in db.execute('SELECT response FROM voyagers'))
        received = b.sync()['messages']
        assert len(received)==1 and received[0]['body']==line and received[0]['captain']==a.id
        c = Captain()
        assert not c.sync()['messages']  # no retroactive audience
        mid = received[0]['id']
        assert 'indisponible' in c.sync(report=mid)['radioNotice']
        assert 'signalé' in b.sync(report=mid)['radioNotice']
        http('/admin/state',data={'remove':mid},status=401)
        assert http('/admin/state',admin=True)['messages'][0]['reported']
        http('/admin/state',data={'remove':mid},admin=True)
        assert not b.retry()['messages'] and not a.retry()['messages']
        for invalid in (' ','a'*201,123,['x'],'hi\nCap. 5','\u202e'):
            result = a.sync(message=invalid)
            assert result['radioNotice'] and not result['messages']
        for i in range(3):
            assert len(a.sync(message=str(i))['messages'])==i+1
        assert 'Patientez' in a.sync(message='spam')['radioNotice']
        clock+=11
        b.sync()
        assert not c.sync()['messages']
        for i in range(26):
            clock+=11
            b.sync()
            for j in range(4):
                result = a.sync(message=f'{i}/{j}')
        assert len(result['messages'])==20
        with closing(server.connect(database)) as db:
            assert db.execute('SELECT COUNT(*) FROM radio').fetchone()[0]==100
        assert len(b.sync()['messages'])==20
        clock+=301
        assert not a.sync()['messages']
        c.resume()
        c.sync()
        c.resume()
        c.sync()
        assert [p['id'] for p in a.sync()['peers']]==[c.id]
        c.w['playerScene']=None
        c.sync(helm=dict(kind='course',x=190,y=85))
        clock+=15
        c.resume()
        assert not c.sync()['peers']
        b.sync()
        assert [p['id'] for p in a.sync(message='Au quai')['peers']]==[b.id]
        assert not c.sync()['messages'] and not http('/play/api/positions',c.cookie)['peers']
        assert c.w['seen']!=a.w['seen']
        c.sync(helm=dict(kind='course',id='p0'))
        clock+=20
        c.resume()
        c.w['playerScene']='p0'
        assert not c.sync()['messages']
        b.sync()
        assert len(a.sync()['peers'])==2
        print('Scoped presence, identity, audience, retry, moderation, retention PASS')

        for args in (dict(good='iron',qty=1),dict(good='gold'),dict(qty=True),dict(qty=-2),
                     dict(qty=0),dict(qty=1.5),dict(qty=100),dict(qty=19),dict(seller=b.id)):
            assert not a.deal('list',price=25,**args)['book']
        for price in (-1,0,False,1.2,1000):
            assert not a.deal('list',price=price)['book']
        a.w['ship']['inv'].update(iron=90,wood=500,food=800,fasteners=10)
        assert not a.deal('list',price=1,qty=5,good='wood')['book']
        assert a.balance()==(120,18,4,0) and a.w['ship']['inv']['fasteners']==0
        lot, = a.deal('list',price=130,qty=3,good='wood')['book']
        key = lot['id']
        assert a.balance()==(120,18,1,0)
        assert a.retry()['settlement']['book']==[lot]
        assert a.deal('list',price=1,qty=1)['book']==[lot]
        assert a.deal('buy',id=key)['book']==[lot]
        b.w['ship']['gold']=0
        for forged in (dict(price=1),dict(qty=50),dict(good='iron'),dict(seller=c.id)):
            assert b.deal('buy',id=key,**forged)['book']==[lot]
        assert b.balance()[0]==120
        b.w['ship']['gold']=10000
        assert 'Or insuffisant' in b.deal('buy',id=key)['notice']
        assert a.deal('cancel',id=key+1)['book']==[lot]
        a.deal('cancel',id=key)
        assert a.balance()==b.balance()==(120,18,4,0)
        a.seed(iron=6)
        b.seed(wood=47, iron=0)
        iron, = a.deal('list',price=20,qty=3,good='iron')['book']
        b.w['ship']['construction'].update(owned=['cargo'],hull='cargo')
        b.w['ship']['upgrades']['cargo']=2
        b.w['ship']['inv']['wood']=0
        full = b.sync(space=True,exchange=dict(action='buy',id=iron['id']))
        assert 'cale' in full['settlement']['notice']
        assert b.balance()==(120,18,47,0)
        b.seed(wood=4)
        b.w['playerScene']=None
        assert not b.deal('buy',id=iron['id'])['book']
        b.w['playerScene']='p0'
        b.sync()
        initialTotals = (360,54,12,6)
        clock+=10  # disconnected seller. Escrow remains a public lot at this port.
        buy = lambda p:p.deal('buy',id=iron['id'])
        results = parallel(lambda:buy(b),lambda:buy(c))
        assert sorted(r['gold'] for r in results)==[-20,0]
        winner = b if b.balance()[0]==100 else c
        assert winner.balance()==(100,18,4,3)
        lost = winner.packet
        print('Simultaneous buyers and seller offline PASS')
    with running() as world:
        assert winner.retry()['settlement']['gold']==-20
        for p in (a,b,c):
            p.resume()
            p.sync()
        assert totals()==initialTotals and a.balance()==(140,18,4,3)
        http('/play/api/sync',winner.cookie,lost,status=409)
        for turn in range(4):
            lot, = a.deal('list',price=3,good='wood',qty=1)['book']
            sales = parallel(lambda:a.deal('cancel',id=lot['id']),lambda:b.deal('buy',id=lot['id']))
            assert bool(sales[0]['changes']) != bool(sales[1]['changes'])
            assert a.sync()['settlement']['book']==[]
            assert totals()==initialTotals
        lot, = b.deal('list',price=5)['book']
        b.w['playerScene']=None
        assert b.sync()['settlement']['changes']=={'food':5}
        assert not a.deal('buy',id=lot['id'])['changes']
        assert totals()==initialTotals
        # A reserved lot still occupies space, including for a concurrent market order.
        b.seed(wood=47, iron=0)
        b.w['playerScene']='p0'
        lot, = b.deal('list',price=10)['book']
        other, = [r for r in a.deal('list',price=1)['book'] if r['seller']==a.id]
        assert 'cale' in b.deal('buy',id=other['id'])['notice']
        with closing(server.connect(database)) as db:
            db.execute("UPDATE supplies SET quantity=50 WHERE name='port:p0:wood'")
        quote=b.sync(crewOrders=[dict(action='trade',args=['wood','buy',None,'p0'])])['market'][0]
        result=b.sync(crewOrders=[dict(action='trade',args=['wood','buy',quote['total'],'p0'])])
        assert result['market'][0]['status']=='capacity',result['market']
        assert b.deal('cancel',id=lot['id'])['changes']=={'food':5}
        assert b.balance()[1:]==(18,47,0)
        # Funds and capacity are checked after other server orders in the same commit.
        c.seed(wood=42,iron=0)
        combined=c.sync(crewOrders=[dict(action='trade',args=['wood','buy',quote['total'],'p0'])],
                        exchange=dict(action='buy',id=other['id']))
        assert combined['market'][0]['status']=='done'
        assert 'cale' in combined['settlement']['notice'] and c.balance()[1:]==(18,47,0)
        assert not combined['settlement']['changes']
        print('Restart, single payment, stale order, cancellations, hold reservation PASS')
