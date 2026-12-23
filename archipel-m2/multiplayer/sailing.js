const CONFIG={projectName:'Archipel',version:'0.13.2',tickMs:4000,walkMs:180,shipSpeed:24,npcSpeed:1.25,foodPersonHours:24,wagePerDay:3,hireCost:30,repairThreshold:90,repairWood:2};

const GOODS=['wood','food','iron'], NAMES={wood:'Bois',food:'Vivres',iron:'Fer'}, BASE={wood:8,food:5,iron:13}, SIZE=240, VISION=65;

const hash=s=>{let h=2166136261;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}return h>>>0};

function rng(s){let a=hash(s);return()=>{a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t^=t+Math.imul(t^(t>>>7),61|t);return((t^(t>>>14))>>>0)/4294967296}}

const dist=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y), clamp=(v,a,b)=>Math.max(a,Math.min(b,v));

function all(){return Object.values(W.chunks).flat()}

function island(id){return all().find(i=>i.id===id)}

function ports(){return all().filter(i=>i.port)}

function pactPorts(){return ['p0','p1','p2'].map(island).filter(Boolean)}

function manualCourseRange(){return W.geography===3?1440:240}

function msg(t){W.log.unshift({t:W.time,msg:t});W.log=W.log.slice(0,50)}

const SKILLS={navigation:'Navigation',fishing:'Pêche',lookout:'Observation',repair:'Charpenterie',harvest:'Récolte'};

const FIRST=['Mira','Thomas','Rose','Jack','Éloi','Nora','Morgan','Lina','Oscar','Ada','Marin','Nils','Alma','Robin','Sam','Iris'];

const LAST=['Reed','Sullivan','Morgan','Vent-Debout','Roche','Dunes','Marée','Boisclair','Sorel','Grève','Rive','Flint'];

const SPECIALTIES=Object.keys(SKILLS);

function makeSailor(id,key){let r=rng(W.seed+'|sailor|'+key),spec=SPECIALTIES[Math.floor(r()*SPECIALTIES.length)],skills=Object.fromEntries(SPECIALTIES.map(k=>[k,20+Math.floor(r()*31)+(k===spec?30:0)]));return{id,name:FIRST[Math.floor(r()*FIRST.length)]+' '+LAST[Math.floor(r()*LAST.length)],skills,portrait:Math.floor(r()*4),role:'rest',work:0,wageHours:0,debt:0,experience:{},specialty:spec,contribution:{food:0,wood:0,harvest:0,repair:0}}}

function lookoutBonus(){
  const captain=W.captain;
  const skill=captain.role==='lookout' && workDecision('lookout',captain,{aboard:!scene}).allowed?captain.skills.lookout:0;
  return Math.round(Math.max(skill,bestSkill('lookout'))*.2);
}

function fishHours(m){return 18-m.skills.fishing*.12}

function candidates(port) {
  W.hirePools??={};
  if(W.hirePools[port.id])return ensurePortLibreNavigator(W.hirePools[port.id],port);
  const pool={serial:3,people:[0,1,2].map(n=>makeSailor(port.id+'-'+n,port.id+'-'+n))};
  W.hirePools[port.id]=pool;
  return ensurePortLibreNavigator(pool,port,pool.people[0]);
}

function level(k,ship=W.ship){return ship.upgrades?.[k]||0}

function vision(){return VISION+15*level('lookout')+lookoutBonus()}

function updatePortStocks(port) {
  if(port.outpost) {
    updateOutpostStocks(port);
    return;
  }
  for(const good of GOODS)port.stock[good]=Math.max(0,port.stock[good]-(good===port.prod?0:3));
  port.stock[port.prod]=Math.min(180,port.stock[port.prod]+12);
}

function price(p,g,side){let v=BASE[g]*Math.sqrt(40/Math.max(1,p.stock[g]));return Math.max(1,side==='buy'?Math.ceil(clamp(v,BASE[g]*.45,BASE[g]*3)*1.12):Math.floor(clamp(v,BASE[g]*.45,BASE[g]*3)*.88))}

function near(){return all().find(i=>W.seen[i.id]&&dist(i,W.ship)<5)}

function docked(){return !W.ship.target?near():null}

function servicePort(){let p=docked();return p?.port&&(!scene||scene===p.id)?p:null}

function capacity(ship=W.ship,hull=ship.construction?.hull){return 65+20*level('cargo',ship)+hullModel(ship,hull).cargo}

function move(o,t,speed){let d=dist(o,t);if(d<=speed){o.x=t.x;o.y=t.y;return true}o.x+=(t.x-o.x)*speed/d;o.y+=(t.y-o.y)*speed/d;return false}

function advanceNavigation(dt) {
  const ship=W.ship, target=ship.target;
  let arrived=false;
  let encounterChanged=false;
  if(target&&!scene&&dt>0&&W.combat.stage!=='engaged') {
    const passage=advancePassage(ship,W.captain,dist(ship,target),dt);
    arrived=move(ship,target,passage.distance);
    if(arrived) {
      ship.target=null;
      reveal();
      const port=near();
      if(port)msg('Arrivée : '+port.name);
      voyageCourseArrived(target);
      refreshMissionStates();
    }
    encounterChanged=recordAdventurePassage(passage.distance);
  }

  const regionalArrival=advanceRegionalTraffic(dt);
  return arrived||regionalArrival||encounterChanged;
}

