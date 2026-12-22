const ROLES={rest:'Repos',navigation:'Navigation',fishing:'Pêche',lookout:'Observation',repair:'Entretien',harvest:'Récolte'};
const ENCOUNTER_RANGE=85;
const path=[];
const localPos=W.playerLocalPos||{x:0,y:0};
function syncCrew(){W.ship.crew=members().length}

function setRole(id,role){
  const actor=id===W.captain.id?W.captain:members().find(member=>member.id===id);
  if(!actor||!Object.hasOwn(ROLES,role)||actor.role===role)return;
  actor.role=role;
  actor.work=0;
  
  msg(actor.name+' : '+ROLES[role]+'.');
  reveal();
  
  
}

function crewLimit(){return fittingCrewLimit()}

function trade(g,side,quotedTotal,quotedPort){
  const p=servicePort(),s=W.ship,n=5;
  const result={good:g,side,port:p?.id,status:'unavailable'};
  if(!p||W.combat.stage==='engaged'||(quotedPort!==undefined&&quotedPort!==p.id))return result;
  const v=price(p,g,side)*n;
  result.total=v;
  if(side==='buy'&&p.stock[g]<n)return {...result,status:'stock'};
  if(side==='sell'&&s.inv[g]<n)return {...result,status:'cargo'};
  if(quotedTotal!==v||quotedPort!==p.id)return {...result,status:'price'};
  if(side==='buy'){
    if(s.gold<v)return {...result,status:'gold'};
    if(!canStow(g,n))return {...result,status:'capacity'};
    p.stock[g]-=n;s.gold-=v;s.inv[g]+=n;
  }else{
    s.inv[g]-=n;p.stock[g]+=n;s.gold+=v;
  }
  W.stats.trades++;
  recordMarketFlow(p.id,{kind:side,good:g,qty:n,value:v});
  msg(`${side==='buy'?'Achat':'Vente'} : ${n} ${NAMES[g].toLowerCase()} (${v} PO).`);
  return {...result,status:'done'};
}

function repair() {
  const ship=W.ship,cost=repairCost();
  if(W.combat.stage==='engaged')return;
  if(ship.inv.wood<cost||ship.hp>=100||!workDecision('repair',W.captain,{aboard:!scene,immediate:true}).allowed)return;
  ship.inv.wood-=cost;
  ship.hp=Math.min(100,ship.hp+15+Math.floor(Math.max(W.captain.skills.repair,bestSkill('repair'))/10));
  gain(W.captain,'repair',PRACTICE_XP.repair);
  msg('Réparation de la coque : '+cost+' bois.');
  
  
}

function recruit(id){let s=W.ship,p=servicePort();if(!p||s.gold<CONFIG.hireCost||s.crew>=crewLimit())return;let pool=candidates(p),i=pool.people.findIndex(m=>m.id===id);if(i<0)return;let m=pool.people.splice(i,1)[0];s.gold-=CONFIG.hireCost;s.sailors.push(m);syncCrew();let serial=pool.serial++;const candidate=makeSailor(p.id+'-'+serial,p.id+'-'+serial);pool.people.push(candidate);ensurePortLibreNavigator(pool,p,candidate);msg(m.name+' rejoint l’équipage. Affectez-lui une tâche.');}

function dismiss(id){let s=W.ship,m=members().find(m=>m.id===id);if(!servicePort()||!m||m.debt)return;s.sailors=s.sailors.filter(a=>a.id!==id);syncCrew();forgetTrainingParticipant(m.id);msg(m.name+' quitte l’équipage au port.');}

function harvestFromCell(cell,good,actor) {
  const context={aboard:false,immediate:actor===W.captain};
  if(!cell.qty||!canStow(good)||!workDecision('harvest',actor,context).allowed)return 0;
  const bonus=cell.qty>=2&&canStow(good,2)&&workDecision('harvestBonus',actor,context).allowed;
  const amount=bonus?2:1;
  cell.qty-=amount;
  W.ship.inv[good]+=amount;
  W.stats.harvest+=amount;
  if(actor.contribution)actor.contribution.harvest+=amount;
  gain(actor,'harvest',PRACTICE_XP.harvest*amount);
  return amount;
}

function harvest() {
  if(!scene||path.length)return;
  const cell=(W.local[scene]||[]).find(c=>c.x===localPos.x&&c.y===localPos.y);
  if(!cell?.qty)return;
  if(cell.kind==='clue') {
    W.quest=1;
    cell.qty=0;
    msg('Témoignage retrouvé : '+W.story.clue);
    
    return;
  }
  const good=cell.kind==='tree'?'wood':'food';
  const amount=harvestFromCell(cell,good,W.captain);
  if(!amount)return;
  let extra=0;
  for(const sailor of active('harvest')) {
    if(!cell.qty||!canStow(good))break;
    extra+=harvestFromCell(cell,good,sailor);
  }
  msg('Récolte : '+amount+' '+NAMES[good].toLowerCase()+(extra?' (+'+extra+' avec l’équipage)':''));
  
  
}

