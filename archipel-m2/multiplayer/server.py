import base64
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
PORTS["p2"] = {"name":"Rochefer","x":180,"y":170}
ISLANDS = {
    "i0":{"name":"Île des Brumes","x":110,"y":126},
    "i1":{"name":"Récif des Lanternes","x":58,"y":187},
    "i2":{"name":"Anse du Silence","x":209,"y":90}
}
PLACES = {**PORTS, **ISLANDS}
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
    for column in ("freight INTEGER DEFAULT 0", "navigator INTEGER DEFAULT 0",
                   "rig INTEGER DEFAULT 0", "charted INTEGER DEFAULT 0", "offer INTEGER DEFAULT 0"):
        if column.split()[0] not in {r["name"] for r in db.execute("PRAGMA table_info(captains)")}:
            db.execute("ALTER TABLE captains ADD COLUMN " + column)
    db.execute("CREATE TABLE IF NOT EXISTS guild (id INTEGER PRIMARY KEY, funds INTEGER)")
    db.execute("INSERT OR IGNORE INTO guild VALUES(1,500)")
    db.execute("CREATE TABLE IF NOT EXISTS chat (id INTEGER PRIMARY KEY, captain INTEGER, body TEXT)")
    db.execute("""CREATE TABLE IF NOT EXISTS merchant (
        id INTEGER PRIMARY KEY, port TEXT, target TEXT, arrival REAL, due REAL,
        gold INTEGER, cargo INTEGER, revision INTEGER, notice0 TEXT, notice1 TEXT)""")
    db.execute("INSERT OR IGNORE INTO merchant VALUES(1,'p1',NULL,NULL,?,120,0,0,'','')",
               (time.time()+12,))
    db.execute("""CREATE TABLE IF NOT EXISTS trades (
        id INTEGER PRIMARY KEY AUTOINCREMENT, seller INTEGER, lot INTEGER,
        port TEXT, price INTEGER, buyer INTEGER, UNIQUE(seller,lot))""")
    db.execute("CREATE TABLE IF NOT EXISTS discoveries(captain INTEGER, place TEXT, PRIMARY KEY(captain,place))")
    db.execute("CREATE TABLE IF NOT EXISTS wrecks(place TEXT PRIMARY KEY, ready REAL)")
    db.execute("CREATE TABLE IF NOT EXISTS salvage(captain INTEGER PRIMARY KEY, origin TEXT)")
    for place in ISLANDS:
        db.execute("INSERT OR IGNORE INTO wrecks VALUES(?,0)", (place,))
    db.commit()


def position(row, now):
    x, y = row["x"], row["y"]
    if row["target"] is None:
        return x, y
    dx, dy = row["goal_x"] - x, row["goal_y"] - y
    duration = math.hypot(dx, dy) / (SPEED + 3 * row["rig"])
    fraction = min(1, max(0, 1 - (row["arrival"] - now) / duration)) if duration else 1
    return x + fraction * dx, y + fraction * dy


class Rejection(Exception):
    def __init__(self, status, message):
        self.status, self.message = status, message