function portShoreLeave() {
  return !!servicePort();
}

function tick() {
  W.time++;
  const inPort=portShoreLeave();
  if(!inPort)consumeShipProvisions();
  if(W.time%ECONOMY.interval===0)for(const p of ports())if(p.outpost)updatePortStocks(p);
  if(!inPort)crewTick(W.ship,{repairs:W.combat.stage!=='engaged'});
  trainingTick();
  constructionTick();

  regionalEconomyTick();
  reveal();
  if(W.time%10===0)save(false);
  render();
}

const fittings = {
  reserve:{label:'Réserve de vivres', gold:35, wood:2, effect:'+12 places réservées aux vivres'},
  bench:{label:'Établi', gold:45, wood:3, effect:'Réparations à bord : 1 bois par intervention'},
  bunks:{label:'Couchettes', gold:50, wood:4, effect:'+1 place dans l’équipage'}
};

const fittingSlots = {
  aft:{label:'Arrière', x:1, y:3, access:{x:1,y:2}, crew:[[0,3],[1,4],[2,4],[1,2],[0,2],[2,2],[3,4]]},
  fore:{label:'Avant', x:7, y:4, access:{x:6,y:4}, crew:[[6,4],[8,4],[8,3],[6,3],[7,2],[8,2],[9,3]]}
};

function fittingLocation(key, slots=W.ship.fittings.slots) {
  return Object.keys(fittingSlots).find(slot=>slots[slot]===key);
}

function reserveUsed(inventory=W.ship.inv, slots=W.ship.fittings.slots) {
  return fittingLocation('reserve',slots)?Math.min(12,inventory.food):0;
}

// Ephemeral. Restored from the outstanding lot, never from a browser save.
let quayCargo=null;
function holdUsed(inventory, slots) {
  if(quayCargo){
    const {good,qty}=quayCargo;
    inventory={...inventory,[good]:inventory[good]+qty};
  }
  const parts=Object.keys(SHIP_PARTS).reduce((total,part)=>total+(inventory[part]??0),0);
  return GOODS.reduce((total,g)=>total+inventory[g],parts)-reserveUsed(inventory,slots);
}

function canStow(good, amount=1, ship=W.ship) {
  const inventory={...ship.inv,[good]:ship.inv[good]+amount};
  return holdUsed(inventory,ship.fittings.slots)<=capacity(ship);
}

function repairCost(ship=W.ship) {
  return fittingLocation('bench',ship.fittings.slots)?1:CONFIG.repairWood;
}

const NAV_CAPS = {
  chart: 'navigation.chart',
  manual: 'navigation.manual',
  home: 'navigation.home',
  autoCourse: 'navigation.autoCourse',
  plan: 'navigation.plan',
  forecast: 'navigation.forecast'
};

const WORK_CAPS = {
  ...Object.fromEntries(Object.keys(SKILLS).map(skill => [skill, 'work.' + skill])),
  harvestBonus: 'work.harvest.bonus'
};

const NAVIGATOR_REQUIREMENT = {skill: 'navigation', skillLabel: 'Navigation', assignment: 'navigation'};

const CHART_TABLE_REQUIREMENT = {
  station: 'chart', stationLabel: 'Table des cartes', equipment: 'chartTable', equipmentLabel: 'table des cartes'
};

const CAPABILITY_RULES = {
  ...Object.fromEntries(Object.keys(SKILLS).map(skill => [WORK_CAPS[skill], {
    mode: skill === 'harvest' ? 'instant' : 'continuous', task: skill, skill,
    skillLabel: SKILLS[skill], minimum: 0, assignment: skill, shore: skill === 'harvest'
  }])),
  [WORK_CAPS.harvestBonus]: {
    mode: 'instant', task: 'harvest', skill: 'harvest', skillLabel: SKILLS.harvest,
    minimum: 60, assignment: 'harvest', shore: true
  },
  [NAV_CAPS.chart]: {mode: 'instant', task: 'navigation', ...CHART_TABLE_REQUIREMENT},
  [NAV_CAPS.manual]: {mode: 'continuous', task: 'navigation'},
  [NAV_CAPS.home]: {mode: 'continuous', task: 'navigation', safety: true},
  [NAV_CAPS.autoCourse]: {
    mode: 'continuous', task: 'navigation', ...NAVIGATOR_REQUIREMENT, minimum: 20
  },
  [NAV_CAPS.plan]: {
    mode: 'instant', task: 'navigation', ...NAVIGATOR_REQUIREMENT, ...CHART_TABLE_REQUIREMENT, minimum: 40
  },
  [NAV_CAPS.forecast]: {
    mode: 'instant', task: 'navigation', ...NAVIGATOR_REQUIREMENT, ...CHART_TABLE_REQUIREMENT, minimum: 60
  }
};