function fittingCrewLimit(slots=W.ship.fittings.slots) {
  return 3+2*level('quarters')+Number(!!fittingLocation('bunks',slots));
}

// A transport contract is one five-unit lot of the origin's production.
// Legacy saves have no issued-offer identifier: preserve valid origin/destination
// pairs and completed origins, but rebuild the economic terms from the rules.
function canonicalContract(origin,destination){
  const ports=pactPorts(),p=ports.find(port=>port.id===origin);
  if(!p||origin===destination||!ports.some(port=>port.id===destination))return null;
  return {origin,destination,good:p.prod,qty:5,reward:5*BASE[p.prod]+25};
}

function normalizeContracts(){
  const state=W.contracts||{};
  const completed=Object.fromEntries(pactPorts().filter(p=>state.completed?.[p.id]===true).map(p=>[p.id,true]));
  const valid=c=>c&&!completed[c.origin]?canonicalContract(c.origin,c.destination):null;
  const last=state.lastDelivery;
  const lastDelivery=last&&completed[last.origin]?canonicalContract(last.origin,last.destination):null;
  W.contracts={active:valid(state.active),completed,offer:valid(state.offer),lastDelivery};
}

function refreshContractOffer(){
  const p=servicePort(),state=W.contracts;
  state.offer=null;
  if(!p||p.outpost||state.active||state.completed[p.id]||W.combat.stage==='engaged')return;
  const dest=pactPorts().filter(i=>i.id!==p.id).sort((a,b)=>a.stock[p.prod]-b.stock[p.prod]||a.id.localeCompare(b.id))[0];
  if(dest)state.offer=canonicalContract(p.id,dest.id);
}

function acceptContract(){
  const p=servicePort(),state=W.contracts,c=state.offer;
  if(state.active)return {status:'active'};
  if(!p||W.combat.stage==='engaged'||!c||p.id!==c.origin||state.completed[p.id])return {status:'unavailable'};
  // The quote was issued in the previous acknowledged revision, not supplied by
  // the caller. A stock change does not change the destination mid-acceptance.
  state.active=c;
  state.offer=null;
  msg('Contrat accepté : livrer '+c.qty+' '+NAMES[c.good].toLowerCase()+' à '+island(c.destination).name+'.');
  return {status:'accepted',contract:c};
}

function deliverContract(){
  const p=servicePort(),state=W.contracts,c=state.active,s=W.ship;
  if(!c||state.completed[c.origin])return {status:'inactive'};
  if(!p||W.combat.stage==='engaged'||p.id!==c.destination)return {status:'port'};
  if(s.inv[c.good]<c.qty)return {status:'cargo'};
  s.inv[c.good]-=c.qty;
  p.stock[c.good]+=c.qty;
  recordMarketFlow(p.id,{kind:'delivery',good:c.good,qty:c.qty,missionTitle:'Contrat de transport'});
  s.gold+=c.reward;
  state.completed[c.origin]=true;
  state.active=null;
  state.lastDelivery=c;
  msg('Contrat livré : '+c.reward+' PO.');
  return {status:'delivered',contract:c};
}

function abandonContract(){
  if(!W.contracts.active)return {status:'inactive'};
  W.contracts.active=null;
  msg('Contrat abandonné.');
  return {status:'abandoned'};
}

function startTraining(mentorId, apprenticeId, skill) {
  if (W.training) return false;
  const {allowed, mentor, apprentice} = trainingDecision(mentorId, apprenticeId, skill);
  if (!allowed) return false;

  W.training = {mentorId, apprenticeId, skill, hours: 0, lastWorkedAt: W.time};
  msg(mentor.name + ' commence une leçon de ' + SKILLS[skill] + ' avec ' + apprentice.name + '.');
  
  
  return true;
}

function cancelTraining() {
  if (!W.training) return false;
  W.training = null;
  msg('Formation annulée.');
  
  
  return true;
}

function forgetTrainingParticipant(id) {
  const training = W.training;
  if (!training || (training.mentorId !== id && training.apprenticeId !== id)) return false;
  W.training = null;
  msg('Formation annulée à la suite du départ d’un participant.');
  return true;
}

function maritimeMission(id) {
  return maritimeMissions().find(mission => mission.id === id);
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
  
  
  return true;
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
  
  
  return true;
}
function perform({action,args}){
  if(!Array.isArray(args))return false;
  if(action==='trade'&&(!GOODS.includes(args[0])||!['buy','sell'].includes(args[1])))return false;
  switch(action){
    case "resolveEncounter": return resolveEncounter(...args);
    case "acceptMaritimeMission": return acceptMaritimeMission(args[0]);
    case "abandonMaritimeMission": return abandonMaritimeMission(args[0]);
    case "startAdventure": return startAdventure();
    case "recoverWreck": return recoverWreck();
    case "claimTreasure": return claimTreasure();
    case "combat": return takeCombatAction(args[0]);
    case "deliverMaritimeMission": return deliverMaritimeMission(...args);
    case "cancelTraining": return cancelTraining(...args);
    case "startTraining": return startTraining(...args);
    case "acceptContract": return args.length?{status:'invalid'}:acceptContract();
    case "deliverContract": return args.length?{status:'invalid'}:deliverContract();
    case "abandonContract": return args.length?{status:'invalid'}:abandonContract();
    case "craftPart": return craftPart(args[0]);
    case "recyclePart": return recyclePart(args[0]);
    case "report": return report();
    case "upgrade": if(typeof args[0]==='string'&&Object.hasOwn(UPGRADES,args[0]))return upgrade(args[0]);return false;
    case "buyChart": {
      const offer=chartOffer();
      if(offer && (!args.length || args[0]===offer.id))return buyChart(offer.id);
      return false;
    }
    case "sellCharts": return sellCharts();
    case "harvest": return harvest(...args);
    case "dismiss": return dismiss(...args);
    case "recruit": return recruit(...args);
    case "repair": return repair(...args);
    case "trade": return trade(...args);
    case "setRole": return setRole(...args);
    default:return false;
  }
}

