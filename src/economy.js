const ECONOMY = {
  interval: 8,
  merchantSpeed: 13,
  merchantCapacity: 12,
  merchantFunds: 360,
  turnaround: 2,
  minLaneDistance: 220,
  maxLaneDistance: 950,
  ledgerLimit: 24
};

function marketProfile(port) {
  const production = port.prod;
  const targets = {}, floors = {}, demand = {};
  const roll = rng(W.seed + '|market|' + port.id);
  const output = port.outpost ? 8 + Math.floor(roll() * 5) : 12;
  for (const good of GOODS) {
    const producedHere = good === production;
    if (port.outpost) {
      targets[good] = producedHere ? 106 + Math.floor(roll() * 25) : 22 + Math.floor(roll() * 10);
      floors[good] = producedHere ? 18 + Math.floor(roll() * 7) : 7 + Math.floor(roll() * 5);
      demand[good] = producedHere ? 0 : (good === 'food' ? 4 : 2) + Math.floor(roll() * 3);
    } else {
      targets[good] = producedHere ? 180 : 28;
      floors[good] = producedHere ? 12 : 0;
      demand[good] = producedHere ? 0 : 3;
    }
  }
  return {production, targets, floors, output, demand};
}

function updateOutpostStocks(port) {
  const {production, targets, floors, output, demand} = marketProfile(port);
  for (const good of GOODS) {
    const stock = port.stock[good];
    if (good === production) {
      if (stock < targets[good]) port.stock[good] = Math.min(targets[good], stock + output);
    } else {
      // Local subsistence slowly restores a minimum supply after market purchases.
      port.stock[good] = stock < floors[good] ? stock + 1 : Math.max(floors[good], stock - demand[good]);
    }
  }
}

function economyRecord(data) {
  return data && typeof data === 'object' && !Array.isArray(data) ? data : {};
}

function normalizeEconomy() {
  const previous = W.economy;
  const availablePorts = ports();
  const knownIds = new Set(availablePorts.map(port => port.id));
  const ships = Array.isArray(previous?.ships) ? previous.ships : [];
  const ledger = Object.entries(economyRecord(previous?.ledger))
    .filter(([id, events])=>knownIds.has(id)&&Array.isArray(events))
    .map(([id, events])=>[id,events.filter(event=>validMarketFlow(event)&&Number.isFinite(event.t)).slice(0,ECONOMY.ledgerLimit)]);
  const observations = Object.entries(economyRecord(previous?.observations))
    .filter(([id, quote])=>knownIds.has(id)&&Number.isFinite(quote?.t)&&GOODS.every(good=>{
      const item=quote.goods?.[good];
      return [item?.stock,item?.buy,item?.sell].every(value=>Number.isSafeInteger(value)&&value>=0);
    }));
  const merchants=new Map();
  for(const ship of ships)if(validRegionalMerchant(ship,knownIds))merchants.set(ship.id,ship);
  W.economy = {
    ships: [...merchants.values()],
    ledger: Object.fromEntries(ledger),
    observations: Object.fromEntries(observations),
    activated: economyRecord(previous?.activated)
  };
  for (const port of availablePorts) {
    if (port.outpost && W.seen[port.id]) activateRegionalTrade(port);
  }
}

function validRegionalMerchant(ship, knownIds) {
  if(!Array.isArray(ship?.ends)||ship.ends.length!==2||ship.ends[0]===ship.ends[1]||
    !ship.ends.every(id=>knownIds.has(id))||ship.id!=='regional:'+[...ship.ends].sort().join('|')||
    typeof ship.name!=='string'||![ship.x,ship.y,ship.gold].every(Number.isFinite)||ship.gold<0||
    !Number.isSafeInteger(ship.wait)||ship.wait<0||!Number.isSafeInteger(ship.qty)||
    ship.qty<0||ship.qty>ECONOMY.merchantCapacity)return false;
  if(ship.target) {
    return ship.at===null&&ship.ends.includes(ship.target)&&ship.ends.includes(ship.origin)&&
      ship.origin!==ship.target&&(ship.qty===0?ship.goods===null:GOODS.includes(ship.goods));
  }
  return ship.ends.includes(ship.at)&&ship.qty===0&&ship.goods===null;
}

function regionalMerchants() {
  return W.economy?.ships || [];
}

function marketHistory(portId) {
  const history = W.economy?.ledger?.[portId];
  return Array.isArray(history) ? history : [];
}

function validMarketFlow(event) {
  return GOODS.includes(event?.good)&&Number.isSafeInteger(event.qty)&&event.qty>0&&
    ['merchant','delivery','buy','sell'].includes(event.kind);
}

function recordMarketFlow(portId, event) {
  if(!W.economy||!island(portId)?.port||!validMarketFlow(event))return false;
  W.economy.ledger[portId] = [{...event, t: W.time}, ...marketHistory(portId)].slice(0, ECONOMY.ledgerLimit);
  return true;
}

function regionalIncoming(portId) {
  return regionalMerchants().filter(ship => ship.target === portId && ship.goods && ship.qty > 0);
}

