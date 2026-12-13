const ADVENTURE_TITLE = 'Le dernier fanal';
const ADVENTURE_RULES = {wreckMinDistance: 560, wreckMaxDistance: 760, wreckRange: 10, reward: 90};
const ADVENTURE_WRECK_ID = 'adventure:last-fanal:wreck';
const ENCOUNTER_RANGE = 85;
const ENCOUNTER_EXPIRY = 120;
const ADVENTURE_ENCOUNTERS = [
  {
    id: 'net-fishers', distance: 280, name: 'Les pêcheurs du Sillage',
    description: 'Un équipage relève ses filets et propose une part de sa pêche.',
    offer: {direction: 'buy', good: 'food', quantity: 3, gold: 12, label: 'Acheter 3 vivres · 12 PO'}
  },
  {
    id: 'coastal-carrier', distance: 950, name: 'Le caboteur des Balises',
    description: 'Un caboteur cherche quelques pièces de bois pour consolider son pont.',
    offer: {direction: 'sell', good: 'wood', quantity: 3, gold: 24, label: 'Vendre 3 bois · 24 PO'}
  }
];

const ADVENTURE_STAGES = ['available', 'wreck', 'treasure', 'completed'];

function normalizeAdventures() {
  const saved = W.adventure;
  let stage = ADVENTURE_STAGES.includes(saved?.stage) ? saved.stage : 'available';
  const wreck = saved?.wreck?.id === ADVENTURE_WRECK_ID && [saved.wreck.x, saved.wreck.y].every(Number.isFinite)
    ? saved.wreck : null;
  const place = saved?.treasure?.id && island(saved.treasure.id);
  const tile = saved?.treasure?.tile;
  const validTile = [tile?.x, tile?.y].every(value => Number.isInteger(value) && value >= 0 && value <= 6);
  const treasure = place && !place.port && validTile
    ? {id: place.id, name: place.name, x: place.x, y: place.y, tile, status: stage === 'completed' ? 'opened' : 'buried'}
    : null;

  if (stage === 'treasure' && !treasure) stage = 'wreck';
  if (stage === 'wreck' && !wreck) stage = 'available';
  W.adventure = {
    stage, wreck, treasure, reward: ADVENTURE_RULES.reward,
    acceptedAt: saved?.acceptedAt ?? null, recoveredAt: saved?.recoveredAt ?? null, completedAt: saved?.completedAt ?? null,
    history: Array.isArray(saved?.history) ? saved.history.filter(event =>
      ADVENTURE_STAGES.includes(event?.stage) && Number.isFinite(event.time) && typeof event.message === 'string') : []
  };

  const traffic = W.adventureTraffic;
  const entries = Array.isArray(traffic?.events) ? traffic.events : [];
  const events = [];
  for (const {id} of ADVENTURE_ENCOUNTERS) {
    const records = entries.filter(event => event?.id === id && [event.x, event.y, event.encounteredAt].every(Number.isFinite));
    const event = records.find(event => ['traded', 'passed', 'expired'].includes(event.status)) ||
      records.find(event => event.status === 'active');
    if (event) events.push(event);
  }
  W.adventureTraffic = {distance: Number.isFinite(traffic?.distance) ? Math.max(0, traffic.distance) : 0, events};
}

function adventureMapMarkers() {
  const adventure = W.adventure;
  if (adventure.stage === 'wreck' && adventure.wreck) return [{...adventure.wreck, adventure: 'wreck'}];
  if (adventure.stage === 'treasure' && adventure.treasure) {
    const place = island(adventure.treasure.id);
    if (place) return [{...place, adventure: 'treasure'}];
  }
  return [];
}

function adventurePlace(id) {
  return adventureMapMarkers().find(place => place.id === id) || null;
}

function adventureDestination() {
  return adventureMapMarkers()[0] || null;
}

function treasureTile() {
  const treasure = W.adventure.treasure;
  return treasure && scene === treasure.id ? {...treasure.tile} : null;
}

function adventureIslandsAround(point, radius) {
  const islands = [];
  for (let cx = Math.floor((point.x - radius) / SIZE); cx <= Math.floor((point.x + radius) / SIZE); cx++) {
    for (let cy = Math.floor((point.y - radius) / SIZE); cy <= Math.floor((point.y + radius) / SIZE); cy++) {
      generate(cx, cy);
      islands.push(...W.chunks[cx + ',' + cy]);
    }
  }
  return islands;
}