function capabilityTaskCompatible(actor, rule) {
  const active = actor.currentTask ?? (actor.kind === 'sailor' && actor.role !== 'rest' ? actor.role : null);
  if (!active) return true;
  const id = typeof active === 'string' ? active : active.id ?? active.capability;
  const activeRule = Object.hasOwn(CAPABILITY_RULES, id) ? CAPABILITY_RULES[id] : null;
  const mode = active.mode ?? activeRule?.mode ?? 'continuous';
  const task = active.task ?? active.assignment ?? activeRule?.task ?? id;
  return mode !== 'continuous' || task === rule.task;
}

function evaluateCapability(id, {actors = [], station = null, equipment = [], aboard = true} = {}) {
  const rule = Object.hasOwn(CAPABILITY_RULES, id) ? CAPABILITY_RULES[id] : null;
  const denied = (reason, message, candidate = null) => ({allowed: false, actor: null, reason, message, rule, candidate});

  if (!rule) return denied('unknown', 'Cette capacité est inconnue.');
  if (rule.shore ? aboard : !aboard) {
    return denied('unavailable', rule.shore ? 'Débarquez pour utiliser cette capacité.' : 'Remontez à bord pour utiliser cette capacité.');
  }
  if (rule.station && station !== rule.station) {
    return denied('station', 'Rejoignez le poste « ' + (rule.stationLabel || rule.station) + ' ».');
  }
  if (rule.equipment && !equipment.includes(rule.equipment)) {
    return denied('equipment', 'Équipement requis · ' + (rule.equipmentLabel || rule.equipment) + '.');
  }

  const skillName = rule.skillLabel || rule.skill;
  const level = actor => Number.isFinite(actor.skills?.[rule.skill]) ? actor.skills[rule.skill] : 0;
  const roster = actors.filter(actor => actor?.kind === 'captain' || actor?.kind === 'sailor');
  if (!roster.length) return denied('unavailable', 'Aucun personnage ne peut prendre ce poste.');
  roster.sort((a, b) => Number(b.kind === 'captain') - Number(a.kind === 'captain') ||
    level(b) - level(a) || String(a.id).localeCompare(String(b.id), 'fr'));
  if (rule.safety) return {allowed: true, actor: roster[0], reason: null, message: '', rule};

  const skilled = rule.skill ? roster.filter(actor => level(actor) >= rule.minimum) : roster;
  if (!skilled.length) return denied('skill', skillName + ' · Niveau ' + rule.minimum + ' requis.', roster[0]);

  const assigned = skilled.filter(actor => actor.kind === 'captain' || !rule.assignment || actor.role === rule.assignment);
  if (!assigned.length) {
    return denied('assignment', 'Affectez un marin qualifié au poste « ' + (skillName || rule.assignment) + ' ».', skilled[0]);
  }

  const paid = assigned.filter(actor => actor.kind === 'captain' || !(actor.debt > 0));
  if (!paid.length) return denied('unpaid', 'Réglez la solde du marin avant de lui déléguer cette action.', assigned[0]);

  const actor = paid.find(member => member.available !== false && capabilityTaskCompatible(member, rule));
  if (!actor) return denied('unavailable', 'Les personnages qualifiés sont occupés ou indisponibles.', paid[0]);
  return {allowed: true, actor, reason: null, message: '', rule};
}

function workDecision(skill, actor, {aboard = true, immediate = false} = {}) {
  const kind = actor.kind === 'captain' ? 'captain' : 'sailor';
  const id = WORK_CAPS[skill];
  const currentTask = immediate && kind === 'captain' ? {mode: 'instant', task: CAPABILITY_RULES[id]?.task} : actor.currentTask;
  return evaluateCapability(id, {actors: [{...actor, kind, currentTask}], aboard});
}

function merchantPilot(ship) {
  if (Number.isFinite(ship.pilot?.skills?.navigation)) return ship.pilot;
  const roll = rng(W.seed + '|merchant-pilot|' + ship.id);
  const skills = Object.fromEntries(Object.keys(SKILLS).map(skill => [skill, 0]));
  skills.navigation = 40 + Math.floor(roll() * 31);
  ship.pilot = {
    id: 'pilot:' + ship.id, name: 'Capitaine · ' + ship.name, kind: 'captain',
    skills, role: 'navigation', debt: 0, available: true
  };
  return ship.pilot;
}

function ensurePortLibreNavigator(pool, port, newCandidate = null) {
  if (port.id !== 'p0') return pool;
  const minimum = Math.max(60, CAPABILITY_RULES[NAV_CAPS.autoCourse].minimum,
    CAPABILITY_RULES[NAV_CAPS.plan].minimum, CAPABILITY_RULES[NAV_CAPS.forecast].minimum);
  if (pool.people.some(sailor => sailor.skills?.navigation >= minimum)) return pool;

  // Only a new candidate may be promoted; existing games keep their saved roster intact.
  let candidate = newCandidate;
  if (!candidate || !pool.people.includes(candidate)) {
    const serial = Number.isInteger(pool.serial) ? pool.serial : pool.people.length;
    const id = port.id + '-navigator-' + serial;
    pool.serial = serial + 1;
    candidate = makeSailor(id, id);
    pool.people.push(candidate);
  }
  candidate.specialty = 'navigation';
  candidate.skills.navigation = minimum;
  return pool;
}