function buyChart(id){let s=W.ship,i=island(id);if(!servicePort()||s.gold<18||!i||W.seen[id])return;s.gold-=18;W.seen[id]=true;W.cartography.purchased[id]=true;msg('Carte achetée : '+i.name+' (position connue, non explorée).');render()}
function sellCharts(){if(!servicePort())return;let ids=Object.keys(W.cartography.surveyed).filter(id=>!W.cartography.sold[id]&&!island(id)?.port&&island(id));if(!ids.length)return;for(let id of ids)W.cartography.sold[id]=true;W.ship.gold+=ids.length*12;msg(ids.length+' relevé(s) vendu(s) : '+ids.length*12+' PO.');render()}

function upgrade(k){if(!canUpgrade(k))return;let s=W.ship,u=UPGRADES[k],mult=level(k)+1;s.gold-=u.cost*mult;s.inv.wood-=u.wood*mult;s.inv.iron-=u.iron*mult;s.upgrades[k]=mult;reveal();msg(u.label+' amélioré (niveau '+mult+').');render()}

function report(){if(W.quest!==1||!servicePort())return;W.quest=2;W.ship.gold+=65;msg('Témoignage remis au port. Récompense : 65 PO. La chronique est complétée.');render()}

function atCraftWorkshop(){
  const p=W.ship.deckPosition;
  return !scene && W.playerDeck && p?.x===7 && p?.y===2;
}
function saveConstructionAction(message){msg(message);return true;}
function craftPart(id) {
  if (!craftDecision(id).allowed) return false;
  const {label, good, quantity} = CRAFT_RECIPES[id];
  W.ship.inv[good] -= quantity;
  W.ship.inv[id]++;
  return saveConstructionAction(label + ' · 1 pièce fabriquée.');
}
function recyclePart(id) {
  if (!recyclePartDecision(id).allowed) return false;
  const {good} = CRAFT_RECIPES[id];
  W.ship.inv[id]--;
  W.ship.inv[good]++;
  return saveConstructionAction('Pièce recyclée · 1 unité de ' + NAMES[good].toLowerCase() + ' récupérée.');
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

function finishCombatAction(action, stage, message) {
  const combat = W.combat;
  combat.stage = stage;
  combat.history.push({action, stage, time: W.time, round: combat.round, message});
  msg(message);
  save(false);
  render();
  return true;
}

function takeCombatAction(action) {
  if (!combatDecision(action).allowed) return false;
  const combat = W.combat;

  if (action === 'accept') {
    combat.target = selectCombatTarget();
    return finishCombatAction(action, 'tracking', 'La capitainerie signale la Patrouille des Brisants en mer.');
  }
  if (action === 'engage') {
    return finishCombatAction(action, 'engaged', 'Vous engagez ' + combat.target.name + '.');
  }
  if (action === 'retreat') {
    return finishCombatAction(action, 'retreated', 'Vous rompez l’affrontement et reprenez le contrôle du navire.');
  }

  const {enemyDamage, counterDamage} = COMBAT_RULES[action];
  combat.round++;
  combat.enemyHull = Math.max(0, combat.enemyHull - enemyDamage);
  if (combat.enemyHull === 0) {
    W.ship.gold += combat.reward;
    return finishCombatAction(action, 'victory', 'Victoire contre la Patrouille des Brisants. Vous recevez ' + combat.reward + ' PO.');
  }

  const previousHull = W.ship.hp;
  W.ship.hp = Math.max(COMBAT_RULES.minHull, previousHull - counterDamage);
  if (W.ship.hp === COMBAT_RULES.minHull) {
    const lost = Math.min(COMBAT_RULES.defeatGold, W.ship.gold);
    W.ship.gold -= lost;
    return finishCombatAction(action, 'defeat', 'Votre coque atteint ' + COMBAT_RULES.minHull + ' %. Vous perdez ' + lost + ' PO et le combat prend fin.');
  }

  const message = 'Tour ' + combat.round + ' · Coque adverse −' + enemyDamage + '\u00a0pts · Votre coque −' + (previousHull - W.ship.hp) + '\u00a0%.';
  return finishCombatAction(action, 'engaged', message);
}
