"""Common four-second clock and trading fleet for the three founding ports."""
import json
import math
import time
from pathlib import Path

LAYOUTS = json.loads(Path(__file__).with_name("geography.json").read_text())
PORTS = {p['id']:(p['x'],p['y'],p['prod']) for p in LAYOUTS['2'] if p.get('port')}


def founding_ports(geography=2, spacing=100):
    if geography == 2:
        return PORTS
    scale = spacing / 100
    return {p['id']:(math.floor(52+(p['x']-52)*scale+.5),
                     math.floor(85+(p['y']-85)*scale+.5), p['prod'])
            for p in LAYOUTS['3'] if p.get('port')}


def configuration(db):
    row = db.execute("SELECT geography,spacing FROM world_settings WHERE id=1").fetchone()
    return row[0], row[1]
BASE = {'wood':8,'food':5,'iron':13}
INTERVAL = 4


def initialize(db):
    db.execute("CREATE TABLE IF NOT EXISTS ocean(id INTEGER PRIMARY KEY, hour INTEGER, updated REAL, ships TEXT)")
    ports = founding_ports(*configuration(db))
    ships = []
    for index,name in enumerate(('La Mouette','Le Fortune','L’Alizé','La Sterne')):
        port = 'p'+str(index%3)
        x,y,_ = ports[port]
        ships.append(dict(id=index,name=name,x=x,y=y,at=port,target=None,goods=None,qty=0,gold=220,wait=index*2))
    db.execute("INSERT OR IGNORE INTO ocean VALUES(1,0,?,?)",(time.time(),json.dumps(ships)))
    for port,(_,_,product) in ports.items():
        for good in BASE:
            start = 95 if good==product else 30
            if port=='p2' and good=='food':
                start=5
            db.execute("INSERT OR IGNORE INTO supplies VALUES(?,?)",(f'port:{port}:{good}',start))


def price(stock,good,buy):
    base = BASE[good]
    value = min(base*3,max(base*.45,base*math.sqrt(40/max(1,stock[good]))))
    return math.ceil(value*1.12) if buy else math.floor(value*.88)


def advance(ship,markets,ports=PORTS,speed=5,distance_cost=20):
    if ship['wait']:
        ship['wait']-=1
        return
    target = ship['target']
    if target:
        x,y,_ = ports[target]
        distance = math.hypot(x-ship['x'],y-ship['y'])
        if distance>speed:
            ship['x'] += (x-ship['x'])*speed/distance
            ship['y'] += (y-ship['y'])*speed/distance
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
    for dest,(x,y,_) in ports.items():
        if origin==dest:
            continue
        for good in BASE:
            cost = price(source,good,True)
            qty = min(12,source[good]-12,ship['gold']//cost)
            profit = qty*(price(markets[dest],good,False)-cost)-math.ceil(math.hypot(x-ship['x'],y-ship['y'])/distance_cost)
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
    geography,spacing = configuration(db)
    ports = founding_ports(geography,spacing)
    markets = {port:{} for port in ports}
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
                    stock[good]=min(180,stock[good]+12) if good==ports[port][2] else max(0,stock[good]-3)
        for ship in ships:
            advance(ship,markets,ports,25 if geography==3 else 5,120 if geography==3 else 20)
    for port,stock in markets.items():
        for good,value in stock.items():
            db.execute("UPDATE supplies SET quantity=? WHERE name=?",(value,f'port:{port}:{good}'))
    db.execute("UPDATE ocean SET hour=?,updated=?,ships=?",(hour,row['updated']+count*INTERVAL,json.dumps(ships)))