const SEA_WEATHER_HOURS = 12;

const SEA_WEATHER = {
  fair: {id:'fair', label:'Mer maniable', speedFactor:1},
  following: {id:'following', label:'Vent portant', speedFactor:1.12},
  calm: {id:'calm', label:'Calme plat', speedFactor:0.87},
  squall: {id:'squall', label:'Grains', speedFactor:0.72}
};

function seaWeather(seed=W.seed, hour=W.time) {
  const period = Math.floor(Math.max(0, hour) / SEA_WEATHER_HOURS);
  if(!seed && W.forecast && period>=2) {
    const index=W.forecast.codes[period-W.forecast.start];
    if(index!==undefined)return {...Object.values(SEA_WEATHER)[index],nextChange:(period+1)*SEA_WEATHER_HOURS};
  }
  if (period < 2) return {...SEA_WEATHER.fair, nextChange:2*SEA_WEATHER_HOURS};

  const roll = rng(seed + '|sea-weather|' + period)();
  const conditions = roll < .33 ? SEA_WEATHER.fair : roll < .59 ? SEA_WEATHER.following
    : roll < .82 ? SEA_WEATHER.calm : SEA_WEATHER.squall;
  return {...conditions, nextChange:(period+1)*SEA_WEATHER_HOURS};
}

const PRACTICE_XP = {captainPassage: 0.8, sailorPassage: 0.2, fishing: 1, repair: 1, harvest: 1};

function practiceThreshold(level) {
  return 10 + 2 * Math.floor(level / 20);
}

function gain(actor, skill, amount = 1, {limit = 100} = {}) {
  if (!Object.hasOwn(SKILLS, skill) || !Number.isFinite(amount) || amount <= 0) return 0;
  const ceiling = Math.min(100, Math.floor(limit));
  const initial = actor.skills[skill];
  if (!Number.isFinite(initial) || initial >= ceiling) return 0;
  actor.experience ??= {};
  let experience = (actor.experience[skill] || 0) + amount;
  while (actor.skills[skill] < ceiling && experience + 1e-8 >= practiceThreshold(actor.skills[skill])) {
    experience -= practiceThreshold(actor.skills[skill]);
    actor.skills[skill] = Math.min(ceiling, actor.skills[skill] + 1);
  }
  actor.experience[skill] = actor.skills[skill] >= ceiling ? 0 : Math.max(0, experience);
  return actor.skills[skill] - initial;
}

function advancePassage(ship, captain, remaining, timeLimit, weather=seaWeather()) {
  const epsilon = 1e-8;
  const hourDistance = CONFIG.shipSpeed * CONFIG.tickMs / 1000;
  const watch = [captain, ...members(ship)].filter(actor =>
    (actor?.role === 'navigation' || actor?.role === 'lookout') && workDecision(actor.role, actor).allowed);
  const navigators = watch.filter(actor => actor !== captain && actor.role === 'navigation');
  let distance = 0;
  let seconds = 0;
  while (remaining - distance > epsilon && timeLimit - seconds > epsilon) {
    const speed = navigationSpeed(ship,weather);
    const limit = Math.min(remaining - distance, speed * (timeLimit - seconds));
    let step = limit;
    // A navigator who levels up can change the speed before the next game hour.
    for (const actor of navigators) {
      const level = actor.skills.navigation;
      if (level >= 100) continue;
      const needed = practiceThreshold(level) - (actor.experience.navigation || 0);
      step = Math.min(step, Math.max(epsilon, needed * hourDistance / PRACTICE_XP.sailorPassage));
    }
    for (const actor of watch) {
      const rate = actor === captain ? PRACTICE_XP.captainPassage : PRACTICE_XP.sailorPassage;
      gain(actor, actor.role, step * rate / hourDistance);
    }
    distance += step;
    seconds += step / speed;
    if (step === limit) break;
  }
  return {distance: remaining - distance <= epsilon ? remaining : distance, seconds};
}

const TRAINING_RULES = {minMentorSkill: 35, skillGap: 10, hours: 4, maxExperience: 20};

function trainingCharacters() {
  return [W.captain, ...members()];
}

