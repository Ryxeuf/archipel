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

const ACTIVE_MARITIME_STATUSES = new Set(['accepted', 'in_progress', 'objectives_complete']);

function maritimeMissions() {
  return W.missions;
}

function maritimeMission(id) {
  return maritimeMissions().find(mission => mission.id === id);
}

function activeMaritimeMissions() {
  return maritimeMissions().filter(mission => ACTIVE_MARITIME_STATUSES.has(mission.status));
}

function missionDestination(mission) {
  return mission?.destination ?? null;
}

function missionMapDestinations() {
  const destinations = new Map();
  for (const mission of activeMaritimeMissions()) {
    const destination = missionDestination(mission);
    if (destination) destinations.set(destination.id, destination);
  }
  return [...destinations.values()];
}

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

function normalizeMissions() {
  if (!Array.isArray(W.missions)) W.missions = [];
  const ids=new Set();
  for(const mission of W.missions) {
    if(!validMaritimeMission(mission)||ids.has(mission.id))throw Error('Mission de sauvegarde invalide');
    ids.add(mission.id);
  }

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

function validMaritimeMission(mission) {
  if(!mission || typeof mission.id!=='string' || typeof mission.title!=='string' ||
    typeof mission.type!=='string'||typeof mission.issuer!=='string'||typeof mission.originId!=='string')return false;
  const {destination,objectives,reward,status,history}=mission;
  return !!destination && typeof destination.id==='string' && typeof destination.name==='string' &&
    Number.isFinite(destination.x) && Number.isFinite(destination.y) &&
    Array.isArray(objectives) && objectives.length>0 && objectives.every(item=>
      GOODS.includes(item?.good)&&Number.isInteger(item.quantity)&&item.quantity>0) &&
    Number.isFinite(reward?.gold) && reward.gold>=0 &&
    (ACTIVE_MARITIME_STATUSES.has(status) || ['available','completed','abandoned','failed'].includes(status)) &&
    (history==null || Array.isArray(history)&&history.every(entry=>Number.isFinite(entry?.time)));
}

function transitionMaritimeMission(mission, status) {
  if (mission.status === status) return false;
  mission.status = status;
  mission.history.push({status, time:W.time});
  return true;
}

function acceptMaritimeMission(id) {
  const mission = maritimeMission(id);
  if (mission?.status !== 'available' || servicePort()?.id !== mission.originId || !prepareMissionDestination(mission)) {
    return false;
  }
  mission.acceptedAt = W.time;
  transitionMaritimeMission(mission, 'accepted');
  msg('Mission acceptée : « ' + mission.title + ' ». Destination : ' + mission.destination.name + '.');
  save(false);
  render();
  return true;
}

function abandonMaritimeMission(id) {
  const mission = maritimeMission(id);
  if (!ACTIVE_MARITIME_STATUSES.has(mission?.status)) return false;
  transitionMaritimeMission(mission, 'abandoned');
  withdrawMissionCourse(mission.destination.id);
  msg('Mission abandonnée : « ' + mission.title + ' ».');
  save(false);
  render();
  return true;
}

function missionDeliveryCargo(mission, port) {
  if (mission.type !== 'delivery' || !port || port.id !== mission.destination?.id || !mission.objectives?.length) {
    return null;
  }
  const cargo = {};
  for (const {good, quantity} of mission.objectives) {
    if (!GOODS.includes(good) || !Number.isInteger(quantity) || quantity <= 0) return null;
    cargo[good] = (cargo[good] || 0) + quantity;
  }
  return Object.entries(cargo).every(([good, quantity]) => W.ship.inv[good] >= quantity) ? cargo : null;
}

function maritimeMissionExpired(mission) {
  const expiresAt = mission.conditions?.expiresAt;
  return Number.isFinite(expiresAt) && W.time >= expiresAt;
}

function refreshMissionStates() {
  const activeMissions = activeMaritimeMissions();
  if (!activeMissions.length) return false;
  const port = servicePort();
  let changed = false;

  for (const mission of activeMissions) {
    if (maritimeMissionExpired(mission)) {
      transitionMaritimeMission(mission, 'failed');
      withdrawMissionCourse(mission.destination.id);
      msg('Mission échouée : « ' + mission.title + ' ».');
      changed = true;
      continue;
    }
    if (!mission.progress.departed && port?.id !== mission.originId) {
      mission.progress.departed = true;
      changed = true;
    }
    if (!mission.progress.arrived && port && port.id === mission.destination?.id) {
      mission.progress.arrived = true;
      changed = true;
    }
    let status = mission.progress.departed ? 'in_progress' : 'accepted';
    if (missionDeliveryCargo(mission, port)) status = 'objectives_complete';
    changed = transitionMaritimeMission(mission, status) || changed;
  }

  return changed;
}

function markMissionVoyage(destinationId) {
  let changed = false;
  for (const mission of activeMaritimeMissions()) {
    if (mission.destination?.id === destinationId && !mission.progress.departed) {
      mission.progress.departed = true;
      transitionMaritimeMission(mission, 'in_progress');
      changed = true;
    }
  }
  return changed;
}

function deliverMaritimeMission(id) {
  const mission = maritimeMission(id);
  if (!ACTIVE_MARITIME_STATUSES.has(mission?.status) || maritimeMissionExpired(mission) ||
    mission.completedAt!==null || mission.progress.rewardPaid>0)return false;
  const port = servicePort();
  const cargo = missionDeliveryCargo(mission, port);
  const gold = mission.reward?.gold;
  if (!cargo || !Number.isFinite(gold) || gold < 0) return false;

  for (const [good, quantity] of Object.entries(cargo)) {
    W.ship.inv[good] -= quantity;
    port.stock[good] += quantity;
    recordMarketFlow(port.id,{kind:'delivery',good,qty:quantity,missionTitle:mission.title});
  }
  W.ship.gold += gold;
  Object.assign(mission.progress, {departed:true, arrived:true, delivered:cargo, rewardPaid:gold});
  mission.completedAt = W.time;
  transitionMaritimeMission(mission, 'objectives_complete');
  transitionMaritimeMission(mission, 'completed');
  msg('Mission accomplie : « ' + mission.title + ' ». Cargaison livrée à ' + port.name + ' (' + gold + ' PO).');
  save(false);
  render();
  return true;
}
