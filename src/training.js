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

function normalizeTraining() {
  const training = W.training;
  const ids = new Set(trainingCharacters().map(character => character?.id));
  if (!training || !Object.hasOwn(SKILLS, training.skill) ||
      !ids.has(training.mentorId) || !ids.has(training.apprenticeId) || training.mentorId === training.apprenticeId ||
      !Number.isSafeInteger(training.hours) || training.hours < 0 || training.hours >= TRAINING_RULES.hours ||
      !Number.isSafeInteger(training.lastWorkedAt) || training.lastWorkedAt < 0 || training.lastWorkedAt > W.time) {
    W.training = null;
  }
  return W.training;
}

function startTraining(mentorId, apprenticeId, skill) {
  if (W.training) return false;
  const {allowed, mentor, apprentice} = trainingDecision(mentorId, apprenticeId, skill);
  if (!allowed) return false;

  W.training = {mentorId, apprenticeId, skill, hours: 0, lastWorkedAt: W.time};
  msg(mentor.name + ' commence une leçon de ' + SKILLS[skill] + ' avec ' + apprentice.name + '.');
  save(false);
  render();
  return true;
}

function cancelTraining() {
  if (!W.training) return false;
  W.training = null;
  msg('Formation annulée.');
  save(false);
  render();
  return true;
}

function forgetTrainingParticipant(id) {
  const training = W.training;
  if (!training || (training.mentorId !== id && training.apprenticeId !== id)) return false;
  W.training = null;
  msg('Formation annulée à la suite du départ d’un participant.');
  return true;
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
