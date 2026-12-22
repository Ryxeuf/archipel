"""Local encounters, radio and quay lots. Writes share the caller's SQLite transaction."""
import json
import math
import unicodedata

import ocean
from knowledge import peer_view


def initialize(db):
    # Existing lots are already debited. Legacy broadcasts have no proven audience.
    for table, additions in (
        ('offers', {'good': "TEXT DEFAULT 'food'", 'qty': 'INTEGER DEFAULT 5'}),
        ('radio', {'audience': 'TEXT', 'sent': 'REAL', 'reported': 'INTEGER DEFAULT 0'}),
    ):
        columns = {r[1] for r in db.execute(f'PRAGMA table_info({table})')}
        for name, spec in additions.items():
            if name not in columns:
                db.execute(f'ALTER TABLE {table} ADD COLUMN {name} {spec}')


def nearby(db, me, now):
    peers = []
    for row in db.execute("""SELECT presence FROM voyagers
            WHERE id<>? AND presence IS NOT NULL AND seen>?""", (me['id'], now-7)):
        other = json.loads(row[0])
        distance = math.hypot(me['x']-other['x'], me['y']-other['y'])
        if distance <= me.get('sight', 65):
            peer = peer_view(other, me)
            peer['radio'] = distance <= other.get('sight', 65)
            peers.append(peer)
    return peers


def history(db, captain, peers, now):
    visible = {p['id'] for p in peers if p.get('radio')}
    visible.add(captain)
    rows = db.execute("""SELECT id,captain,body FROM radio
        WHERE sent>? AND body<>'' AND ? IN (SELECT value FROM json_each(audience))
        ORDER BY id DESC""", (now-300, captain))
    messages = []
    for row in rows:
        if row['captain'] in visible:
            messages.append(dict(row))
            if len(messages) == 20:
                break
    return messages[::-1]


def broadcast(db, captain, peers, now, data):
    text = data.get('message', '')
    report = data.get('report')
    notice = ''
    if report is not None:
        allowed = history(db, captain, peers, now)
        if type(report) is int and any(m['id']==report and m['captain']!=captain for m in allowed):
            db.execute("UPDATE radio SET reported=1 WHERE id=?", (report,))
            notice = "Message signalé à la capitainerie."
        else:
            notice = "Message indisponible."
    if text != '':
        audience = [p['id'] for p in peers if p['radio']]
        if (not isinstance(text, str) or not text.strip() or len(text)>200 or
                any(unicodedata.category(c) in ('Cc','Cf','Cs') for c in text)):
            notice = "Saisissez de 1 à 200 caractères sur une ligne."
        elif not audience:
            notice = "Aucun capitaine à portée."
        elif db.execute("SELECT COUNT(*) FROM radio WHERE captain=? AND sent>?",
                        (captain, now-10)).fetchone()[0] >= 4:
            notice = "Quatre messages en dix secondes. Patientez."
        else:
            audience.append(captain)
            db.execute("INSERT INTO radio(captain,body,audience,sent) VALUES(?,?,?,?)",
                       (captain, text.strip(), json.dumps(audience), now))
            db.execute("DELETE FROM radio WHERE id <= (SELECT MAX(id)-100 FROM radio)")
            notice = "Message transmis."
    return history(db, captain, peers, now), notice


def collect(db, captain):
    balance = db.execute("DELETE FROM proceeds WHERE seller=? RETURNING gold", (captain,)).fetchone()
    return balance[0] if balance else 0


def reserved(db, captain):
    row = db.execute("SELECT good,qty FROM offers WHERE seller=?", (captain,)).fetchone()
    return dict(row) if row else None


def number(value, maximum):
    return type(value) is int and 1 <= value <= maximum


def exchange(db, captain, world, order, simulator, phase):
    port = world.get('playerScene')
    ship = world['ship']
    inv = ship['inv']
    if order is not None and not isinstance(order, dict):
        order = {'action':'invalid'}
    order = order or {}
    action = order.get('action')
    own = db.execute("SELECT * FROM offers WHERE seller=?", (captain,)).fetchone()
    gold = collect(db, captain)
    notice = f"Lot vendu · +{gold} PO." if gold else ''
    changes = {}
    if own and (port != own['port'] or (action == 'cancel' and
            set(order) <= {'action','id'} and type(order.get('id', own['id'])) is int
            and order.get('id', own['id']) == own['id'])):
        db.execute("DELETE FROM offers WHERE seller=?", (captain,))
        changes[own['good']] = own['qty']
        notice = "Lot retiré et rendu à bord."
    elif action and port not in ocean.PORTS:
        notice = "Débarquez au même quai pour échanger."
    elif action == 'list' and not own and set(order) <= {'action','good','qty','price'}:
        price, good, qty = order.get('price'), order.get('good','food'), order.get('qty',5)
        if good not in ('food','wood','iron') or not number(price,999) or not number(qty,99):
            notice = "Lot invalide · 1 à 99 unités, 1 à 999 PO."
        elif inv[good] < qty:
            notice = "Marchandises insuffisantes."
        else:
            db.execute("INSERT INTO offers(seller,port,price,good,qty) VALUES(?,?,?,?,?)",
                       (captain, port, price, good, qty))
            changes[good] = -qty
            notice = "Lot déposé · place réservée en cale."
    elif action == 'buy' and set(order)=={'action','id'} and number(order['id'],2**53-1):
        sale = db.execute("SELECT * FROM offers WHERE id=? AND port=?", (order['id'], port)).fetchone()
        if not sale or sale['seller']==captain:
            notice = "Ce lot n’est plus disponible pour vous."
        elif ship['gold'] < sale['price']:
            notice = "Or insuffisant."
        elif not simulator.advance(world, 0, phase, command=dict(kind='space', good=sale['good'],
                qty=sale['qty'], reserved=reserved(db,captain)))['space']:
            notice = "Place insuffisante en cale."
        else:
            db.execute("DELETE FROM offers WHERE id=?", (sale['id'],))
            db.execute("INSERT INTO proceeds VALUES(?,?)", (sale['seller'], sale['price']))
            changes[sale['good']] = sale['qty']
            gold -= sale['price']
            notice += f" Achat confirmé · −{sale['price']} PO."
    elif order:
        notice = "Ordre invalide ou lot indisponible."
    ship['gold'] += gold
    for good, qty in changes.items():
        inv[good] += qty
    book = [dict(r) for r in db.execute("SELECT * FROM offers WHERE port=? ORDER BY id", (port,))]
    return dict(gold=gold, food=changes.get('food',0), changes=changes, book=book, notice=notice)
