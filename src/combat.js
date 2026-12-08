const COMBAT_TITLE = 'La Patrouille des Brisants';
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

function combatDestination() {
  const combat = W.combat;
  return combat.stage === 'tracking' || combat.stage === 'engaged' ? combat.target : null;
}

function combatPlace(id) {
  const place = combatDestination();
  return place?.id === id ? place : null;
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
