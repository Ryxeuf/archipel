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
PORTS = {"p0": {"name": "Port-Libre", "x": 52, "y": 85},
         "p1": {"name": "Boisvert", "x": 153, "y": 49}}
SPEED = 12
DURATION = math.dist((52, 85), (153, 49)) / SPEED
FREIGHT, REWARD = 5, 50
HOLD_CAPACITY = 65


def connect(path):
    db = sqlite3.connect(path, timeout=8, isolation_level=None)
    db.row_factory = sqlite3.Row
    return db


def initialize(db):
    db.executescript("""
        PRAGMA journal_mode=WAL;
        CREATE TABLE IF NOT EXISTS port_returns (
            captain INTEGER NOT NULL, purchase_revision INTEGER NOT NULL,
            proceeds INTEGER NOT NULL, PRIMARY KEY(captain,purchase_revision)
        );
        CREATE TABLE IF NOT EXISTS captains (
            id INTEGER PRIMARY KEY, credential TEXT NOT NULL UNIQUE,
            port TEXT NOT NULL DEFAULT 'p0', target TEXT, arrival REAL,
            cargo INTEGER NOT NULL DEFAULT 18, gold INTEGER NOT NULL DEFAULT 120,
            contract TEXT NOT NULL DEFAULT 'available', revision INTEGER NOT NULL DEFAULT 0
        );
        CREATE TABLE IF NOT EXISTS warehouse (id INTEGER PRIMARY KEY CHECK(id=1), food INTEGER NOT NULL);
        INSERT OR IGNORE INTO warehouse VALUES(1,30);
        CREATE TABLE IF NOT EXISTS food_sales (
            captain INTEGER NOT NULL, revision INTEGER NOT NULL, quantity INTEGER NOT NULL,
            total INTEGER NOT NULL, sold_at REAL NOT NULL, PRIMARY KEY(captain, revision)
        );
    """)

    # Keep existing credentials, cargo, revision and absolute arrival times from M1.
    db.execute("BEGIN IMMEDIATE")
    if "x" not in {row["name"] for row in db.execute("PRAGMA table_info(captains)")}:
        for column in ("x REAL NOT NULL DEFAULT 52", "y REAL NOT NULL DEFAULT 85",
                       "goal_x REAL", "goal_y REAL"):
            db.execute("ALTER TABLE captains ADD COLUMN " + column)
        for key, port in PORTS.items():
            db.execute("UPDATE captains SET x=?, y=? WHERE port=?", (port["x"], port["y"], key))
            db.execute("UPDATE captains SET goal_x=?, goal_y=? WHERE target=?", (port["x"], port["y"], key))
    db.commit()


def position(row, now):
    x, y = row["x"], row["y"]
    if row["target"] is None:
        return x, y
    dx, dy = row["goal_x"] - x, row["goal_y"] - y
    duration = math.hypot(dx, dy) / SPEED
    fraction = min(1, max(0, 1 - (row["arrival"] - now) / duration)) if duration else 1
    return x + fraction * dx, y + fraction * dy


class Rejection(Exception):
    def __init__(self, status, message):
        self.status, self.message = status, message


def plot_course(db, player, now, coordinates):
    if any(type(value) not in (int, float) or not 0 <= value <= limit
           for value, limit in zip(coordinates, (210, 125))):
        raise Rejection(400, "Choisis une destination dans les limites de la carte.")
    gx, gy = coordinates
    target = "sea"
    for key, port in PORTS.items():
        if math.hypot(gx - port["x"], gy - port["y"]) <= 5:
            gx, gy, target = port["x"], port["y"], key
            break
    x, y = position(player, now)
    distance = math.hypot(gx - x, gy - y)
    if distance < 0.01:
        raise Rejection(409, "Tu es déjà à cette position.")
    db.execute("""UPDATE captains SET x=?,y=?,port='sea',goal_x=?,goal_y=?,target=?,arrival=?
                  WHERE id=?""", (x, y, gx, gy, target, now + distance / SPEED, player["id"]))


def market_offer(player, stock):
    # Same food base price, scarcity curve, markup and lot size as the solo market.
    base = 5
    price = min(base * 3, max(base * .45, base * math.sqrt(40 / max(1, stock))))
    total = FREIGHT * math.ceil(price * 1.12)
    if player["target"] or player["port"] != "p1":
        reason = "Accoste à Boisvert pour acheter."
    elif stock < FREIGHT:
        reason = "Stock épuisé. Une livraison peut réapprovisionner le marché."
    elif player["gold"] < total:
        reason = "Or insuffisant pour ce lot."
    elif player["cargo"] + FREIGHT > HOLD_CAPACITY:
        reason = "La cale manque de place pour ce lot."
    else:
        reason = ""
    return {"quantity": FREIGHT, "total": total, "reason": reason}


