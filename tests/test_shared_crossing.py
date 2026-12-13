"""End-to-end transactional checks using two independent HTTP sessions."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager, closing
from http.cookiejar import CookieJar
import json
from pathlib import Path
import sys
import tempfile
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import build_opener, HTTPCookieProcessor, Request
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'multiplayer'))
import server


@contextmanager
def serve(path):
    with server.make_server(('127.0.0.1', 0), path) as app:
        worker = threading.Thread(target=app.serve_forever)
        worker.start()
        try:
            yield 'http://127.0.0.1:' + str(app.server_port)
        finally:
            app.shutdown()
            worker.join()


def call(client, url, route, payload=None):
    req = Request(url + '/api/' + route, headers={'Content-Type': 'application/json'},
                  data=json.dumps(payload).encode() if payload is not None else None)
    try:
        with client.open(req) as res:
            return res.status, json.load(res)
    except HTTPError as err:
        with closing(err):
            return err.code, json.load(err)


class SharedCrossing(unittest.TestCase):
    def test_return_voyage(self):
        client = build_opener(HTTPCookieProcessor(CookieJar()))
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp)/'trade.db'
            with serve(db) as url, patch.object(server.time, 'time', return_value=server.time.time()) as clock:
                world = call(client,url,'join',{})[1]
                def order(action, **fields):
                    return call(client,url,'order',dict(action=action,revision=world['captain']['revision'],**fields))
                self.assertEqual(order('sell_food', total=45)[0],409)
                for action in ('sail','buy_food','sail'):
                    code, world = order(action,total=world['market']['total'])
                    self.assertEqual(code,200)
                    clock.return_value += 12
                    world=call(client,url,'state')[1]
                self.assertEqual(world['resale']['cost'],35)
                self.assertEqual(order('sell_food',total=44)[0],409)
                self.assertEqual(order('sell_food',total=45)[0],200)
                self.assertEqual(order('sell_food',total=45)[0],409)
            with serve(db) as url:
                world=call(client,url,'state')[1]
                self.assertEqual((world['resale']['stock'],world['resale']['lastMargin'],world['resale']['funds']), (5,10,355))
                self.assertEqual((world['captain']['cargo'],world['captain']['gold']), (18,130))

    def test_last_food_lot(self):
        clients = [build_opener(HTTPCookieProcessor(CookieJar())) for _ in range(2)]
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / 'market.db'
            with serve(db) as url:
                for client in clients:
                    world = call(client, url, 'join', {})[1]
                    payload = dict(action='buy_food', revision=0, total=world['market']['total'])
                    self.assertEqual(call(client, url, 'order', payload)[0], 409)
                    call(client, url, 'order', dict(action='sail', revision=0))
                # Set up one available lot after both ships have completed their voyage.
                with closing(server.connect(db)) as conn:
                    conn.execute('UPDATE warehouse SET food=5')
                    conn.execute('UPDATE captains SET arrival=1')
                quote = call(clients[0], url, 'state')[1]
                buy = dict(action='buy_food', revision=quote['captain']['revision'], total=quote['market']['total'])
                self.assertEqual(call(clients[0], url, 'order', dict(buy, total=1))[0], 409)
                with ThreadPoolExecutor(2) as pool:
                    results = list(pool.map(lambda c: call(c, url, 'order', buy)[0], clients))
                self.assertEqual(sorted(results), [200, 409])
                winner = results.index(200)
                self.assertEqual(call(clients[winner], url, 'order', buy)[0], 409)
            with serve(db) as url:
                for index, client in enumerate(clients):
                    world = call(client, url, 'state')[1]
                    paid = buy['total'] if index == winner else 0
                    self.assertEqual(world['captain']['gold'], 120-paid)
                    self.assertEqual(world['captain']['cargo'], 23 if paid else 18)
                    self.assertEqual(world['lastPurchase'], {'quantity': 5, 'total': paid} if paid else None)
                    self.assertEqual(world['food'], 0)
                with closing(server.connect(db)) as conn:
                    self.assertEqual(conn.execute('SELECT COUNT(*) FROM food_sales').fetchone()[0], 1)

    def test_market_limits_and_requote(self):
        client = build_opener(HTTPCookieProcessor(CookieJar()))
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / 'market.db'
            with serve(db) as url, closing(server.connect(db)) as conn:
                call(client, url, 'join', {})
                conn.execute("UPDATE captains SET port='p1', cargo=61")
                buy = dict(action='buy_food', total=35, revision=0)
                self.assertEqual(call(client, url, 'order', buy)[0], 409)
                conn.execute('UPDATE captains SET cargo=60,gold=34')
                self.assertEqual(call(client, url, 'order', buy)[0], 409)
                conn.execute('UPDATE captains SET gold=35')
                conn.execute('UPDATE warehouse SET food=40')
                self.assertEqual(call(client, url, 'order', buy)[0], 409)
                world = call(client, url, 'state')[1]
                self.assertEqual((world['food'], world['captain']['gold'], world['captain']['cargo']), (40,35,60))
                status, after = call(client, url, 'order', dict(buy, total=world['market']['total']))
                self.assertEqual(status, 200)
                self.assertEqual((after['food'],after['captain']['gold'],after['captain']['cargo']), (35,5,65))

    def test_manual_course(self):
        client = build_opener(HTTPCookieProcessor(CookieJar()))
        peer = build_opener(HTTPCookieProcessor(CookieJar()))
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / 'sea.db'
            with serve(db) as url, patch.object(server.time, 'time', return_value=1000) as clock:
                call(client, url, 'join', {})
                call(peer, url, 'join', {})
                def course(revision, x, y):
                    return call(client, url, 'order', dict(action='course', revision=revision, x=x, y=y))
                for x in (-1, 211, True, None, float('nan')):
                    self.assertEqual(course(0, x, 85)[0], 400)
                self.assertEqual(course(0, 200, 85)[0], 200)
                clock.return_value += 6
                self.assertEqual(call(peer, url, 'state')[1]['peers'], [])
                code, corrected = course(1, 124, 25)
                self.assertEqual(code, 200)
                self.assertAlmostEqual(corrected['x'], 124)
                self.assertAlmostEqual(corrected['y'], 85)
                self.assertEqual(course(1, 52, 85)[0], 409)
            with serve(db) as url, patch.object(server.time, 'time', return_value=1008):
                world = call(client, url, 'state')[1]
                self.assertAlmostEqual(world['x'], 124)
                self.assertAlmostEqual(world['y'], 61)
                self.assertEqual(world['goal'], {'x': 124, 'y': 25})
                code, stopped = call(client, url, 'order', dict(action='stop', revision=2))
                self.assertEqual(code, 200)
                self.assertIsNone(stopped['goal'])
            with serve(db) as url, patch.object(server.time, 'time', return_value=1030) as clock:
                anchored = call(client, url, 'state')[1]
                self.assertAlmostEqual(anchored['x'], 124)
                self.assertAlmostEqual(anchored['y'], 61)
                self.assertEqual(call(client, url, 'order', dict(action='deliver', revision=3))[0], 409)
                self.assertEqual(course(3, 54, 84)[0], 200)
                clock.return_value += 10
                self.assertEqual(call(client, url, 'state')[1]['captain']['port'], 'p0')
                self.assertEqual(len(call(peer, url, 'state')[1]['peers']), 1)

    def test_m1_migration(self):
        with tempfile.TemporaryDirectory() as tmp, closing(server.connect(Path(tmp)/'old.db')) as db:
            db.executescript("""CREATE TABLE captains(id INTEGER PRIMARY KEY, credential TEXT UNIQUE,
                port TEXT, target TEXT, arrival REAL, cargo INTEGER, gold INTEGER, contract TEXT, revision INTEGER);
                INSERT INTO captains VALUES(1,'old','p1','p0',100,13,170,'paid',4);""")
            server.initialize(db)
            server.initialize(db)
            row = db.execute('SELECT * FROM captains').fetchone()
            x, y = server.position(row, 100-server.DURATION/2)
            self.assertAlmostEqual(x, 102.5)
            self.assertAlmostEqual(y, 67)
            self.assertEqual((row['gold'], row['credential'], row['revision']), (170, 'old', 4))

    def test_delivery_and_restart(self):
        clients = [build_opener(HTTPCookieProcessor(CookieJar())) for _ in range(2)]
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / 'world.db'
            with serve(db) as url:
                ids = []
                for client in clients:
                    status, world = call(client, url, 'join', {})
                    self.assertEqual(status, 200)
                    ids.append(world['captain']['id'])
                    self.assertEqual(call(client, url, 'join', {})[1]['captain']['id'], ids[-1])
                    def order(action, rev):
                        return call(client, url, 'order', {'action': action, 'revision': rev})[0]
                    self.assertEqual(order('deliver', 0), 409)
                    self.assertEqual(order('accept', 0), 200)
                    self.assertEqual(order('sail', 1), 200)
                    self.assertEqual(order('deliver', 2), 409)
                self.assertNotEqual(*ids)
                with patch.object(server.time, 'time', return_value=server.time.time()+server.DURATION+2):
                    def deliver(client):
                        return call(client, url, 'order', {'action': 'deliver', 'revision': 3})[0]
                    with ThreadPoolExecutor(4) as pool:
                        results = list(pool.map(deliver, clients*2))
                    self.assertEqual(sorted(results), [200, 200, 409, 409])
            with serve(db) as url:
                for i, client in enumerate(clients):
                    status, world = call(client, url, 'state')
                    self.assertEqual(status, 200)
                    self.assertEqual(world['captain']['id'], ids[i])
                    self.assertEqual(world['captain']['port'], 'p1')
                    self.assertEqual(world['food'], 40)
                    self.assertEqual(world['captain']['gold'], 170)
                    self.assertEqual(world['captain']['cargo'], 13)
                    self.assertEqual(world['peers'][0]['id'], ids[1-i])


if __name__ == '__main__':
    unittest.main()
