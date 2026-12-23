"""Archipel persistent world service."""
import base64
import copy
import ocean
from knowledge import captain_view, receipt_view
import passage
import argparse
import hashlib
from http.cookies import SimpleCookie, CookieError
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
import re
import tempfile
import social
from pathlib import Path
import secrets
import sqlite3
import time
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
GEOGRAPHY = 2
DEFAULT_DENSITY = 2
DEFAULT_SPACING = 100
DEFAULT_SEED = 'premiers-vents'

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
        CREATE TABLE IF NOT EXISTS world_settings(
            id INTEGER PRIMARY KEY CHECK(id=1), seed TEXT NOT NULL, generation INTEGER NOT NULL,
            geography INTEGER NOT NULL DEFAULT 2, density INTEGER NOT NULL DEFAULT 2, spacing INTEGER NOT NULL DEFAULT 100);


        CREATE TABLE IF NOT EXISTS offers(
            id INTEGER PRIMARY KEY AUTOINCREMENT, seller INTEGER UNIQUE, port TEXT, price INTEGER);
        CREATE TABLE IF NOT EXISTS proceeds(seller INTEGER PRIMARY KEY, gold INTEGER);
        CREATE TABLE IF NOT EXISTS radio(id INTEGER PRIMARY KEY, captain INTEGER, body TEXT);
    """)
    columns={row[1] for row in db.execute("PRAGMA table_info(world_settings)")}
    for name,value in (('geography',GEOGRAPHY),('density',DEFAULT_DENSITY),('spacing',DEFAULT_SPACING)):
        if name not in columns:
            db.execute(f"ALTER TABLE world_settings ADD COLUMN {name} INTEGER NOT NULL DEFAULT {value}")
    db.execute("INSERT OR IGNORE INTO world_settings(id,seed,generation) VALUES(1,?,0)", (DEFAULT_SEED,))
    social.initialize(db)
    ocean.initialize(db)
    passage.initialize(db,time.time())


def world_settings(db):
    row = db.execute("SELECT seed,generation,geography,density,spacing FROM world_settings WHERE id=1").fetchone()
    return dict(row,secondsPerHour=ocean.INTERVAL)


def requested_geography(payload, fallback=None):
    """Validate a versioned configuration shared by preview and reset."""
    fallback = fallback or dict(geography=GEOGRAPHY,density=DEFAULT_DENSITY,spacing=DEFAULT_SPACING)
    seed=payload.get('seed')
    if not isinstance(seed,str) or not re.fullmatch(r'[A-Za-z0-9_-]{1,64}',seed):
        raise ValueError
    config=dict(seed=seed)
    for name,allowed in (('geography',(2,3)),('density',(1,2,3)),('spacing',(80,100,125))):
        value=payload.get(name,fallback[name])
        if type(value) is not int or value not in allowed:
            raise ValueError
        config[name]=value
    if config['geography']==2:
        config.update(density=DEFAULT_DENSITY,spacing=DEFAULT_SPACING)
    return config


def reset_world(database, payload):
    """Archive a coherent SQLite snapshot and reset under the same write lock."""
    if (not {'reset','generation','seed'} <= payload.keys() or
            not payload.keys() <= {'reset','generation','seed','geography','density','spacing'} or
            payload['reset'] != 'REINITIALISER' or type(payload['generation']) is not int):
        return 400, {"error":"Confirmation ou graine invalide."}
    db = connect(database)
    archive = None
    archived = False
    try:
        db.execute("BEGIN IMMEDIATE")
        settings = world_settings(db)
        generation = settings['generation']
        try:
            config = requested_geography(payload,settings)
        except ValueError:
            return 400, {"error":"Paramètres de géographie invalides."}
        if payload['generation'] != generation:
            return 409, {"error":"Le monde a changé. Actualisez la capitainerie."}
        # WAL allows a second connection to read the last committed snapshot
        # while this transaction prevents every competing simulation write.
        fd, archive = tempfile.mkstemp(prefix="world-before-reset-",suffix=".sqlite3",
                                      dir=Path(database).resolve().parent)
        os.close(fd)
        source = connect(database)
        destination = sqlite3.connect(archive)
        try:
            source.backup(destination)
            if destination.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
                raise sqlite3.DatabaseError("Invalid archive")
        finally:
            destination.close()
            source.close()
        archived = True
        # Keep browser identity, increment every revision and invalidate all receipts.
        # An old in-flight order cannot resurrect a previous world after commit.
        db.execute("""UPDATE voyagers SET revision=revision+1,state=NULL,seen=0,
                      presence=NULL,last_order=NULL,response=NULL""")
        for table in ('passages','offers','proceeds','radio','supplies','ocean'):
            db.execute("DELETE FROM "+table)
        db.execute("UPDATE world_settings SET seed=?,generation=?,geography=?,density=?,spacing=? WHERE id=1",
                   (config['seed'],generation+1,config['geography'],config['density'],config['spacing']))
        ocean.initialize(db)
        result = dict(settings=world_settings(db),backup=Path(archive).name)
        db.commit()
        return 200, result
    except (OSError, sqlite3.Error):
        db.rollback()
        if archive and not archived:
            Path(archive).unlink(missing_ok=True)
        return 500, {"error":"Réinitialisation annulée. Le monde n’a pas été modifié."}
    finally:
        db.close()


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


def merge_changes(base, submitted, live):
    """Preserve server progress since the last acknowledged browser view."""
    if submitted == base:
        return live
    if live == base or submitted == live:
        return submitted
    if all(isinstance(item,dict) for item in (base,submitted,live)):
        merged = live.copy()
        for key in base.keys() - submitted.keys():
            if live.get(key)==base[key]:
                merged.pop(key,None)
        for key,value in submitted.items():
            if key not in base:
                merged[key]=value
            elif key in live:
                merged[key]=merge_changes(base[key],value,live[key])
        return merged
    if all(isinstance(item,list) for item in (base,submitted,live)):
        if len(base)==len(submitted)==len(live):
            return [merge_changes(a,b,c) for a,b,c in zip(base,submitted,live)]
    if all(type(item) in (float,int) for item in (base,submitted,live)):
        return live+(submitted-base)
    return live


def restore_crew(world,previous):
    ship=world['ship']
    if previous:
        for key in ('captain','training','hirePools'):
            world[key]=copy.deepcopy(previous.get(key))
        for key in ('sailors','crew','foodHours'):
            ship[key]=copy.deepcopy(previous['ship'][key])
        ship['inv']['food']=previous['ship']['inv']['food']
    else:
        world['captain']=dict(id='captain',name='Capitaine',kind='captain',
            skills=dict(navigation=15,fishing=0,lookout=0,repair=0,harvest=0),
            role='navigation',work=0,debt=0,available=True,experience={})
        world.update(training=None,hirePools={})
        ship.update(sailors=[],crew=0,foodHours=0,gold=120)
        ship['inv']['food']=18


def synchronize(db, player, data, now, simulator):
    incoming = data['world'].copy()
    settings=world_settings(db)
    if incoming['geography'] != settings['geography']:
        raise ValueError
    captain=player['id']
    hour,phase=passage.clock(db,now)
    travelling = passage.catch_up(db,captain,now,simulator,reconnect=True)
    passage.maintain(db,captain,now,simulator)
    saved=db.execute("SELECT state FROM voyagers WHERE id=?",(captain,)).fetchone()[0]
    previous=json.loads(saved) if saved else None
    # Never merge a partial public chart into the private simulation. This also
    # discards legacy chunk requests and forged clues before the three-way diff.
    source=previous or {}
    private=dict(chunks={}, local={}, seen={}, cells={}, portLayouts={}, npcs=[],
                 cartography=dict(surveyed={},sold={},purchased={}),
                 missions=[], adventure=None, adventureTraffic=None, combat=None,
                 economy=dict(ships=[],activated={},ledger={},observations={}),
                 contracts={}, seed=settings['seed'], density=settings['density'], spacing=settings['spacing'])
    notes=incoming.get('economy',{}).get('observations',{})
    for key in (*private,'forecast','chartAvailable','sight'):
        incoming.pop(key,None)
    if previous:
        base=json.loads(player['response'] or '{}').get('world',previous.copy())
        known_cells=base.get('cells',{})
        for key in private:
            base.pop(key,None)
        live={k:v for k,v in previous.items() if k not in private}
        world=merge_changes(base,incoming,live)
        position=previous['ship']
    else:
        world=incoming
        position={'x':52,'y':85,'target':None}
    for key,default in private.items():
        world[key]=source.get(key,default)
    for key in ('density','spacing'):
        world[key]=settings[key]
    # Keep personal market notes, without letting them create a port or lane.
    for pid,quote in notes.items():
        if world['seen'].get(pid) and isinstance(quote,dict):
            world['economy']['observations'][pid]=quote
    for key in ('forecast','chartAvailable','sight'):
        if key in source:
            world[key]=source[key]
    ship=world['ship']
    for key in ('x','y','target'):
        ship[key]=position.get(key)
    if ship['target']:
        world['playerScene']=None
    ship['upgrades']=copy.deepcopy(previous['ship']['upgrades']) if previous else dict(sails=0,cargo=0,quarters=0,lookout=0)
    world['quest']=previous['quest'] if previous else 0
    # The simulator settles fitting costs and parts against the saved inventory.
    for good,part,initial in [('wood','planks',4),('iron','fasteners',0)]:
        inv=ship['inv']
        if previous:
            old=previous['ship']['inv']
            inv[good],inv[part]=old[good],old[part]
        else:
            inv[good],inv[part]=initial,0
        if any(type(inv[k]) is not int or inv[k]<0 for k in (good,part)):
            raise ValueError('Invalid inventory')
    if not 0<=ship['hp']<=100 or any(type(v) is not int or not 0<=v<=2 for v in ship['upgrades'].values()):
        raise ValueError('Invalid ship')
    if previous and (travelling or not previous.get('playerScene') and not world.get('playerScene')):
        ship['construction']['hull']=previous['ship']['construction']['hull']
    restore_crew(world,previous)
    for key in ('discoveries','harvest'):
        world['stats'][key]=source.get('stats',{}).get(key,0)
    if previous:
        world['story']=previous['story']
    world['time']=hour
    # A browser cannot grant itself purchase funds. The existing shipyard
    # cancellation is the only local credit and requires a paid, saved order.
    balances=None
    if not previous:
        ship['construction']['order']=None
    else:
        balances={key:previous['ship'][key] for key in ('gold','inv','construction','fittings','hp')}
    if type(ship['gold']) is not int or not 0 <= ship['gold'] <= 2**53-1:
        raise ValueError('Invalid balance')
    reservation=social.reserved(db,captain)
    atlas=simulator.advance(world,0,phase,command=dict(kind='atlas',fresh=not previous,balances=balances,reserved=reservation))
    if atlas.get('invalid'):
        raise Conflict
    world=atlas['world']
    common=dict(db.execute("SELECT name,quantity FROM supplies"))
    # BEGIN IMMEDIATE in session serializes quotes, crew orders and stock writes.
    hydrated=set()
    for key,obj,field in quantities(world):
        obj[field]=common.get(key,obj[field])
        hydrated.add(key)
    orders=data.get('crewOrders',[])
    if not isinstance(orders,list) or len(orders)>32:
        raise ValueError
    # Also refresh the available contract when no order is submitted, using
    # the same hydrated market as transactions.
    decision=simulator.advance(world,0,phase,command=dict(kind='crew',orders=orders,refreshContracts=True,reserved=reservation))
    world=decision['world']
    market=decision['market']
    contracts=decision['contracts']
    command=data.get('helm')
    notice=None
    if command:
        if not isinstance(command,dict) or command.get('kind') not in ('course','stop'):
            raise ValueError
        decision=simulator.advance(world,0,phase,command=command)
        world=decision['world']
        notice=decision.get('reason')
    for key,obj,field in quantities(world):
        # An order may reveal another sector after the initial stock refresh.
        value = obj[field] if key in hydrated else common.get(key,obj[field])
        obj[field] = value
        if type(value) is not int or value < 0:
            raise ValueError
        if value != common.get(key):
            db.execute("INSERT OR REPLACE INTO supplies VALUES(?,?)",(key,value))
    fleet = db.execute("SELECT ships FROM ocean").fetchone()
    world['npcs'] = json.loads(fleet['ships'])
    passage.checkpoint(db,captain,world,data,now)
    settlement = social.exchange(db,captain,world,data.get('exchange'),simulator,phase)
    ship = world['ship']
    presence = dict(id=captain,discoveries=world['stats']['discoveries'],x=ship['x'],y=ship['y'],scene=world.get('playerScene'),
                    pos=world.get('playerLocalPos'),sight=world['sight'])
    peers = social.nearby(db,presence,now)
    messages,radioNotice = social.broadcast(db,captain,peers,now,data)
    db.execute("""UPDATE voyagers SET revision=revision+1,state=?,presence=?,seen=?,last_order=? WHERE id=?""",
               (json.dumps(world,separators=(',',':')),json.dumps(presence),now,data['order'],captain))
    result = dict(crewUpdated=bool(orders),market=market,contracts=contracts,settlement=settlement,revision=player['revision']+1,world=world,
                  hour=hour,phase=phase,peers=peers,messages=messages,radioNotice=radioNotice,notice=notice)


    # Do not keep a copy of radio text or other ships' coordinates in every save.
    receipt = dict(result, peers=[{'id': p['id']} for p in peers],
                   messages=[{'id': m['id']} for m in messages])
    db.execute("UPDATE voyagers SET response=? WHERE id=?",(json.dumps(receipt),captain))
    result=receipt_view(result)
    # Store a complete receipt for recovery. On the wire only send newly revealed cells.
    if previous and data.get('fogDelta') is True:
        delta=[key for key in world['cells'] if key not in known_cells]
        result['world']={k:v for k,v in result['world'].items() if k!='cells'}
        result['newCells']=delta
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
            now=time.time()
            ocean.tick(db,now)
            if data is None:
                passage.catch_up(db,player['id'],now,self.server.simulator,reconnect=True)
                passage.maintain(db,player['id'],now,self.server.simulator)
                player = db.execute("SELECT * FROM voyagers WHERE credential=?",(digest,)).fetchone()
                hour,phase=passage.clock(db,now)
                state=player['state']
                if state:
                    current=json.loads(state)
                    current['time']=hour
                    current['ship']['gold']+=social.collect(db,player['id'])
                    # A new document must start from the live common market, not
                    # the captain's last view. Keep the merge base identical to boot.
                    common=dict(db.execute("SELECT name,quantity FROM supplies"))
                    for key,obj,field in quantities(current):
                        obj[field]=common.get(key,obj[field])
                    current['npcs']=json.loads(db.execute("SELECT ships FROM ocean").fetchone()[0])
                    state=json.dumps(current,separators=(',',':'))
                    # New page claims the revision so an old tab cannot overwrite it.
                    db.execute("UPDATE voyagers SET state=?,revision=revision+1,response=?,last_order=NULL WHERE id=?",(state,json.dumps(dict(world=current)),player['id']))
                    state=json.dumps(captain_view(current),separators=(',',':'))
                boot = dict(phase=phase,hour=hour,id=player["id"],revision=player["revision"]+int(bool(state)),state=state,geography=world_settings(db)["geography"])
                if resume:
                    db.commit()
                    return self.reply(200,boot)
                encoded = base64.b64encode(json.dumps(boot).encode())
                body = (ROOT / "multiplayer/play.html").read_bytes().replace(b"__ARCH_BOOT__",encoded)
                body = body.replace(b"/*__PERF_COLLECTOR__*/",(ROOT / "multiplayer/perf-probe.js").read_bytes())
                body = body.replace(b"/*__SAILING_RULES__*/",(ROOT / "multiplayer/sailing.js").read_bytes())
            else:
                if not isinstance(data["order"],str) or type(data["revision"]) is not int:
                    raise ValueError
                if data["order"] == player["last_order"] and data["revision"] == player["revision"]-1:
                    receipt=json.loads(player["response"])
                    # Re-project the original audience against live visibility and moderation.
                    seen={p['id'] for p in receipt.get('peers',[])}
                    heard={m.get('id') for m in receipt.get('messages',[])}
                    me=json.loads(player['presence'] or '{}')
                    peers=[p for p in social.nearby(db,me,now) if p['id'] in seen] if me else []
                    receipt['peers']=peers
                    receipt['messages']=[m for m in social.history(db,player['id'],peers,now)
                                         if m['id'] in heard]
                    body=receipt_view(receipt)
                elif data["revision"] != player["revision"] or data["order"] == player["last_order"]:
                    raise Conflict
                else:
                    body = synchronize(db,player,data,now,self.server.simulator)
            db.commit()
        except Conflict:
            return self.reply(409,{"error":"État modifié"})
        except (ValueError,TypeError,KeyError,AttributeError,OverflowError):
            return self.reply(400,{"error":"Partie invalide"})
        finally:
            db.close()
        self.reply(200,body,"text/html" if data is None else "application/json",issued)

    def authorized(self,admin=False):
        # A browser may preemptively send cached Basic credentials after visiting
        # /admin. The game is public and keeps its separate cookie identity.
        if not admin:
            return True
        supplied = self.headers.get("Authorization", "").encode("latin1")
        expected=self.server.admin_auth
        if secrets.compare_digest(supplied,expected):
            return True
        self.send_response(401)
        self.send_header("WWW-Authenticate", 'Basic realm="Administration"')
        self.end_headers()
        return False

    def positions(self):
        # A read-only sample of the last committed simulation tick. No world load.
        cookie=SimpleCookie()
        try:
            cookie.load(self.headers.get("Cookie",""))
        except CookieError:
            return self.reply(401,{})
        if "archipel_m1" not in cookie:
            return self.reply(401,{})
        digest=hashlib.sha256(cookie["archipel_m1"].value.encode()).hexdigest()
        db=connect(self.server.database)
        try:
            db.execute("BEGIN")
            row=db.execute("""SELECT v.id,v.revision,v.presence,p.checkpoint
                FROM voyagers v LEFT JOIN passages p ON v.id=p.captain
                WHERE v.credential=?""",(digest,)).fetchone()
            if not row or not row['presence']:
                return self.reply(409,{})
            now=time.time()
            me=json.loads(row['presence'])
            peers=social.nearby(db,me,now)
            age=None if row['checkpoint'] is None else max(0,now-row['checkpoint'])
            sample=dict(revision=row['revision'],discoveries=me.get('discoveries'),x=me['x'],y=me['y'],age=age,peers=peers)
        finally:
            db.close()
        return self.reply(200,sample)

    def do_GET(self):
        path = urlsplit(self.path).path
        if not self.authorized(admin=path in ("/admin","/admin/state")):
            return
        if path in ("/api/art/harbor.webp", "/api/art/quay.webp", "/api/art/captain.webp", "/api/art/headings.webp"):
            # Only these static resources, never a session or game response.
            try:
                payload = (ROOT / "multiplayer" / Path(path).name).read_bytes()
            except FileNotFoundError:
                return self.reply(404, {})
            self.send_response(200)
            self.send_header("Content-Type", "image/webp")
            self.send_header("Content-Length", str(len(payload)))
            self.send_header("Cache-Control", "private, max-age=86400")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(payload)
            return
        if path=="/api/positions":
            return self.positions()
        if path=="/admin":
            return self.reply(200,(ROOT/"multiplayer/admin.html").read_bytes(),"text/html")
        if path=="/admin/state":
            db=connect(self.server.database)
            try:
                db.execute("BEGIN")
                now=time.time()
                clock=db.execute("SELECT * FROM ocean").fetchone()
                captains=[]
                for row in db.execute("SELECT id,seen,state FROM voyagers WHERE state IS NOT NULL"):
                    state=json.loads(row["state"])
                    ship=state["ship"]
                    captains.append(dict(id=row["id"],online=now-row["seen"]<7,
                        x=ship["x"],y=ship["y"],target=ship.get("target"),shore=state.get("playerScene"),
                        food=ship['inv']['food'],crew=ship['crew'],
                        debt=sum(m['debt'] for m in ship['sailors'])))
                names={'p0':'Port-Libre','p1':'Boisvert','p2':'Rochefer'}
                ports={key:dict(name=names[key],x=x,y=y) for key,(x,y,_) in ocean.founding_ports(*ocean.configuration(db)).items()}
                stocks={port:dict(db.execute("SELECT substr(name,9),quantity FROM supplies WHERE name LIKE ?",(f'port:{port}:%',))) for port in ocean.PORTS}
                messages=[dict(r) for r in db.execute('''SELECT id,captain,body,reported FROM radio
                    WHERE sent>? AND body<>'' ORDER BY reported DESC,id DESC''',(now-300,))]
                return self.reply(200,dict(messages=messages,hour=clock["hour"],ports=ports,captains=captains,ships=json.loads(clock["ships"]),stocks=stocks,settings=world_settings(db)))
            finally:
                db.close()
        if path == "/api/resume":
            return self.session(resume=True)
        if path == "/":
            return self.session()
        self.reply(404,{})

    def do_POST(self):
        moderate = self.path == "/admin/state"
        if not self.authorized(admin=moderate):
            return
        if not moderate and self.path != "/api/sync":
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
        if moderate:
            if 'preview' in payload:
                try:
                    if (payload['preview'] is not True or
                            not payload.keys() <= {'preview','seed','geography','density','spacing','scope'} or
                            payload.get('scope') not in ('local','regional')):
                        raise ValueError
                    config=requested_geography(payload)
                    atlas=self.server.simulator.advance(dict(**config,chunks={}),0,0,
                        command=dict(kind='preview',scope=payload['scope']))
                except (ValueError,TypeError):
                    return self.reply(400,{"error":"Paramètres de prévisualisation invalides."})
                return self.reply(200,dict(settings=config,**atlas))
            if 'reset' in payload:
                status, result = reset_world(self.server.database,payload)
                return self.reply(status,result)
            message=payload.get('remove')
            if not social.number(message,2**53-1):
                return self.reply(400,{})
            db=connect(self.server.database)
            try:
                db.execute("UPDATE radio SET body='',reported=0 WHERE id=?", (message,))
            finally:
                db.close()
            return self.reply(200,{})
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
    # Keep admin secret creation and verification intact
    admin_key=Path(database).with_name("admin-invitation")
    if not admin_key.exists():
        with admin_key.open("x") as stream:
            stream.write(secrets.token_urlsafe(24)+"\n")
    secret=admin_key.read_text().strip()
    if not secret:
        raise ValueError("Secret administrateur vide")
    server.admin_auth=b"Basic "+base64.b64encode(("admin:"+secret).encode())
    # Keep server.authorization as empty bytes for legacy test clients
    server.authorization = b""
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