function selectAdventureWreck(origin) {
  const roll = rng(W.seed + '|adventure|last-fanal|wreck');
  const {wreckMinDistance, wreckMaxDistance} = ADVENTURE_RULES;
  const clearance = 32;
  for (let attempt = 0; attempt < 24; attempt++) {
    const angle = roll() * Math.PI * 2;
    const distance = wreckMinDistance + roll() * (wreckMaxDistance - wreckMinDistance);
    const point = {x: origin.x + Math.cos(angle) * distance, y: origin.y + Math.sin(angle) * distance};
    if (adventureIslandsAround(point, clearance).every(place => dist(point, place) >= clearance)) return point;
  }
  // The procedural islands are inset from sector edges, leaving this intersection in open water.
  return {x: 3 * SIZE, y: 0};
}

function selectTreasureIsland(wreck) {
  const nearby = adventureIslandsAround(wreck, SIZE).filter(place => !place.port)
    .map(place => ({place, distance: dist(wreck, place)}))
    .sort((a, b) => a.distance - b.distance || a.place.id.localeCompare(b.place.id, 'fr'));
  const target = nearby.find(item => item.distance >= 85 && item.distance <= SIZE) || nearby[0];
  // In open ocean the nearest treasure island may lie beyond the wreck's sector.
  if (target) return target.place;
  return adventureIslandsAround(wreck, 4 * SIZE).filter(place => !place.port)
    .sort((a,b) => dist(wreck,a) - dist(wreck,b) || a.id.localeCompare(b.id))[0];
}

function selectTreasureTile(place) {
  const cells = new Map(localGrid(place).map(cell => [cell.x + ',' + cell.y, cell]));
  const landing = {x: 0, y: 0};
  const reachable = [cells.get('0,0') || landing];
  const visited = new Set(['0,0']);
  for (let index = 0; index < reachable.length; index++) {
    const {x, y} = reachable[index];
    for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const key = (x + dx) + ',' + (y + dy);
      const neighbor = cells.get(key);
      if (!neighbor || visited.has(key) || neighbor.kind === 'rock' || SERVICES[neighbor.kind]) continue;
      visited.add(key);
      reachable.push(neighbor);
    }
  }
  const grass = reachable.filter(cell => cell.kind === 'grass');
  if (!grass.length) return landing;
  const roll = rng(W.seed + '|adventure|last-fanal|treasure|' + place.id);
  const {x, y} = grass[Math.floor(roll() * grass.length)];
  return {x, y};
}

function adventureDecision(message = '') {
  return {allowed: !message, message};
}

function adventureStartDecision() {
  if (W.adventure.stage !== 'available') return adventureDecision('Cette aventure a déjà été ouverte.');
  if (servicePort()?.id !== 'p0') return adventureDecision('Cette rumeur se recueille à Port-Libre.');
  return adventureDecision();
}

function wreckDecision() {
  const {stage, wreck} = W.adventure;
  if (stage !== 'wreck' || !wreck) return adventureDecision('Aucune épave à fouiller pour cette aventure.');
  if (scene || W.ship.target) return adventureDecision('Restez à bord et arrêtez le navire pour fouiller l’épave.');
  if (dist(W.ship, wreck) > ADVENTURE_RULES.wreckRange) {
    return adventureDecision('Approchez-vous à ' + ADVENTURE_RULES.wreckRange + ' unités de l’épave.');
  }
  return adventureDecision();
}

function treasureDecision() {
  if (W.adventure.stage !== 'treasure') return adventureDecision('Aucun coffre à ouvrir pour cette aventure.');
  const tile = treasureTile();
  if (!tile) return adventureDecision('Débarquez sur l’île indiquée par la carte du trésor.');
  if (path.length || localPos.x !== tile.x || localPos.y !== tile.y) {
    return adventureDecision('Rejoignez la case du coffre à pied.');
  }
  return adventureDecision();
}

function advanceAdventure(stage, message) {
  W.adventure.stage = stage;
  W.adventure.history.push({stage, time: W.time, message});
  msg(message);
  save(false);
  render();
  return true;
}

function startAdventure() {
  if (!adventureStartDecision().allowed) return false;
  W.adventure.wreck = {
    id: ADVENTURE_WRECK_ID, name: 'Épave du Dernier Fanal', port: false,
    ...selectAdventureWreck(island('p0'))
  };
  W.adventure.acceptedAt = W.time;
  return advanceAdventure('wreck', 'Une rumeur de Port-Libre indique l’emplacement de l’épave du Dernier Fanal.');
}

