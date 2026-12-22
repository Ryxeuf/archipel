// Private v2 generator and destination selection. Compiled only by the Node simulator.
const starters=[{id:'p0',name:'Port-Libre',x:52,y:85,port:true,prod:'food'},{id:'p1',name:'Boisvert',x:153,y:49,port:true,prod:'wood'},{id:'p2',name:'Rochefer',x:180,y:170,port:true,prod:'iron'},{id:'i0',name:'Île des Brumes',x:110,y:126},{id:'i1',name:'Récif des Lanternes',x:58,y:187},{id:'i2',name:'Anse du Silence',x:209,y:90}];

function coastalBlock(cx, cy) {
  if (W.geography !== 2) return true;
  const rx = Math.floor(cx / 4), ry = Math.floor(cy / 4);
  const roll = rng(W.seed + '|archipelago|' + rx + ',' + ry);
  const bx = 2 * rx + Math.floor(roll() * 2);
  const by = 2 * ry + Math.floor(roll() * 2);
  return Math.floor(cx / 2) === bx && Math.floor(cy / 2) === by;
}

function appendOutpost(cx, cy, islands) {
  if (!coastalBlock(cx, cy)) return;
  const blockX = Math.floor(cx / 2), blockY = Math.floor(cy / 2);
  const candidates = [
    [blockX * 2, blockY * 2], [blockX * 2 + 1, blockY * 2],
    [blockX * 2, blockY * 2 + 1], [blockX * 2 + 1, blockY * 2 + 1]
  ].filter(([x, y]) => Math.max(Math.abs(x), Math.abs(y)) > 1);
  if (!candidates.length) return;

  // Separate random streams preserve the original islands and make the result independent of visit order.
  const roll = rng(W.seed + '|outpost-block|' + blockX + ',' + blockY);
  const [x, y] = candidates[Math.floor(roll() * candidates.length)];
  if (cx !== x || cy !== y) return;

  const key = cx + ',' + cy, id = 'harbor:' + key;
  if (islands.some(i => i.id === id)) return;
  const r = rng(W.seed + '|outpost|' + key);
  const prod = GOODS[Math.floor(r() * GOODS.length)];
  const names = {wood:['des Pins', 'des Cèdres'], food:['des Pêcheurs', 'des Marées'], iron:['de la Forge', 'des Forges']};
  const name = 'Comptoir ' + names[prod][Math.floor(r() * 2)] + ' (' + cx + ', ' + cy + ')';
  islands.push({
    id, name, x:cx * SIZE + 161 + r() * 22, y:cy * SIZE + 177 + r() * 23, shape:r(),
    port:true, outpost:true, prod,
    stock:Object.fromEntries(GOODS.map(g => [g, g === prod ? 62 : 30]))
  });
}

function generate(cx,cy){let key=cx+','+cy;if(W.chunks[key])return;
  if ((cx || cy) && !coastalBlock(cx, cy)) { W.chunks[key]=[]; return; }
  const r=rng(W.seed+'|chunk|'+key);let a=[];if(cx===0&&cy===0){a=starters.map(p=>({...p,shape:r(),stock:p.port?Object.fromEntries(GOODS.map(g=>[g,g===p.prod?95:30])):null}));}else{const count=1+Math.floor(r()*3);for(let n=0;n<count;n++){let id=`${key}:${n}`;a.push({id,name:['Anse','Îlot','Île','Récif'][Math.floor(r()*4)]+' '+['du Vent','des Goélands','de Corail','des Sables','du Levant','des Roches'][Math.floor(r()*6)]+' '+Math.abs(hash(id)%997),x:cx*SIZE+35+(n%2)*100+r()*45,y:cy*SIZE+35+Math.floor(n/2)*100+r()*55,shape:r(),port:false,stock:null})}}appendOutpost(cx,cy,a);W.chunks[key]=a}

function reveal(){let p=W.ship,cx=Math.floor(p.x/SIZE),cy=Math.floor(p.y/SIZE);for(let x=cx-1;x<=cx+1;x++)for(let y=cy-1;y<=cy+1;y++){let nearX=clamp(p.x,x*SIZE,(x+1)*SIZE),nearY=clamp(p.y,y*SIZE,(y+1)*SIZE);if(Math.hypot(p.x-nearX,p.y-nearY)<=vision()+20)generate(x,y)}for(let i of all())if(dist(i,p)<=vision()&&!W.cartography.surveyed[i.id]){W.seen[i.id]=true;W.cartography.surveyed[i.id]=true;W.stats.discoveries++;msg('Découverte : '+i.name);if(i.outpost)activateRegionalTrade(i)}for(let x=Math.floor((p.x-vision())/10);x<=Math.floor((p.x+vision())/10);x++)for(let y=Math.floor((p.y-vision())/10);y<=Math.floor((p.y+vision())/10);y++)if(!W.cells[x+','+y]&&dist(p,{x:x*10+5,y:y*10+5})<=vision()){W.cells[x+','+y]=1;indexChartCell(x,y)}}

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

