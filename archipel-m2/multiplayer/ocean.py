"""Common four-second clock and trading fleet for the three founding ports."""
import json
import math
import time

PORTS = {'p0':(52,85,'food'), 'p1':(153,49,'wood'), 'p2':(180,170,'iron')}
BASE = {'wood':8,'food':5,'iron':13}
INTERVAL = 4


def initialize(db):
    db.execute("CREATE TABLE IF NOT EXISTS ocean(id INTEGER PRIMARY KEY, hour INTEGER, updated REAL, ships TEXT)")
    ships = []
    for index,name in enumerate(('La Mouette','Le Fortune','L’Alizé','La Sterne')):
        port = 'p'+str(index%3)
        x,y,_ = PORTS[port]
        ships.append(dict(id=index,name=name,x=x,y=y,at=port,target=None,goods=None,qty=0,gold=220,wait=index*2))
    db.execute("INSERT OR IGNORE INTO ocean VALUES(1,0,?,?)",(time.time(),json.dumps(ships)))
    for port,(_,_,product) in PORTS.items():
        for good in BASE:
            start = 95 if good==product else 30
            if port=='p2' and good=='food':
                start=5
            db.execute("INSERT OR IGNORE INTO supplies VALUES(?,?)",(f'port:{port}:{good}',start))


def price(stock,good,buy):
    base = BASE[good]
    value = min(base*3,max(base*.45,base*math.sqrt(40/max(1,stock[good]))))
    return math.ceil(value*1.12) if buy else math.floor(value*.88)


def advance(ship,markets):
    if ship['wait']:
        ship['wait']-=1
        return
    target = ship['target']
    if target:
        x,y,_ = PORTS[target]
        distance = math.hypot(x-ship['x'],y-ship['y'])
        if distance>5:
            ship['x'] += (x-ship['x'])*5/distance
            ship['y'] += (y-ship['y'])*5/distance
            return
        stock = markets[target]
        good = ship['goods']
        ship['gold'] += price(stock,good,False)*ship['qty']
        stock[good] += ship['qty']
        ship.update(x=x,y=y,at=target,target=None,goods=None,qty=0,wait=2)
        return
    origin = ship['at']
    source = markets[origin]
    best = None
    for dest,(x,y,_) in PORTS.items():
        if origin==dest:
            continue
        for good in BASE:
            cost = price(source,good,True)
            qty = min(12,source[good]-12,ship['gold']//cost)
            profit = qty*(price(markets[dest],good,False)-cost)-math.ceil(math.hypot(x-ship['x'],y-ship['y'])/20)
            if qty>0 and profit>0 and (best is None or profit>best[0]):
                best = (profit,dest,good,qty,cost)
    if not best:
        ship['wait']=4
        return
    _,dest,good,qty,cost = best
    ship['gold']-=qty*cost
    source[good]-=qty
    ship.update(goods=good,qty=qty,fromId=origin,target=dest,at=None)


def tick(db,now):
    row = db.execute("SELECT * FROM ocean").fetchone()
    count = min(900,int((now-row['updated'])/INTERVAL))
    if count<=0:
        return
    markets = {port:{} for port in PORTS}
    for key,quantity in db.execute("SELECT name,quantity FROM supplies WHERE name LIKE 'port:%'"):
        _,port,good = key.split(':',2)
        if port in markets:
            markets[port][good]=quantity
    ships = json.loads(row['ships'])
    hour = row['hour']
    for _ in range(count):
        hour += 1
        if hour%8==0:
            for port,stock in markets.items():
                for good in BASE:
                    stock[good]=min(180,stock[good]+12) if good==PORTS[port][2] else max(0,stock[good]-3)
        for ship in ships:
            advance(ship,markets)
    for port,stock in markets.items():
        for good,value in stock.items():
            db.execute("UPDATE supplies SET quantity=? WHERE name=?",(value,f'port:{port}:{good}'))
    db.execute("UPDATE ocean SET hour=?,updated=?,ships=?",(hour,row['updated']+count*INTERVAL,json.dumps(ships)))
