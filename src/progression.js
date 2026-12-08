const PRACTICE_XP = {captainPassage: 0.8, sailorPassage: 0.2, fishing: 1, repair: 1, harvest: 1};

function practiceThreshold(level) {
  return 10 + 2 * Math.floor(level / 20);
}

function normalizeSkillProgress(actor) {
  const saved = actor.experience;
  actor.experience = {};
  for (const skill of Object.keys(SKILLS)) {
    const level = actor.skills[skill];
    const experience = saved?.[skill];
    if (level < 100 && Number.isFinite(experience) && experience > 0) {
      actor.experience[skill] = Math.min(experience, practiceThreshold(level) - 0.000001);
    }
  }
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
