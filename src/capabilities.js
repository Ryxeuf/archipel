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

function shipCapability(id) {
  const aboard = !scene;
  const station = stations.chart;
  const position = W.ship.deckPosition;
  const atDeckTable = deckChartVisible() || (id === NAV_CAPS.chart && deckVisible());
  const atChart = aboard && atDeckTable && position && station?.access && sameDeckTile(position, station.access);
  const sailors = (W.ship.sailors || []).map(sailor => ({...sailor, kind: 'sailor'}));
  const captain = W.captain;
  const freeControl = id === NAV_CAPS.chart || id === NAV_CAPS.manual || id === NAV_CAPS.home;
  const currentTask = captain.role === 'rest' || freeControl ? null : captain.role;
  return evaluateCapability(id, {
    actors: [{...captain, currentTask}, ...sailors],
    station: atChart ? 'chart' : null,
    equipment: aboard && station ? ['chartTable'] : [],
    aboard
  });
}

function workDecision(skill, actor, {aboard = true, immediate = false} = {}) {
  const kind = actor.kind === 'captain' ? 'captain' : 'sailor';
  const id = WORK_CAPS[skill];
  const currentTask = immediate && kind === 'captain' ? {mode: 'instant', task: CAPABILITY_RULES[id]?.task} : actor.currentTask;
  return evaluateCapability(id, {actors: [{...actor, kind, currentTask}], aboard});
}

function normalizeCaptain({legacy = false} = {}) {
  const saved = W.captain;
  const skills = {};
  for (const skill of Object.keys(SKILLS)) {
    const value = saved?.skills?.[skill];
    const initial = skill === 'navigation' ? (legacy ? 60 : 15) : 0;
    skills[skill] = Number.isFinite(value) ? Math.min(100, Math.max(0, value)) : initial;
  }
  W.captain = {
    ...saved, id: saved?.id || 'captain', name: saved?.name || 'Capitaine', kind: 'captain',
    skills, role: Object.hasOwn(ROLES, saved?.role) ? saved.role : 'navigation',
    work: Number.isFinite(saved?.work) && saved.work >= 0 ? saved.work : 0,
    debt: 0, available: saved?.available !== false
  };
  normalizeSkillProgress(W.captain);
  return W.captain;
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
