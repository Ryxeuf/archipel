const CONFIG={projectName:'Archipel',version:'0.13.2',tickMs:4000,walkMs:180,shipSpeed:24,npcSpeed:1.25,foodPersonHours:24,wagePerDay:3,hireCost:30,repairThreshold:90,repairWood:2};

const GOODS=['wood','food','iron'], NAMES={wood:'Bois',food:'Vivres',iron:'Fer'}, BASE={wood:8,food:5,iron:13}, SIZE=240, VISION=65;

const hash=s=>{let h=2166136261;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}return h>>>0};

function rng(s){let a=hash(s);return()=>{a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t^=t+Math.imul(t^(t>>>7),61|t);return((t^(t>>>14))>>>0)/4294967296}}

const dist=(a,b)=>Math.hypot(a.x-b.x,a.y-b.y), clamp=(v,a,b)=>Math.max(a,Math.min(b,v));

const starters=[{id:'p0',name:'Port-Libre',x:52,y:85,port:true,prod:'food'},{id:'p1',name:'Boisvert',x:153,y:49,port:true,prod:'wood'},{id:'p2',name:'Rochefer',x:180,y:170,port:true,prod:'iron'},{id:'i0',name:'Île des Brumes',x:110,y:126},{id:'i1',name:'Récif des Lanternes',x:58,y:187},{id:'i2',name:'Anse du Silence',x:209,y:90}];

function all(){return Object.values(W.chunks).flat()}

function island(id){return all().find(i=>i.id===id)}

function ports(){return all().filter(i=>i.port)}

function pactPorts(){return W.chunks['0,0'].filter(i=>i.port)}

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

function updatePortStocks(port) {
  if(port.outpost) {
    updateOutpostStocks(port);
    return;
  }
  for(const good of GOODS)port.stock[good]=Math.max(0,port.stock[good]-(good===port.prod?0:3));
  port.stock[port.prod]=Math.min(180,port.stock[port.prod]+12);
}

function generate(cx,cy){let key=cx+','+cy;if(W.chunks[key])return;
  if ((cx || cy) && !coastalBlock(cx, cy)) { W.chunks[key]=[]; return; }
  const r=rng(W.seed+'|chunk|'+key);let a=[];if(cx===0&&cy===0){a=starters.map(p=>({...p,shape:r(),stock:p.port?Object.fromEntries(GOODS.map(g=>[g,g===p.prod?95:30])):null}));}else{const count=1+Math.floor(r()*3);for(let n=0;n<count;n++){let id=`${key}:${n}`;a.push({id,name:['Anse','Îlot','Île','Récif'][Math.floor(r()*4)]+' '+['du Vent','des Goélands','de Corail','des Sables','du Levant','des Roches'][Math.floor(r()*6)]+' '+Math.abs(hash(id)%997),x:cx*SIZE+35+(n%2)*100+r()*45,y:cy*SIZE+35+Math.floor(n/2)*100+r()*55,shape:r(),port:false,stock:null})}}appendOutpost(cx,cy,a);W.chunks[key]=a}

function reveal(){let p=W.ship,cx=Math.floor(p.x/SIZE),cy=Math.floor(p.y/SIZE);for(let x=cx-1;x<=cx+1;x++)for(let y=cy-1;y<=cy+1;y++){let nearX=clamp(p.x,x*SIZE,(x+1)*SIZE),nearY=clamp(p.y,y*SIZE,(y+1)*SIZE);if(Math.hypot(p.x-nearX,p.y-nearY)<=vision()+20)generate(x,y)}for(let i of all())if(dist(i,p)<=vision()&&!W.cartography.surveyed[i.id]){W.seen[i.id]=true;W.cartography.surveyed[i.id]=true;W.stats.discoveries++;msg('Découverte : '+i.name);if(i.outpost)activateRegionalTrade(i)}for(let x=Math.floor((p.x-vision())/10);x<=Math.floor((p.x+vision())/10);x++)for(let y=Math.floor((p.y-vision())/10);y<=Math.floor((p.y+vision())/10);y++)if(!W.cells[x+','+y]&&dist(p,{x:x*10+5,y:y*10+5})<=vision()){W.cells[x+','+y]=1;indexChartCell(x,y)}}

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

function holdUsed(inventory, slots) {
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

const SERVICES={
  market:{label:'Marché',dialog:'marketDialog',x:1,y:1,entry:{x:1,y:2}},
  tavern:{label:'Taverne',dialog:'recruitDialog',x:4,y:1,entry:{x:4,y:2}},
  yard:{label:'Chantier naval',dialog:'yardDialog',x:1,y:4,entry:{x:1,y:5}},
  cartographer:{label:'Cartographe',dialog:'chartDialog',x:4,y:4,entry:{x:4,y:5}}
};
const PORT_LAYOUT = 1;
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
function chartOffer(){let p=servicePort();if(!p)return null;let unknown=all().filter(i=>!i.port&&!W.seen[i.id]).sort((a,b)=>dist(p,a)-dist(p,b)||a.id.localeCompare(b.id));if(!unknown.length){generate(1,0);unknown=all().filter(i=>!i.port&&!W.seen[i.id]).sort((a,b)=>dist(p,a)-dist(p,b))}return unknown[0]||null}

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