function trainingDecision(mentorId, apprenticeId, skill) {
  const characters = trainingCharacters();
  const mentor = characters.find(character => character?.id === mentorId);
  const apprentice = characters.find(character => character?.id === apprenticeId);
  const denied = message => ({allowed: false, message, mentor, apprentice});

  if (!mentor || !apprentice || mentorId === apprenticeId) {
    return denied('Choisissez deux membres différents pour la formation.');
  }
  if (!Object.hasOwn(SKILLS, skill)) return denied('Choisissez une compétence à transmettre.');

  const current = W.training;
  if (current && (current.mentorId !== mentorId || current.apprenticeId !== apprenticeId || current.skill !== skill)) {
    return denied('Une autre formation est déjà en cours.');
  }

  if (scene || W.ship.target || !servicePort()?.port) {
    return denied('La formation se déroule à bord, à quai dans un port.');
  }
  if (mentor.role !== 'rest' || apprentice.role !== 'rest') {
    return denied('Le formateur et l’apprenant doivent être affectés au repos.');
  }
  if (mentor.debt > 0 || apprentice.debt > 0) {
    return denied('Réglez la solde des deux participants avant la formation.');
  }
  if (mentor.available === false || apprentice.available === false) {
    return denied('Les deux participants doivent être disponibles.');
  }

  const mentorLevel = mentor.skills?.[skill];
  const apprenticeLevel = apprentice.skills?.[skill];
  if (!Number.isFinite(mentorLevel) || mentorLevel < TRAINING_RULES.minMentorSkill) {
    return denied('Le formateur doit atteindre ' + TRAINING_RULES.minMentorSkill + ' en ' + SKILLS[skill] + '.');
  }
  if (!Number.isFinite(apprenticeLevel) || apprenticeLevel >= mentorLevel - TRAINING_RULES.skillGap) {
    return denied('L’apprenant doit avoir plus de ' + TRAINING_RULES.skillGap + ' points de moins que le formateur.');
  }
  return {allowed: true, message: '', mentor, apprentice};
}

function trainingTick() {
  const training = W.training;
  if (!training || training.lastWorkedAt >= W.time) return false;
  const {skill, mentorId, apprenticeId} = training;
  const {allowed, mentor, apprentice} = trainingDecision(mentorId, apprenticeId, skill);
  if (!allowed) return false;

  training.hours++;
  training.lastWorkedAt = W.time;
  if (training.hours >= TRAINING_RULES.hours) {
    const limit = mentor.skills[skill] - TRAINING_RULES.skillGap;
    gain(apprentice, skill, TRAINING_RULES.maxExperience, {limit});
    W.training = null;
    msg(apprentice.name + ' a terminé sa formation en ' + SKILLS[skill] + '.');
  }
  save(false);
  return true;
}

function merchantCanNavigate(ship) {
  return evaluateCapability(NAV_CAPS.autoCourse,{actors:[merchantPilot(ship)]}).allowed;
}

const DAY_HOURS=24;

function members(ship=W.ship) {
  return ship.sailors || [];
}

function active(role,ship=W.ship) {
  return members(ship).filter(m=>m.role===role && !m.debt && m.available!==false);
}

function bestSkill(role,ship=W.ship) {
  return Math.max(0,...active(role,ship).map(m=>m.skills[role]));
}

function navBonus(ship=W.ship) {
  return bestSkill('navigation',ship)*.0025;
}

function navigationSpeed(ship=W.ship,weather=seaWeather()) {
  return CONFIG.shipSpeed*(1+.2*level('sails',ship))*(1+navBonus(ship))*
    (ship.inv.food>0?1:.5)*(.55+.45*ship.hp/100)*weather.speedFactor*hullModel(ship).speedFactor;
}

function consumeShipProvisions(ship=W.ship,report=msg) {
  ship.foodHours=(ship.foodHours||0)+1+ship.crew;
  const consumed=Math.floor(ship.foodHours/CONFIG.foodPersonHours);
  ship.foodHours%=CONFIG.foodPersonHours;
  const before=ship.inv.food;
  ship.inv.food=Math.max(0,before-consumed);
  if(before>0&&ship.inv.food===0)report('Les vivres sont épuisés : navigation ralentie.');
  return before-ship.inv.food;
}

function crewTick(ship=W.ship,{
  captain=ship===W.ship?W.captain:null, atSea=!docked()&&!scene, traveling=!!ship.target&&!scene,
  aboard=!scene, repairs=true, report=msg
}={}) {
  const events={wagesPaid:0,wagesDue:0,fishCaught:0,woodUsed:0,repairAmount:0};
  const woodCost=repairCost(ship);
  const workers=captain?[...members(ship),captain]:members(ship);
  for(const worker of workers) {
    if(worker!==captain) {
      worker.wageHours++;
      if(worker.wageHours>=DAY_HOURS) {
        worker.wageHours-=DAY_HOURS;
        worker.debt+=CONFIG.wagePerDay;
        events.wagesDue+=CONFIG.wagePerDay;
      }
      if(worker.debt && ship.gold>=worker.debt) {
        ship.gold-=worker.debt;
        events.wagesPaid+=worker.debt;
        worker.debt=0;
      }
      if(worker.debt && worker.wageHours===0)report(worker.name+' suspend son travail : solde impayée.');
    }
    if(!workDecision(worker.role,worker,{aboard}).allowed)continue;

    if(worker.role==='fishing' && atSea && canStow('food',1,ship)) {
      worker.work++;
      const hours=fishHours(worker);
      if(worker.work>=hours) {
        worker.work-=hours;
        ship.inv.food++;
        if(worker.contribution)worker.contribution.food++;
        events.fishCaught++;
        gain(worker,'fishing',PRACTICE_XP.fishing);
        if(ship.inv.food===1)report(worker.name+' a pêché de quoi ravitailler le navire.');
      }
    }
    if(worker.role==='repair' && repairs) {
      if(ship.hp<=CONFIG.repairThreshold && ship.inv.wood>=woodCost) {
        worker.work++;
        if(worker.work>=4) {
          worker.work=0;
          const amount=Math.min(100-ship.hp,10+Math.floor(worker.skills.repair/10));
          ship.inv.wood-=woodCost;
          ship.hp+=amount;
          if(worker.contribution)worker.contribution.repair+=amount;
          events.woodUsed+=woodCost;
          events.repairAmount+=amount;
          gain(worker,'repair',PRACTICE_XP.repair);
          report(worker.name+' répare la coque : +'+amount+' %, '+woodCost+' bois.');
        }
      }
      if(ship.hp>CONFIG.repairThreshold || ship.inv.wood<woodCost)worker.work=0;
    }
    if(worker.role==='navigation' && traveling && worker.contribution) {
      worker.contribution.navigationHours=(worker.contribution.navigationHours||0)+1;
    }
  }
  return events;
}

