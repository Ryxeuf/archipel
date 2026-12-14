import base64
import ocean
import passage
"""Small LAN playtest server. Run with Python 3.9 or later."""
import argparse
import hashlib
from http.cookies import SimpleCookie, CookieError
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import math
from pathlib import Path
import secrets
import sqlite3
import time
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
def connect(path):
    db = sqlite3.connect(path, timeout=8, isolation_level=None)
    db.row_factory = sqlite3.Row
    return db



def initialize(db):
    db.executescript("""
        PRAGMA journal_mode=WAL;
        CREATE TABLE IF NOT EXISTS voyagers(
            id INTEGER PRIMARY KEY, credential TEXT UNIQUE, revision INTEGER DEFAULT 0,
            state TEXT, seen REAL DEFAULT 0, presence TEXT, last_order TEXT, response TEXT);
        CREATE TABLE IF NOT EXISTS supplies(name TEXT PRIMARY KEY, quantity INTEGER);

        CREATE TABLE IF NOT EXISTS offers(
            id INTEGER PRIMARY KEY AUTOINCREMENT, seller INTEGER UNIQUE, port TEXT, price INTEGER);
        CREATE TABLE IF NOT EXISTS proceeds(seller INTEGER PRIMARY KEY, gold INTEGER);
        CREATE TABLE IF NOT EXISTS radio(id INTEGER PRIMARY KEY, captain INTEGER, body TEXT);
    """)
    ocean.initialize(db)
    passage.initialize(db,time.time())


def quantities(world):
    for group in world['chunks'].values():
        for place in group:
            if place.get('port'):
                for good in ('food','wood','iron'):
                    yield f"port:{place['id']}:{good}",place['stock'],good
    for place, cells in world['local'].items():
        for cell in cells:
            if cell['kind'] in ('tree','food'):
                yield f"land:{place}:{cell['x']}:{cell['y']}",cell,'qty'


def exchange(db,captain,world,data):
    ship = world['ship']
    port = world.get('playerScene')
    balance = db.execute("SELECT gold FROM proceeds WHERE seller=?", (captain,)).fetchone()
    gold = balance[0] if balance else 0
    db.execute("DELETE FROM proceeds WHERE seller=?", (captain,))
    food = 0
    order = data.get('exchange') or {}
    own = db.execute("SELECT * FROM offers WHERE seller=?",(captain,)).fetchone()
    if own and (port!=own['port'] or order.get('action')=='cancel'):
        db.execute("DELETE FROM offers WHERE seller=?",(captain,))
        food += 5
    book = []
    notice = ''
    if port in ocean.PORTS:
        if order.get('action')=='list' and not own:
            price = order.get('price')
            if type(price) is int and 1<=price<=999 and ship['inv']['food']>=5:
                db.execute("INSERT INTO offers(seller,port,price) VALUES(?,?,?)",(captain,port,price))
                food -= 5
            else:
                notice = 'Il faut cinq vivres et un prix de 1 à 999 PO.'
        if order.get('action')=='buy':
            sale = db.execute("SELECT * FROM offers WHERE id=? AND port=? AND seller<>?",
                              (order.get('id'),port,captain)).fetchone()
            if sale and ship['gold']>=sale['price'] and data.get('space'):
                db.execute("DELETE FROM offers WHERE id=?",(sale['id'],))
                db.execute("INSERT INTO proceeds VALUES(?,?)",(sale['seller'],sale['price']))
                food += 5
                gold -= sale['price']
            else:
                notice = 'Offre indisponible, or ou capacité insuffisants.'
        book = [dict(row) for row in db.execute("SELECT * FROM offers WHERE port=?",(port,))]
    ship['gold'] += gold
    ship['inv']['food'] += food
    return dict(gold=gold,food=food,book=book,notice=notice)