def plot_course(db, player, now, coordinates):
    if any(type(value) not in (int, float) or not 0 <= value <= limit
           for value, limit in zip(coordinates, (240, 220))):
        raise Rejection(400, "Choisis une destination dans les limites de la carte.")
    gx, gy = coordinates
    target = "sea"
    for key, port in PLACES.items():
        if math.hypot(gx - port["x"], gy - port["y"]) <= 5:
            gx, gy, target = port["x"], port["y"], key
            break
    x, y = position(player, now)
    distance = math.hypot(gx - x, gy - y)
    if distance < 0.01:
        raise Rejection(409, "Tu es déjà à cette position.")
    db.execute("""UPDATE captains SET x=?,y=?,port='sea',goal_x=?,goal_y=?,target=?,arrival=?
                  WHERE id=?""", (x, y, gx, gy, target, now + distance / (SPEED + 3 * player["rig"]), player["id"]))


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
    elif player["cargo"] + player["freight"] * FREIGHT + FREIGHT > HOLD_CAPACITY:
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
                         AND r.purchase_revision=s.revision) AND NOT EXISTS
                        (SELECT 1 FROM trades t WHERE t.seller=s.captain AND t.lot=s.revision
                         AND t.buyer IS NOT NULL) ORDER BY revision LIMIT 1""",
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


def merchant_tick(db, now):
    row = db.execute("SELECT * FROM merchant").fetchone()
    if row["due"] > now:
        return
    port = row["target"] or row["port"]
    if row["target"]:
        db.execute("UPDATE merchant SET port=?, target=NULL, arrival=NULL, due=?",
                   (port, now+4))
        return
    player = dict(row, id=-1, freight=0)
    stock = db.execute("SELECT food FROM warehouse").fetchone()[0]
    sale = return_offer(db, player)
    gold, cargo = row["gold"], row["cargo"]
    if port == "p1":
        offer = market_offer(player, stock)
        cost = offer["total"]
        if offer["reason"] or sale["price"] <= cost or sale["funds"] < sale["price"]:
            db.execute("UPDATE merchant SET due=?", (now+4,))
            return
        db.execute("UPDATE warehouse SET food=food-?", (FREIGHT,))
        db.execute("UPDATE guild SET funds=funds+?", (cost,))
        db.execute("INSERT INTO food_sales VALUES(-1,?,?,?,?)",
                   (row["revision"], FREIGHT, cost, now))
        db.execute("UPDATE merchant SET notice1=?", (
            f"Achat de {FREIGHT} vivres pour {cost} PO · stock {stock} → {stock-FREIGHT}.",))
        gold, cargo, dest = gold-cost, FREIGHT, "p0"
    else:
        if sale["reason"]:
            db.execute("UPDATE merchant SET due=?", (now+4,))
            return
        price = sale["price"]
        db.execute("INSERT INTO port_returns VALUES(-1,?,?)", (sale["lot"], price))
        db.execute("UPDATE merchant SET notice0=?", (
            f"Vente de {FREIGHT} vivres pour {price} PO · stock {sale['stock']} → {sale['stock']+FREIGHT}.",))
        gold, cargo, dest = gold+price, 0, "p1"
    db.execute("""UPDATE merchant SET gold=?, cargo=?, target=?, arrival=?, due=?,
                  revision=revision+1""", (gold,cargo,dest,now+DURATION,now+DURATION))


def merchant_view(db, x, y, port, now):
    row = db.execute("SELECT * FROM merchant").fetchone()
    start = PORTS[row["port"]]
    end = PORTS[row["target"]] if row["target"] else start
    fraction = min(1,max(0,1-(row["arrival"]-now)/DURATION)) if row["target"] else 0
    mx = start["x"] + fraction*(end["x"]-start["x"])
    my = start["y"] + fraction*(end["y"]-start["y"])
    visible = math.hypot(x-mx,y-my)<=65
    notice = {"p0":row["notice0"], "p1":row["notice1"]}.get(port)
    return {"ship":{"x":mx,"y":my} if visible else None, "notice":notice}


def explore(db, player, now):
    # Intersect the sailed segment with each sight circle, including offline travel.
    x, y = player["x"], player["y"]
    end_x, end_y = position(player, now)
    dx, dy = end_x-x, end_y-y
    for key, point in PLACES.items():
        px, py = point["x"]-x, point["y"]-y
        fraction = max(0, min(1, (px*dx+py*dy)/(dx*dx+dy*dy or 1)))
        if key in ("p0","p1") or math.hypot(px-fraction*dx, py-fraction*dy) <= 38:
            db.execute("INSERT OR IGNORE INTO discoveries VALUES(?,?)",(player["id"],key))


def expedition(db, player, now):
    port = player["port"]
    known = {row[0] for row in db.execute("SELECT place FROM discoveries WHERE captain=?", (player["id"],))}
    crate = db.execute("SELECT origin FROM salvage WHERE captain=?", (player["id"],)).fetchone()
    ready = db.execute("SELECT ready FROM wrecks WHERE place=?", (port,)).fetchone()
    return {"ports":{key:dict(place,port=key in PORTS) for key,place in PLACES.items() if key in known},
            "crate":PLACES[crate[0]]["name"] if crate else None,
            "wait":max(0,math.ceil(ready[0]-now)) if ready else None}


def command(db, player, payload, now):
    action, revision = payload.get("action"), payload.get("revision")
    if type(revision) is not int or revision != player["revision"]:
        raise Rejection(409, "La situation a changé. Vérifie ton carnet.")
    port, target, contract = player["port"], player["target"], player["contract"]
    if target and action not in ("course", "stop"):
        raise Rejection(409, "La traversée est en cours.")
    if action in ("course","sail","sell_food","deliver","withdraw_food"):
        db.execute("DELETE FROM trades WHERE seller=? AND buyer IS NULL", (player["id"],))
    if action == "recover" and port in ISLANDS:
        if db.execute("SELECT 1 FROM salvage WHERE captain=?", (player["id"],)).fetchone():
            raise Rejection(409, "Une caisse est déjà arrimée sur le pont.")
        if not db.execute("UPDATE wrecks SET ready=? WHERE place=? AND ready<=?",(now+120,port,now)).rowcount:
            raise Rejection(409, "Un autre capitaine a déjà récupéré cette caisse.")
        db.execute("INSERT INTO salvage VALUES(?,?)",(player["id"],port))
    elif action == "salvage_sale" and port == "p2":
        if not db.execute("DELETE FROM salvage WHERE captain=?", (player["id"],)).rowcount:
            raise Rejection(409, "Aucune caisse à livrer.")
        if not db.execute("UPDATE guild SET funds=funds-25 WHERE funds>=25").rowcount:
            raise Rejection(409, "La guilde attend les recettes de Boisvert.")
        db.execute("UPDATE captains SET gold=gold+25 WHERE id=?", (player["id"],))
    elif action == "withdraw_food":
        pass
    elif action == "list_food" and port in PORTS:
        price = payload.get("price")
        lot = return_offer(db, player)["lot"]
        if lot is None or player["cargo"] < FREIGHT:
            raise Rejection(409, "Il faut un lot de cinq vivres acheté.")
        if type(price) is not int or not 1 <= price <= 999:
            raise Rejection(400, "Choisis un prix entier entre 1 et 999 PO.")
        if db.execute("SELECT 1 FROM trades WHERE seller=? AND buyer IS NULL",(player["id"],)).fetchone():
            raise Rejection(409, "Retire ton offre avant de la remplacer.")
        db.execute("INSERT INTO trades(seller,lot,port,price) VALUES(?,?,?,?)",
                   (player["id"],lot,port,price))
    elif action == "take_food" and port in PORTS:
        trade_id = payload.get("trade")
        if type(trade_id) is not int or not 0 < trade_id < 2**63:
            raise Rejection(400, "Offre invalide.")
        trade = db.execute("""SELECT t.* FROM trades t JOIN captains c ON c.id=t.seller
            WHERE t.id=? AND t.buyer IS NULL AND t.port=? AND c.port=t.port
            AND c.cargo>=? AND t.seller<>?""",(trade_id,port,FREIGHT,player["id"])).fetchone()
        if not trade:
            raise Rejection(409, "Cette offre est terminée.")
        price = trade["price"]
        if player["gold"] < price or player["cargo"]+FREIGHT*(1+player["freight"]) > HOLD_CAPACITY:
            raise Rejection(409, "Or ou place en cale insuffisants.")
        db.execute("UPDATE captains SET cargo=cargo-?,gold=gold+?,revision=revision+1 WHERE id=?",
                   (FREIGHT,price,trade["seller"]))
        db.execute("UPDATE captains SET cargo=cargo+?,gold=gold-? WHERE id=?",
                   (FREIGHT,price,player["id"]))
        db.execute("UPDATE trades SET buyer=? WHERE id=?", (player["id"],trade_id))
        db.execute("INSERT INTO food_sales VALUES(?,?,?,?,?)",
                   (player["id"],revision,FREIGHT,price,now))
    elif action == "accept" and port == "p0" and contract == "available":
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
        db.execute("UPDATE guild SET funds=funds+?", (payload["total"],))
    elif action == "charter" and port == "p0" and contract == "paid" and not player["freight"]:
        if player["cargo"] + FREIGHT > HOLD_CAPACITY:
            raise Rejection(409, "Il faut cinq places libres.")
        if not db.execute("UPDATE guild SET funds=funds-20 WHERE funds>=20").rowcount:
            raise Rejection(409, "La guilde attend les recettes du marché.")
        db.execute("UPDATE captains SET freight=1 WHERE id=?", (player["id"],))
    elif action == "unload" and port == "p1" and player["freight"]:
        db.execute("UPDATE captains SET freight=0,gold=gold+20 WHERE id=?", (player["id"],))
        db.execute("UPDATE warehouse SET food=food+5")
    elif action in ("navigator", "rig") and port == "p0":
        cost = 35 if action == "navigator" else 60
        if player[action] or player["gold"] < cost:
            raise Rejection(409, "Achat indisponible.")
        db.execute(f"UPDATE captains SET {action}=1,gold=gold-? WHERE id=?", (cost, player["id"]))
    elif action == "survey" and port == "sea" and player["navigator"] and not player["charted"]:
        if math.hypot(player["x"]-100, player["y"]-24)>7:
            raise Rejection(409, "Approche du banc du Nord et attends la fin du trajet.")
        db.execute("UPDATE captains SET charted=1 WHERE id=?", (player["id"],))
    elif action == "offer" and port in PORTS and player["charted"]:
        db.execute("UPDATE captains SET offer=1-offer WHERE id=?", (player["id"],))
    elif action == "chart_buy" and port in PORTS and not player["charted"] and player["gold"]>=10:
        seller = payload.get("seller")
        if type(seller) is not int or not db.execute(
            "UPDATE captains SET gold=gold+10,revision=revision+1 WHERE id=? AND port=? AND offer=1",
            (seller,port)).rowcount:
            raise Rejection(409, "Offre indisponible à ce quai.")
        db.execute("UPDATE captains SET gold=gold-10,charted=1 WHERE id=?", (player["id"],))
    elif action == "chat":
        body = payload.get("body")
        if not isinstance(body,str) or not 1<=len(body.strip())<=200:
            raise Rejection(400, "Message de 1 à 200 caractères requis.")
        db.execute("INSERT INTO chat(captain,body) VALUES(?,?)",(player["id"],body.strip()))
        db.execute("DELETE FROM chat WHERE id <= (SELECT MAX(id)-100 FROM chat)")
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
    for row in db.execute("SELECT id,rig,x,y,goal_x,goal_y,target,arrival FROM captains WHERE id<>?", (player["id"],)):
        px, py = position(row, now)
        if math.hypot(x - px, y - py) <= 65:
            peers.append({"id": row["id"], "x": px, "y": py})
    stock = db.execute("SELECT food FROM warehouse WHERE id=1").fetchone()[0]
    receipt = db.execute("""SELECT quantity,total FROM food_sales
                            WHERE captain=? ORDER BY revision DESC LIMIT 1""", (player["id"],)).fetchone()
    board = [dict(r) for r in db.execute("SELECT id FROM captains WHERE port=? AND offer=1 AND id<>?", (player["port"],player["id"]))]
    messages = [dict(r) for r in db.execute("SELECT captain,body FROM (SELECT * FROM chat ORDER BY id DESC LIMIT 10) ORDER BY id")]
    trades = [dict(t) for t in db.execute("SELECT id,seller,price FROM trades WHERE buyer IS NULL AND port=? ORDER BY id", (player["port"],))]
    return {"trades":trades,"merchant":merchant_view(db,x,y,player["port"],now), "board":board, "messages":messages, "funds":db.execute("SELECT funds FROM guild").fetchone()[0], "resale": return_offer(db, player), "market": market_offer(player, stock), "lastPurchase": dict(receipt) if receipt else None,
            "captain": {k: player[k] for k in ("id", "port", "target", "cargo", "gold", "contract", "revision","navigator","rig","freight","charted","offer")},
            "goal": {"x": player["goal_x"], "y": player["goal_y"]} if player["target"] else None,
            "x": x, "y": y, "seconds": max(0, (player["arrival"] or now) - now),
            **expedition(db, player, now), "peers": peers, "food": stock}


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
            for sailor in db.execute("SELECT * FROM captains WHERE arrival<=?",(now,)):
                explore(db, sailor, now)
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
                explore(db, player, now)
                command(db, player, payload, now)
            player = db.execute("SELECT * FROM captains WHERE credential=?", (digest,)).fetchone()
            explore(db, player, now)
            result = state(db, player, now)
            db.commit()
        except Rejection as error:
            db.rollback()
            self.reply(error.status, {"error": error.message})
            return
        finally:
            db.close()
        self.reply(200, result, token=issued)

    def authorized(self):
        supplied = self.headers.get("Authorization", "").encode("latin1")
        if secrets.compare_digest(supplied, self.server.authorization):
            return True
        self.send_response(401)
        self.send_header("WWW-Authenticate", 'Basic realm="Archipel M2"')
        self.end_headers()
        return False

    def do_GET(self):
        if not self.authorized():
            return
        path = urlsplit(self.path).path
        if path == "/api/state":
            return self.api(path, {})
        files = {"/": ROOT / "multiplayer/play.html"}
        if path not in files:
            return self.reply(404, {"error": "Adresse inconnue."})
        self.reply(200, files[path].read_bytes(), "text/html")

    def do_POST(self):
        if not self.authorized():
            return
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


class WorldServer(ThreadingHTTPServer):
    def service_actions(self):
        now = time.time()
        if now < self.next_check:
            return
        self.next_check = now + 1
        db = connect(self.database)
        try:
            db.execute("BEGIN IMMEDIATE")
            merchant_tick(db, now)
            db.commit()
        finally:
            db.close()


def make_server(address, database):
    db = connect(database)
    try:
        initialize(db)
    finally:
        db.close()
    server = WorldServer(address, Handler)
    server.next_check = 0
    key = Path(database).with_name("invitation")
    if not key.exists():
        with key.open("x") as stream:
            stream.write(secrets.token_urlsafe(18) + "\n")
    password = key.read_text().strip()
    if not password:
        raise ValueError("Invitation vide")
    server.authorization = b"Basic " + base64.b64encode(("capitaine:" + password).encode())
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