const ACTIVE_MARITIME_STATUSES = new Set(['accepted', 'in_progress', 'objectives_complete']);

function maritimeMissions() {
  return W.missions;
}

function activeMaritimeMissions() {
  return maritimeMissions().filter(mission => ACTIVE_MARITIME_STATUSES.has(mission.status));
}

function missionDestination(mission) {
  return mission?.destination ?? null;
}

function adventureMapMarkers() {
  const adventure = W.adventure;
  if (adventure.stage === 'wreck' && adventure.wreck) return [{...adventure.wreck, adventure: 'wreck'}];
  if (adventure.stage === 'treasure' && adventure.treasure) {
    const place = island(adventure.treasure.id);
    if (place && !place.port) return [{...place, adventure: 'treasure'}];
  }
  return [];
}

function adventurePlace(id) {
  return adventureMapMarkers().find(place => place.id === id) || null;
}

function missionMapDestinations() {
  const destinations = new Map();
  for (const mission of activeMaritimeMissions()) {
    const destination = missionDestination(mission);
    if (destination) destinations.set(destination.id, destination);
  }
  return [...destinations.values()];
}

function transitionMaritimeMission(mission, status) {
  if (mission.status === status) return false;
  mission.status = status;
  mission.history.push({status, time:W.time});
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

const SHIP_PARTS = {planks: 'Planches', fasteners: 'Ferrures'};

const SHIP_HULLS = {
  standard: {label: 'Coque de L’Éclaireur', cargo: 0, speedFactor: 1},
  cargo: {label: 'Coque de transport', cargo: 15, speedFactor: .92, parts: {planks: 4, fasteners: 2}, gold: 45, hours: 8},
  cutter: {label: 'Coque fine', cargo: -5, speedFactor: 1.12, parts: {planks: 3, fasteners: 3}, gold: 65, hours: 12}
};

function hullModel(ship = W.ship, hullId = ship?.construction?.hull) {
  return Object.hasOwn(SHIP_HULLS, hullId) ? SHIP_HULLS[hullId] : SHIP_HULLS.standard;
}

function constructionTick() {
  const {construction} = W.ship;
  const order = construction.order;
  if (!order || order.lastWorkedAt >= W.time || servicePort()?.id !== order.portId) return false;

  order.hours++;
  order.lastWorkedAt = W.time;
  const model = SHIP_HULLS[order.hullId];
  if (order.hours >= model.hours) {
    construction.owned.push(order.hullId);
    construction.order = null;
    msg(model.label + ' terminée et disponible pour installation au port.');
  }
  save(false);
  return true;
}

function voyagePortKnown(id) {
  return typeof id==='string' && island(id)?.port &&
    (id==='p0' || W.seen[id] || missionMapDestinations().some(port=>port.id===id));
}

function voyageInterrupt(reason = 'paused') {
  const voyage = W.voyage;
  if (voyage.status !== 'underway' && voyage.status !== 'at_stop') return false;
  if (W.ship.target?.route) W.ship.target = null;
  voyage.status = 'paused';
  voyage.interruptedBy = reason;
  return true;
}

function voyageCourseArrived(target) {
  const voyage = W.voyage;
  if (target?.route !== true || voyage.status !== 'underway' || target.portId !== voyage.stops[0]) {
    return false;
  }
  voyage.lastPortId = voyage.stops.shift();
  voyage.arrivals.push({portId:voyage.lastPortId,time:W.time});
  voyage.status = voyage.stops.length ? 'at_stop' : 'completed';
  return true;
}

function withdrawMissionCourse(id) {
  const voyage=W.voyage;
  if(!voyage||voyagePortKnown(id))return;
  if(W.ship.target?.portId===id) {
    if(W.ship.target.route)voyageInterrupt('destination_unavailable');
    W.ship.target=null;
  }
  voyage.stops=voyage.stops.filter(portId=>portId!==id);
  if(!voyage.stops.length && voyage.status!=='completed') {
    voyage.status=voyage.lastPortId?'completed':'draft';
    voyage.interruptedBy=null;
  }
}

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
  if(port.profile)return port.profile;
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

const SERVICES={
  market:{label:'Marché',dialog:'marketDialog',x:1,y:1,entry:{x:1,y:2}},
  tavern:{label:'Taverne',dialog:'recruitDialog',x:4,y:1,entry:{x:4,y:2}},
  yard:{label:'Chantier naval',dialog:'yardDialog',x:1,y:4,entry:{x:1,y:5}},
  cartographer:{label:'Cartographe',dialog:'chartDialog',x:4,y:4,entry:{x:4,y:5}}
};
const PORT_LAYOUT = 1;
function arrangePort(port, cells) {
  W.portLayouts ??= {};
  if (W.portLayouts[port.id] === PORT_LAYOUT) return;
  const tile = (x,y) => cells.find(c=>c.x===x && c.y===y);
  const formerTree = tile(1,4), formerRock = tile(5,4);
  if (!formerTree || !formerRock || cells.length!==49) throw new Error('Grille de port invalide');
  // Clear the original service cells before placing each building and its approach.
  for (const cell of cells) if (SERVICES[cell.kind]) cell.kind='street';
  if (formerTree.kind==='tree' && !formerTree.qty) formerTree.kind='street';
  if (formerRock.kind==='rock' && !formerRock.qty) formerRock.kind='street';
  Object.assign(tile(0,5),{kind:'tree',qty:0});
  Object.assign(tile(6,3),{kind:'rock',qty:0});
  for (const [kind, service] of Object.entries(SERVICES)) {
    Object.assign(tile(service.x,service.y),{kind,qty:0});
    Object.assign(tile(service.entry.x,service.entry.y),{kind:'street',qty:0});
  }
  W.portLayouts[port.id]=PORT_LAYOUT;
}

const motifs=[{name:'La tempête des Cendres',past:'Une tempête a détruit plusieurs pontons à Port-Libre.',cause:'Le bois de construction manque à Port-Libre.',good:'wood',port:'p0',clue:'Un journal de charpentier abandonné sur l’île des Brumes décrit la tempête et les réparations nécessaires.'},{name:'Le convoi disparu',past:'Un convoi de minerai n’est jamais arrivé à Boisvert.',cause:'Le fer se raréfie à Boisvert.',good:'iron',port:'p1',clue:'Un registre retrouvé sur l’île des Brumes révèle que le convoi a été détourné par une tempête.'},{name:'La mauvaise récolte',past:'Des pluies exceptionnelles ont détruit les récoltes de Rochefer.',cause:'Rochefer manque de vivres.',good:'food',port:'p2',clue:'Une lettre abandonnée sur l’île des Brumes confirme les pertes agricoles et appelle à l’aide.'}];

function normalizeMissions() {
  if (!Array.isArray(W.missions)) W.missions = [];
  const ids=new Set();
  for(const mission of W.missions) {
    if(!validMaritimeMission(mission)||ids.has(mission.id))throw Error('Mission de sauvegarde invalide');
    ids.add(mission.id);
  }

}

function validMaritimeMission(mission) {
  if(!mission || typeof mission.id!=='string' || typeof mission.title!=='string' ||
    typeof mission.type!=='string'||typeof mission.issuer!=='string'||typeof mission.originId!=='string')return false;
  const {destination,objectives,reward,status,history}=mission;
  return (status==='available' && !destination || !!destination && typeof destination.id==='string' && typeof destination.name==='string' &&
    Number.isFinite(destination.x) && Number.isFinite(destination.y)) &&
    Array.isArray(objectives) && objectives.length>0 && objectives.every(item=>
      GOODS.includes(item?.good)&&Number.isInteger(item.quantity)&&item.quantity>0) &&
    Number.isFinite(reward?.gold) && reward.gold>=0 &&
    (ACTIVE_MARITIME_STATUSES.has(status) || ['available','completed','abandoned','failed'].includes(status)) &&
    (history==null || Array.isArray(history)&&history.every(entry=>Number.isFinite(entry?.time)));
}

const ADVENTURE_RULES = {wreckMinDistance: 560, wreckMaxDistance: 760, wreckRange: 10, reward: 90};
const ADVENTURE_WRECK_ID = 'adventure:last-fanal:wreck';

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

function treasureTile() {
  const treasure = W.adventure.treasure;
  return treasure && scene === treasure.id ? {...treasure.tile} : null;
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

const COMBAT_RULES = {
  minDistance: 310,
  maxDistance: 410,
  engageRange: 12,
  minHull: 15,
  enemyHull: 84,
  reward: 85,
  defeatGold: 20,
  press: {enemyDamage: 28, counterDamage: 14},
  guard: {enemyDamage: 14, counterDamage: 5}
};

const COMBAT_TARGET_ID = 'combat:brisants';
const COMBAT_TARGET_NAME = 'Le Guetteur des Brisants';
const COMBAT_STAGES = ['available', 'tracking', 'engaged', 'victory', 'retreated', 'defeat'];

function makeCombatTarget({x, y}) {
  return {id: COMBAT_TARGET_ID, name: COMBAT_TARGET_NAME, x, y, combat: true, port: false};
}

function normalizeCombat() {
  const saved = W.combat;
  let stage = COMBAT_STAGES.includes(saved?.stage) ? saved.stage : 'available';
  let target = saved?.target?.id === COMBAT_TARGET_ID && [saved.target.x, saved.target.y].every(Number.isFinite)
    ? makeCombatTarget(saved.target) : null;
  const started = stage !== 'available' && stage !== 'tracking';
  const round = started && Number.isSafeInteger(saved?.round) && saved.round > 0 ? saved.round : 0;
  let enemyHull = started && Number.isFinite(saved?.enemyHull)
    ? clamp(saved.enemyHull, 0, COMBAT_RULES.enemyHull) : COMBAT_RULES.enemyHull;

  if (stage === 'tracking' && !target) stage = 'available';
  if (stage === 'engaged') {
    if (enemyHull === 0) stage = 'victory';
    else if (W.ship.hp <= COMBAT_RULES.minHull) stage = 'defeat';
    else if (!target || W.playerScene || W.ship.target || dist(W.ship, target) > COMBAT_RULES.engageRange) stage = 'retreated';
  }
  if (stage === 'available') target = null;
  if (stage === 'victory') enemyHull = 0;

  W.combat = {
    stage, target, enemyHull, round, reward: COMBAT_RULES.reward,
    history: Array.isArray(saved?.history) ? saved.history.filter(event =>
      COMBAT_STAGES.includes(event?.stage) && Number.isFinite(event.time) && typeof event.message === 'string') : []
  };
}

function combatDecision(action) {
  const {stage, target} = W.combat;
  const decision = (message = '') => ({allowed: !message, message});
  if (action === 'accept') {
    if (stage !== 'available') return decision('Le contrat de patrouille a déjà été pris.');
    return servicePort()?.id === 'p0' ? decision() : decision('Ce contrat se prend à Port-Libre.');
  }
  if (action === 'retreat') {
    return stage === 'engaged' ? decision() : decision('Aucun affrontement en cours.');
  }
  if (action !== 'engage' && action !== 'press' && action !== 'guard') {
    return decision('Cette action de patrouille est inconnue.');
  }
  const needed = action === 'engage' ? 'tracking' : 'engaged';
  if (stage !== needed || !target) return decision('Aucun adversaire disponible pour cette action.');
  if (scene || W.ship.target) return decision('Restez à bord et arrêtez le navire pour engager la patrouille.');
  if (dist(W.ship, target) > COMBAT_RULES.engageRange) {
    return decision('Approchez-vous à ' + COMBAT_RULES.engageRange + ' unités de la patrouille.');
  }
  if (W.ship.hp <= COMBAT_RULES.minHull) return decision('Votre coque doit dépasser ' + COMBAT_RULES.minHull + ' %.');
  return decision();
}

const UPGRADES={sails:{label:'Voiles',cost:65,wood:3,iron:0,desc:'Vitesse +20 % par niveau'},cargo:{label:'Cale',cost:45,wood:5,iron:0,desc:'Capacité +20 unités par niveau'},quarters:{label:'Quartiers d’équipage',cost:60,wood:4,iron:0,desc:'+2 places de marin par niveau'},lookout:{label:'Vigie',cost:40,wood:3,iron:0,desc:'Portée de découverte +15 unités par niveau'}};

function canUpgrade(k){let s=W.ship,u=UPGRADES[k],n=level(k);return !!servicePort()&&n<2&&s.gold>=u.cost*(n+1)&&s.inv.wood>=u.wood*(n+1)&&s.inv.iron>=u.iron*(n+1)}
const CRAFT_RECIPES = {
  planks: {label: SHIP_PARTS.planks, good: 'wood', quantity: 2},
  fasteners: {label: SHIP_PARTS.fasteners, good: 'iron', quantity: 2}
};
function constructionResult(message = '') {
  return {allowed: !message, message};
}
function workshopDecision(id) {
  if (!Object.hasOwn(CRAFT_RECIPES, id)) return constructionResult('Cette recette est inconnue.');
  if (W.combat?.stage === 'engaged') return constructionResult('L’atelier est suspendu pendant le combat.');
  if (!atCraftWorkshop()) return constructionResult('Rejoignez le poste de l’atelier à bord.');
  return constructionResult();
}
function craftDecision(id) {
  const access = workshopDecision(id);
  if (!access.allowed) return access;
  const {good, quantity} = CRAFT_RECIPES[id];
  if (W.ship.inv[good] < quantity) {
    return constructionResult('Il faut ' + quantity + ' unités de ' + NAMES[good].toLowerCase() + ' en cale.');
  }
  return constructionResult();
}
function recyclePartDecision(id) {
  const access = workshopDecision(id);
  if (!access.allowed) return access;
  if (W.ship.inv[id] < 1) return constructionResult('Aucune pièce à recycler.');
  return constructionResult();
}