def synchronize(db, player, data, now):
    world = data['world']
    if world['seed'] != 'premiers-vents' or world['geography'] != 2:
        raise ValueError
    previous = json.loads(player['state']) if player['state'] else None
    baseline = {key:obj[field] for key,obj,field in quantities(previous)} if previous else {}
    captain = player['id']
    common = dict(db.execute("SELECT name,quantity FROM supplies"))
    updates = {}
    for key,obj,field in quantities(world):
        value = obj[field]
        if type(value) is not int or value < 0:
            raise ValueError
        initial = baseline.get(key, 3 if obj.get('kind')=='tree' else 2 if field=='qty' else value)
        current = common.get(key,initial)
        result = current + value - initial
        if result < 0:
            raise Conflict
        if result != common.get(key):
            db.execute("INSERT OR REPLACE INTO supplies VALUES(?,?)",(key,result))
        if result != value:
            updates[key] = result-value
        obj[field] = result
    fleet = db.execute("SELECT ships,hour FROM ocean").fetchone()
    world['npcs'] = json.loads(fleet['ships'])
    passage.checkpoint(db,captain,world,data,now)
    settlement = exchange(db,captain,world,data)
    ship = world['ship']
    presence = dict(id=captain,x=ship['x'],y=ship['y'],scene=world.get('playerScene'),pos=world.get('playerLocalPos'))
    peers = []
    for row in db.execute("SELECT presence FROM voyagers WHERE id<>? AND seen>? AND presence IS NOT NULL",(captain,now-7)):
        peer = json.loads(row[0])
        if math.hypot(peer['x']-ship['x'],peer['y']-ship['y']) <= 160:
            peers.append(peer)
    message = data.get('message')
    if message:
        db.execute("INSERT INTO radio(captain,body) VALUES(?,?)",(captain,message[:200]))
        db.execute("DELETE FROM radio WHERE id <= (SELECT MAX(id)-100 FROM radio)")
    messages = [dict(r) for r in db.execute("SELECT captain,body FROM (SELECT * FROM radio ORDER BY id DESC LIMIT 20) ORDER BY id")]
    db.execute("""UPDATE voyagers SET revision=revision+1,state=?,presence=?,seen=?,last_order=? WHERE id=?""",
               (json.dumps(world,separators=(',',':')),json.dumps(presence),now,data['order'],captain))
    result = dict(settlement=settlement,revision=player['revision']+1,updates=updates,hour=fleet["hour"],npcs=world['npcs'],peers=peers,messages=messages)


    db.execute("UPDATE voyagers SET response=? WHERE id=?",(json.dumps(result),captain))
    return result