def buy_food(db, player, quoted_total, now):
    stock = db.execute("SELECT food FROM warehouse WHERE id=1").fetchone()[0]
    offer = market_offer(player, stock)
    if offer["reason"]:
        raise Rejection(409, offer["reason"])
    if type(quoted_total) is not int or quoted_total != offer["total"]:
        raise Rejection(409, "Le prix a changé. Vérifie le nouveau tarif avant d’acheter.")
    db.execute("UPDATE warehouse SET food=food-? WHERE id=1", (FREIGHT,))
    db.execute("UPDATE captains SET cargo=cargo+?, gold=gold-? WHERE id=?",
               (FREIGHT, quoted_total, player["id"]))
    db.execute("INSERT INTO food_sales(captain,revision,quantity,total,sold_at) VALUES(?,?,?,?,?)",
               (player["id"], player["revision"], FREIGHT, quoted_total, now))


def return_offer(db, player):
    lots, spent = db.execute("SELECT COUNT(*), COALESCE(SUM(proceeds),0) FROM port_returns").fetchone()
    stock = lots * FREIGHT
    price = FREIGHT * max(2, 9 - stock // 10)
    lot = db.execute("""SELECT revision,total FROM food_sales s WHERE captain=? AND NOT EXISTS
                        (SELECT 1 FROM port_returns r WHERE r.captain=s.captain
                         AND r.purchase_revision=s.revision) ORDER BY revision LIMIT 1""",
                     (player["id"],)).fetchone()
    last = db.execute("""SELECT r.proceeds-s.total FROM port_returns r JOIN food_sales s
                         ON s.captain=r.captain AND s.revision=r.purchase_revision
                         WHERE r.captain=? ORDER BY s.revision DESC LIMIT 1""", (player["id"],)).fetchone()
    if spent + price > 400:
        reason = "Budget de Port-Libre épuisé."
    elif player["target"] or player["port"] != "p0":
        reason = "Accoste à Port-Libre pour revendre."
    elif lot is None or player["cargo"] < FREIGHT:
        reason = "Achète un lot à Boisvert pour le revendre."
    else:
        reason = ""
    return {"price": price, "stock": stock, "cost": lot["total"] if lot else None,
            "lot": lot["revision"] if lot else None, "lastMargin": last[0] if last else None,
            "reason": reason, "funds": 400-spent}


def command(db, player, payload, now):
    action, revision = payload.get("action"), payload.get("revision")
    if type(revision) is not int or revision != player["revision"]:
        raise Rejection(409, "La situation a changé. Vérifie ton carnet.")
    port, target, contract = player["port"], player["target"], player["contract"]
    if target and action not in ("course", "stop"):
        raise Rejection(409, "La traversée est en cours.")
    if action == "accept" and port == "p0" and contract == "available":
        db.execute("UPDATE captains SET contract='accepted' WHERE id=?", (player["id"],))
    elif action == "sell_food":
        offer = return_offer(db, player)
        if offer["reason"]:
            raise Rejection(409, offer["reason"])
        if type(payload.get("total")) is not int or payload["total"] != offer["price"]:
            raise Rejection(409, "Le prix de reprise a changé. Vérifie le tarif du port.")
        db.execute("INSERT INTO port_returns VALUES(?,?,?)", (player["id"], offer["lot"], offer["price"]))
        db.execute("UPDATE captains SET cargo=cargo-?,gold=gold+? WHERE id=?",
                   (FREIGHT, offer["price"], player["id"]))
    elif action == "buy_food":
        buy_food(db, player, payload.get("total"), now)
    elif action == "sail":
        dest = "p1" if port == "p0" else "p0"
        plot_course(db, player, now, (PORTS[dest]["x"], PORTS[dest]["y"]))
    elif action == "course":
        plot_course(db, player, now, (payload.get("x"), payload.get("y")))
    elif action == "stop" and target:
        x, y = position(player, now)
        db.execute("""UPDATE captains SET port='sea', x=?,y=?,goal_x=NULL,goal_y=NULL,
                      target=NULL,arrival=NULL WHERE id=?""", (x, y, player["id"]))
    elif action == "deliver" and port == "p1" and contract == "accepted" and player["cargo"] >= FREIGHT:
        db.execute("UPDATE captains SET cargo=cargo-?, gold=gold+?, contract='paid' WHERE id=?",
                   (FREIGHT, REWARD, player["id"]))
        db.execute("UPDATE warehouse SET food=food+? WHERE id=1", (FREIGHT,))
    else:
        raise Rejection(409, "Cet ordre ne peut pas être exécuté ici.")
    db.execute("UPDATE captains SET revision=revision+1 WHERE id=?", (player["id"],))


def state(db, player, now):
    x, y = position(player, now)
    peers = []
    for row in db.execute("SELECT id,x,y,goal_x,goal_y,target,arrival FROM captains WHERE id<>?", (player["id"],)):
        px, py = position(row, now)
        if math.hypot(x - px, y - py) <= 65:
            peers.append({"id": row["id"], "x": px, "y": py})
    stock = db.execute("SELECT food FROM warehouse WHERE id=1").fetchone()[0]
    receipt = db.execute("""SELECT quantity,total FROM food_sales
                            WHERE captain=? ORDER BY revision DESC LIMIT 1""", (player["id"],)).fetchone()
    return {"resale": return_offer(db, player), "market": market_offer(player, stock), "lastPurchase": dict(receipt) if receipt else None,
            "captain": {k: player[k] for k in ("id", "port", "target", "cargo", "gold", "contract", "revision")},
            "goal": {"x": player["goal_x"], "y": player["goal_y"]} if player["target"] else None,
            "x": x, "y": y, "seconds": max(0, (player["arrival"] or now) - now),
            "ports": PORTS, "peers": peers, "food": stock}


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, data, mime="application/json", token=None):
        body = json.dumps(data, ensure_ascii=False).encode() if mime == "application/json" else data
        self.send_response(status)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        if token:
            self.send_header("Set-Cookie", f"archipel_m1={token}; HttpOnly; SameSite=Strict; Path=/; Max-Age=31536000")
        self.end_headers()
        self.wfile.write(body)

    def api(self, route, payload):
        cookie = SimpleCookie()
        try:
            cookie.load(self.headers.get("Cookie", ""))
        except CookieError:
            pass
        token = cookie["archipel_m1"].value if "archipel_m1" in cookie else ""
        digest = hashlib.sha256(token.encode()).hexdigest()
        issued = None
        db = connect(self.server.database)
        try:
            db.execute("BEGIN IMMEDIATE")
            now = time.time()
            db.execute("""UPDATE captains SET port=target,x=goal_x,y=goal_y,goal_x=NULL,goal_y=NULL,
                          target=NULL,arrival=NULL,revision=revision+1
                          WHERE arrival<=?""", (now,))
            player = db.execute("SELECT * FROM captains WHERE credential=?", (digest,)).fetchone()
            if not player:
                if route != "/api/join":
                    raise Rejection(401, "Rejoins la traversée pour commencer.")
                issued = secrets.token_urlsafe(32)
                digest = hashlib.sha256(issued.encode()).hexdigest()
                db.execute("INSERT INTO captains(credential) VALUES(?)", (digest,))
            elif route == "/api/order":
                command(db, player, payload, now)
            player = db.execute("SELECT * FROM captains WHERE credential=?", (digest,)).fetchone()
            result = state(db, player, now)
            db.commit()
        except Rejection as error:
            db.rollback()
            self.reply(error.status, {"error": error.message})
            return
        finally:
            db.close()
        self.reply(200, result, token=issued)

    def do_GET(self):
        path = urlsplit(self.path).path
        if path == "/api/state":
            return self.api(path, {})
        files = {"/": ROOT / "multiplayer/play.html", "/solo": ROOT / "index.html"}
        if path not in files:
            return self.reply(404, {"error": "Adresse inconnue."})
        self.reply(200, files[path].read_bytes(), "text/html")

    def do_POST(self):
        if self.path not in ("/api/join", "/api/order"):
            return self.reply(404, {"error": "Adresse inconnue."})
        origin = self.headers.get("Origin")
        if origin and urlsplit(origin).netloc != self.headers.get("Host"):
            return self.reply(403, {"error": "Origine refusée."})
        try:
            length = int(self.headers.get("Content-Length", 0))
            if self.headers.get_content_type() != "application/json" or not 0 < length <= 1024:
                raise ValueError
            payload = json.loads(self.rfile.read(length))
            if not isinstance(payload, dict):
                raise ValueError
        except (ValueError, UnicodeError):
            return self.reply(400, {"error": "Ordre illisible."})
        self.api(self.path, payload)


def make_server(address, database):
    db = connect(database)
    try:
        initialize(db)
    finally:
        db.close()
    server = ThreadingHTTPServer(address, Handler)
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