function uncharted(place){
  return !place.port && !W.seen[place.id];
}

function hasChartOffer(){
  if(all().some(uncharted))return true;
  generate(1,0);
  return W.chunks['1,0'].some(uncharted);
}

function chartOffer(){
  const port=servicePort();
  if(!port || !hasChartOffer())return null;
  return all().filter(uncharted).sort((a,b)=>dist(port,a)-dist(port,b)||a.id.localeCompare(b.id))[0];
}

const MARITIME_MISSION_ID = 'beyond-known-waters';
const MARITIME_MISSION_OFFERS = [
  {
    id:MARITIME_MISSION_ID,
    type:'delivery',
    title:'Au-delà des eaux connues',
    description:'Un comptoir isolé manque de bois pour consolider ses quais. Rassemblez la cargaison et livrez-la à ses habitants.',
    issuer:'Capitainerie de Port-Libre',
    originId:'p0',
    destinationRange:{min:3000,max:3550},
    objectives:[{good:'wood', quantity:20}],
    conditions:{requiresDocking:true, expiresAt:null},
    reward:{gold:240}
  }
];

function selectMissionOutpost(offer) {
  const {min, max} = offer.destinationRange;
  const origin = starters.find(port => port.id === offer.originId);
  const candidates = [];

  // Preview the same outposts the world generates, without populating the explored map.
  for (let cx = Math.floor((origin.x - max) / SIZE); cx <= Math.floor((origin.x + max) / SIZE); cx++) {
    for (let cy = Math.floor((origin.y - max) / SIZE); cy <= Math.floor((origin.y + max) / SIZE); cy++) {
      const preview = [];
      appendOutpost(cx, cy, preview);
      if (!preview.length) continue;
      const [{id, name, x, y, port, outpost}] = preview;
      const distance = dist(origin, {x,y});
      if (distance >= min && distance <= max) candidates.push({id, name, x, y, port, outpost, cx, cy});
    }
  }

  const roll = rng(W.seed + '|mission-destination|' + offer.id);
  return candidates[Math.floor(roll() * candidates.length)];
}

function prepareMissionDestination(mission) {
  const destination = missionDestination(mission);
  if (!destination) return false;
  if (!island(destination.id) && Number.isInteger(destination.cx) && Number.isInteger(destination.cy)) {
    generate(destination.cx, destination.cy);
  }
  return island(destination.id)?.port === true;
}

function issueMissions() {
  for (const offer of MARITIME_MISSION_OFFERS) {
    if (maritimeMission(offer.id)) continue;
    const destination = selectMissionOutpost(offer);
    if (!destination) continue;
    const {id, type, title, description, issuer, originId, objectives, conditions, reward} = offer;
    W.missions.push({
      id, type, title, description, issuer, originId, destination,
      objectives:objectives.map(objective => ({...objective})),
      conditions:{...conditions}, reward:{...reward}, status:'available'
    });
  }

  for (const mission of maritimeMissions()) {
    mission.acceptedAt ??= null;
    mission.completedAt ??= null;
    mission.progress = {departed:false, arrived:false, delivered:{}, rewardPaid:0, ...mission.progress};
    mission.history ??= [];
    if (ACTIVE_MARITIME_STATUSES.has(mission.status)) prepareMissionDestination(mission);
  }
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

function selectCombatTarget() {
  const origin = island('p0');
  const {minDistance, maxDistance} = COMBAT_RULES;
  const roll = rng(W.seed + '|combat|brisants');
  const clearance = 32;
  for (let attempt = 0; attempt < 24; attempt++) {
    const angle = roll() * Math.PI * 2;
    const distance = minDistance + roll() * (maxDistance - minDistance);
    const point = {x: origin.x + Math.cos(angle) * distance, y: origin.y + Math.sin(angle) * distance};
    if (adventureIslandsAround(point, clearance).every(place => dist(point, place) >= clearance)) {
      return makeCombatTarget(point);
    }
  }
  // The sector intersection lies in open water within the contract's radius.
  return makeCombatTarget({x: SIZE, y: -SIZE});
}

function localGrid(i) {
  if (!W.local[i.id]) {
    const roll = rng(W.seed + '|local|' + i.id);
    const cells = [];
    for (let y=0;y<7;y++) {
      for (let x=0;x<7;x++) {
        const v=roll();
        const kind=x===0&&y===0?'landing':i.port?'street':v<.18?'tree':v<.28?'rock':v<.38?'food':'grass';
        cells.push({x,y,kind,qty:kind==='tree'?3:kind==='food'?2:0});
      }
    }
    if (i.id === 'i0') {
      for (const cell of cells) {
        if (((cell.y===0&&cell.x<=5)||(cell.x===5&&cell.y<=4)) && cell.kind==='rock') cell.kind='grass';
      }
      Object.assign(cells.find(c=>c.x===5&&c.y===4),{kind:'clue',qty:1});
    }
    W.local[i.id]=cells;
  }
  const cells = W.local[i.id];
  if (i.port) arrangePort(i, cells);
  return cells;
}