function regionalNeighbors(port) {
  const candidates = [...pactPorts()];
  const cx = Math.floor(port.x / SIZE), cy = Math.floor(port.y / SIZE);
  const maxDistance = W.geography === 2 ? 8 * SIZE : ECONOMY.maxLaneDistance;
  const radius = Math.ceil(maxDistance / SIZE);
  for (let x = cx - radius; x <= cx + radius; x++) {
    for (let y = cy - radius; y <= cy + radius; y++) appendOutpost(x, y, candidates);
  }
  const neighbors = candidates.map(candidate => ({candidate, distance: dist(port, candidate)}))
    .filter(({candidate, distance}) => candidate.prod !== port.prod &&
      distance >= ECONOMY.minLaneDistance && distance <= maxDistance)
    .sort((a, b) => a.distance - b.distance || a.candidate.id.localeCompare(b.candidate.id, 'fr'));
  return GOODS.filter(good => good !== port.prod)
    .map(good => neighbors.find(({candidate}) => candidate.prod === good)?.candidate)
    .filter(Boolean);
}

function activateRegionalTrade(port) {
  if (!port?.outpost || !W.economy || !W.seen[port.id] || W.economy.activated[port.id]) return false;
  const ships = regionalMerchants();
  const lanes = new Set(ships.map(ship => ship.id));
  const shipNames = ['L’Hirondelle', 'Le Caboteur', 'La Clémence', 'La Gabare',
    'L’Écume', 'Le Passe-Marée', 'Le Corail', 'La Sittelle'];
  let created = false;
  for (const neighbor of regionalNeighbors(port)) {
    const ends = [port.id, neighbor.id].sort();
    const id = 'regional:' + ends.join('|');
    if (lanes.has(id)) continue;
    generate(Math.floor(neighbor.x / SIZE), Math.floor(neighbor.y / SIZE));
    const key = hash(W.seed + '|' + id);
    const berth = island(ends[key % ends.length]);
    ships.push({
      id, ends, name: shipNames[(key >>> 8) % shipNames.length],
      x: berth.x, y: berth.y, at: berth.id, origin: null, target: null,
      goods: null, qty: 0, gold: ECONOMY.merchantFunds, wait: 0
    });
    lanes.add(id);
    created = true;
  }
  W.economy.activated[port.id] = true;
  return created;
}

function regionalShipment(ship, source, destination, inbound) {
  const good = source.prod;
  const buyPrice = price(source, good, 'buy');
  const destinationStock = destination.stock[good] + (inbound.get(destination.id)?.[good] || 0);
  const qty = Math.min(
    ECONOMY.merchantCapacity,
    source.stock[good] - marketProfile(source).floors[good],
    marketProfile(destination).targets[good] - destinationStock,
    Math.floor(ship.gold / buyPrice)
  );
  if (!Number.isInteger(qty) || qty <= 0) return null;
  // Avoid loading a second hold against demand already covered by another ship.
  const expectedMarket = {...destination, stock: {...destination.stock, [good]: destinationStock}};
  return price(expectedMarket, good, 'sell') > buyPrice ? {good, qty, buyPrice} : null;
}

function reserveRegionalCargo(inbound, ship) {
  if (!ship.target || !ship.goods) return;
  const cargo = inbound.get(ship.target) || {};
  cargo[ship.goods] = (cargo[ship.goods] || 0) + ship.qty;
  inbound.set(ship.target, cargo);
}

function regionalEconomyTick() {
  const ships = regionalMerchants();
  if (!ships.length) return;
  const locations = new Map(ports().map(port => [port.id, port]));
  const inbound = new Map();
  for (const ship of ships)reserveRegionalCargo(inbound, ship);
  for (const ship of ships) {
    if (ship.target) continue;
    if (ship.wait > 0) {
      ship.wait--;
      continue;
    }
    const source = locations.get(ship.at);
    const destination = locations.get(ship.ends.find(id => id !== ship.at));
    if (!source || !destination || !merchantCanNavigate(ship)) continue;
    const cargo = regionalShipment(ship, source, destination, inbound);
    if (!cargo && !regionalShipment(ship, destination, source, inbound)) continue;
    ship.at = null;
    ship.origin = source.id;
    ship.target = destination.id;
    if (cargo) {
      const {good, qty, buyPrice} = cargo;
      const value = buyPrice * qty;
      ship.goods = good;
      ship.qty = qty;
      ship.gold -= value;
      source.stock[good] -= qty;
      reserveRegionalCargo(inbound, ship);
      recordMarketFlow(source.id, {kind: 'merchant', direction: 'out', good, qty,
        merchantId: ship.id, shipName: ship.name, counterpart: destination.id, unitPrice: buyPrice, value});
    }
  }
}

function advanceRegionalTraffic(dt) {
  let locations, arrived = false;
  for (const ship of regionalMerchants()) {
    if (!ship.target) continue;
    locations ??= new Map(ports().map(port => [port.id, port]));
    const destination = locations.get(ship.target);
    if (!destination || !move(ship, destination, ECONOMY.merchantSpeed * dt)) continue;
    if (ship.goods && ship.qty > 0) {
      const {goods: good, qty} = ship;
      const unitPrice = price(destination, good, 'sell');
      const value = unitPrice * qty;
      destination.stock[good] += qty;
      ship.gold += value;
      W.stats.npcTrades++;
      recordMarketFlow(destination.id, {kind: 'merchant', direction: 'in', good, qty,
        merchantId: ship.id, shipName: ship.name, counterpart: ship.origin, unitPrice, value});
    }
    Object.assign(ship, {at: destination.id, target: null, goods: null, qty: 0, wait: ECONOMY.turnaround});
    arrived = true;
  }
  return arrived;
}