class Conflict(Exception):
    pass


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, data, mime="application/json", token=None):
        body = json.dumps(data, ensure_ascii=False).encode() if mime == "application/json" else data
        self.send_response(status)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        if token:
            self.send_header("Set-Cookie", f"archipel_m1={token}; HttpOnly; SameSite=Strict; Secure; Path=/play; Max-Age=31536000")
        self.end_headers()
        self.wfile.write(body)

    def session(self, data=None, *, resume=False):
        cookie = SimpleCookie()
        try:
            cookie.load(self.headers.get("Cookie",""))
        except CookieError:
            pass
        token = cookie["archipel_m1"].value if "archipel_m1" in cookie else ""
        issued = None
        if not token:
            if data is not None or resume:
                return self.reply(401,{"error":"Session expirée"})
            issued = token = secrets.token_urlsafe(32)
        digest = hashlib.sha256(token.encode()).hexdigest()
        db = connect(self.server.database)
        try:
            db.execute("BEGIN IMMEDIATE")
            db.execute("INSERT OR IGNORE INTO voyagers(credential) VALUES(?)",(digest,))
            player = db.execute("SELECT * FROM voyagers WHERE credential=?",(digest,)).fetchone()
            if data is None:
                passage.catch_up(db,player['id'],time.time(),self.server.simulator,reconnect=True)
                player = db.execute("SELECT * FROM voyagers WHERE credential=?",(digest,)).fetchone()
                clock = db.execute("SELECT phase FROM passages WHERE captain=?",(player['id'],)).fetchone()
                boot = dict(phase=clock[0] if clock else 0,id=player["id"],revision=player["revision"],state=player["state"])
                if resume:
                    db.commit()
                    return self.reply(200,boot)
                encoded = base64.b64encode(json.dumps(boot).encode())
                body = (ROOT / "multiplayer/play.html").read_bytes().replace(b"__ARCH_BOOT__",encoded)
                body = body.replace(b"/*__SAILING_RULES__*/",(ROOT / "multiplayer/sailing.js").read_bytes())
            else:
                if not isinstance(data["order"],str):
                    raise ValueError
                if data["order"] == player["last_order"]:
                    body = json.loads(player["response"])
                elif data["revision"] != player["revision"]:
                    raise Conflict
                else:
                    body = synchronize(db,player,data,time.time())
            db.commit()
        except Conflict:
            return self.reply(409,{"error":"État modifié"})
        except (ValueError,TypeError,KeyError,AttributeError,OverflowError):
            return self.reply(400,{"error":"Partie invalide"})
        finally:
            db.close()
        self.reply(200,body,"text/html" if data is None else "application/json",issued)

    def authorized(self):
        supplied = self.headers.get("Authorization", "").encode("latin1")
        if secrets.compare_digest(supplied, self.server.authorization):
            return True
        self.send_response(401)
        self.send_header("WWW-Authenticate", 'Basic realm="Archipel"')
        self.end_headers()
        return False

    def do_GET(self):
        if not self.authorized():
            return
        path = urlsplit(self.path).path
        if path == "/api/resume":
            return self.session(resume=True)
        if path == "/":
            return self.session()
        self.reply(404,{})

    def do_POST(self):
        if not self.authorized():
            return
        if self.path != "/api/sync":
            return self.reply(404, {"error": "Adresse inconnue."})
        origin = self.headers.get("Origin")
        if origin and urlsplit(origin).netloc != self.headers.get("Host"):
            return self.reply(403, {"error": "Origine refusée."})
        try:
            length = int(self.headers.get("Content-Length", 0))
            if self.headers.get_content_type() != "application/json" or not 0 < length <= 8388608:
                raise ValueError
            payload = json.loads(self.rfile.read(length))
            if not isinstance(payload, dict):
                raise ValueError
        except (ValueError, UnicodeError):
            return self.reply(400, {"error": "Ordre illisible."})
        self.session(payload)


class WorldServer(ThreadingHTTPServer):
    next_tick = 0

    def server_close(self):
        super().server_close()
        if hasattr(self,"simulator"):
            self.simulator.close()

    def service_actions(self):
        now = time.time()
        if now < self.next_tick:
            return
        self.next_tick = now + 1
        db = connect(self.database)
        try:
            db.execute("BEGIN IMMEDIATE")
            ocean.tick(db,now)
            passage.run_due(db,now,self.simulator)
            db.commit()
        except sqlite3.OperationalError as error:
            print("Horloge en attente",error,flush=True)
        finally:
            db.close()


def make_server(address, database):
    db = connect(database)
    try:
        initialize(db)
    finally:
        db.close()
    server = WorldServer(address, Handler)
    key = Path(database).with_name("invitation")
    if not key.exists():
        with key.open("x") as stream:
            stream.write(secrets.token_urlsafe(18) + "\n")
    password = key.read_text().strip()
    if not password:
        raise ValueError("Invitation vide")
    server.authorization = b"Basic " + base64.b64encode(("capitaine:" + password).encode())
    server.simulator = passage.Simulator()
    server.database = database
    return server


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Archipel · première traversée partagée")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8080)
    parser.add_argument("--db", default=str(Path.home() / "archipel-m1.sqlite3"))
    args = parser.parse_args()
    with make_server((args.host, args.port), args.db) as server:
        print(f"Archipel écoute sur {args.host}:{args.port}", flush=True)
        server.serve_forever()