function recoverWreck() {
  if (!wreckDecision().allowed) return false;
  const place = selectTreasureIsland(W.adventure.wreck);
  if (!place) return false;
  const {id, name, x, y} = place;
  W.adventure.treasure = {id, name, x, y, tile: selectTreasureTile(place), status: 'buried'};
  W.adventure.recoveredAt = W.time;
  return advanceAdventure('treasure', 'La carte repêchée dans l’épave situe un coffre sur ' + name + '.');
}

function claimTreasure() {
  if (!treasureDecision().allowed) return false;
  const adventure = W.adventure;
  W.ship.gold += adventure.reward;
  adventure.treasure.status = 'opened';
  adventure.completedAt = W.time;
  return advanceAdventure('completed', 'Le coffre du Dernier Fanal est ouvert. Vous emportez ' + adventure.reward + ' PO.');
}

function recordAdventurePassage(distance) {
  if (scene || !Number.isFinite(distance) || distance <= 0) return false;
  const traffic = W.adventureTraffic;
  traffic.distance += distance;
  let pending = traffic.events.find(event => event.status === 'active');
  let changed = false;
  if (pending && dist(W.ship, pending) > ENCOUNTER_EXPIRY) {
    pending.status = 'expired';
    pending.resolvedAt = W.time;
    pending = null;
    changed = true;
  }

  const next = ADVENTURE_ENCOUNTERS.find(item => !traffic.events.some(event => event.id === item.id));
  if (!pending && next && traffic.distance >= next.distance) {
    const roll = rng(W.seed + '|adventure-traffic|' + next.id);
    const angle = roll() * Math.PI * 2;
    const offset = 12 + roll() * 12;
    traffic.events.push({
      id: next.id, x: W.ship.x + Math.cos(angle) * offset, y: W.ship.y + Math.sin(angle) * offset,
      status: 'active', encounteredAt: W.time, resolvedAt: null
    });
    msg('Rencontre en mer · ' + next.name + '.');
    changed = true;
  }

  if (changed) save(false);
  return changed;
}

function activeEncounter() {
  if (scene || W.combat?.stage==='engaged') return null;
  const event = W.adventureTraffic.events.find(item => item.status === 'active');
  if (!event || dist(W.ship, event) > ENCOUNTER_EXPIRY) return null;
  const {name, description, offer} = ADVENTURE_ENCOUNTERS.find(item => item.id === event.id);
  return {...event, name, description, offer: {...offer}};
}

function encounterDecision(action) {
  const encounter = activeEncounter();
  if (!encounter) return adventureDecision('Aucune rencontre à portée.');
  if (action === 'pass') return adventureDecision();
  if (action !== 'trade') return adventureDecision('Choisissez de commercer ou de poursuivre la route.');
  if (dist(W.ship, encounter) > ENCOUNTER_RANGE) return adventureDecision('Approchez-vous à ' + ENCOUNTER_RANGE + ' unités pour échanger.');

  const {direction, good, quantity, gold} = encounter.offer;
  if (direction === 'buy') {
    if (W.ship.gold < gold) return adventureDecision('Votre trésorerie est insuffisante.');
    if (!canStow(good, quantity)) return adventureDecision('Votre cale ne peut pas accueillir le lot.');
  } else if (W.ship.inv[good] < quantity) {
    return adventureDecision('Vous n’avez pas assez de marchandises en cale.');
  }
  return adventureDecision();
}

function resolveEncounter(action) {
  if (!encounterDecision(action).allowed) return false;
  const encounter = activeEncounter();
  const event = W.adventureTraffic.events.find(item => item.id === encounter.id);
  if (action === 'trade') {
    const {direction, good, quantity, gold, label} = encounter.offer;
    const cargoSign = direction === 'buy' ? 1 : -1;
    W.ship.inv[good] += cargoSign * quantity;
    W.ship.gold -= cargoSign * gold;
    W.stats.trades++;
    event.status = 'traded';
    msg('Échange avec ' + encounter.name + ' · ' + label + '.');
  } else {
    event.status = 'passed';
    msg('Vous poursuivez votre route après avoir croisé ' + encounter.name + '.');
  }
  event.resolvedAt = W.time;
  save(false);
  render();
  return true;
}
