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
