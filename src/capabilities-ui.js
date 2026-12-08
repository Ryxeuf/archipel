const navigationActions=[
  [NAV_CAPS.autoCourse,'Cap automatique'],
  [NAV_CAPS.plan,'Itinéraire multi-escales'],
  [NAV_CAPS.forecast,'Prévisions avancées']
];

function navigationAvailability(decision) {
  return decision.allowed?(decision.actor?'Exécutant · '+decision.actor.name:'Accessible'):decision.message;
}

const practiceNumber=new Intl.NumberFormat('fr-FR',{maximumFractionDigits:2});
let crewSkillControls, trainingControls;

function skillProgressText(actor,key) {
  const level=actor.skills[key];
  if(level>=100)return 'Maîtrise maximale';
  const progress=practiceNumber.format(actor.experience?.[key]||0);
  return 'Pratique · '+progress+' / '+practiceThreshold(level)+' pts vers le niv. '+(level+1);
}

function sailorPracticePanel(actor) {
  const details=document.createElement('details'), summary=document.createElement('summary');
  const list=document.createElement('dl');
  details.className='crew-practice';
  details.dataset.practiceActor=actor.id;
  summary.textContent='Progression de '+actor.name;
  for(const [key,label] of Object.entries(SKILLS)) {
    const term=document.createElement('dt'), data=document.createElement('dd');
    term.textContent=label;
    data.textContent=skillProgressText(actor,key);
    list.append(term,data);
  }
  details.append(summary,list);
  return details;
}

function updateCrewOptions(select,entries) {
  const options=select.options;
  if(options.length===entries.length && entries.every(([value],index)=>value===options[index].value)) {
    entries.forEach(([,label],index)=>{
      if(options[index].textContent!==label)options[index].textContent=label;
    });
    return;
  }
  const previous=select.value;
  select.replaceChildren(...entries.map(([value,label])=>{
    const option=document.createElement('option');
    option.value=value;
    option.textContent=label;
    return option;
  }));
  if(entries.some(([value])=>value===previous))select.value=previous;
}

function crewChoice(label,id,options=[]) {
  const field=document.createElement('label'), select=document.createElement('select');
  field.className='crew-choice';
  field.textContent=label;
  select.id=id;
  updateCrewOptions(select,options);
  field.append(select);
  return {field,select};
}

function createCrewSkillControls(panel) {
  const title=document.createElement('h3'), skills=document.createElement('dl');
  const access=document.createElement('p'), list=document.createElement('ul');
  const roles=Object.entries(ROLES).filter(([role])=>role!=='harvest');
  const {field,select}=crewChoice('Affectation du capitaine','captainRole',roles);
  title.textContent='Compétences du capitaine';
  select.onchange=()=>setRole(W.captain.id,select.value);
  skills.className='captain-skills';
  access.className='muted';
  access.textContent='Cap manuel, retour à Port-Libre et consultation de la Table des cartes accessibles sans seuil.';
  list.className='navigation-abilities';
  panel.replaceChildren(title,field,skills,access,list);
  return {role:select,skills,list};
}

function renderCrewCapabilities() {
  crewSkillControls??=createCrewSkillControls($('crewCapabilities'));
  const {role,skills,list}=crewSkillControls, captain=W.captain;
  if(role.value!==captain.role)role.value=captain.role;
  const skillRows=[];
  for(const [key,label] of Object.entries(SKILLS)) {
    const row=document.createElement('div'), term=document.createElement('dt'), data=document.createElement('dd');
    const progress=document.createElement('small');
    term.textContent=label;
    data.textContent=captain.skills[key]+' / 100';
    progress.className='skill-progress';
    progress.textContent=skillProgressText(captain,key);
    data.append(progress);
    if(key==='harvest'){
      const effect=document.createElement('small');
      effect.className='skill-progress';
      effect.textContent='Niv. '+CAPABILITY_RULES[WORK_CAPS.harvestBonus].minimum+' · jusqu’à 2 unités par récolte';
      data.append(effect);
    }
    row.append(term,data);
    skillRows.push(row);
  }
  skills.replaceChildren(...skillRows);
  const abilityRows=[];
  for(const [id,label] of navigationActions) {
    const entry=document.createElement('li'), name=document.createElement('b'), requirement=document.createElement('span');
    const decision=shipCapability(id);
    name.textContent=label+' · '+CAPABILITY_RULES[id].minimum+' / 100';
    requirement.textContent=navigationAvailability(decision);
    requirement.className=decision.allowed?'ability-ready':'muted';
    entry.append(name,requirement);
    abilityRows.push(entry);
  }
  list.replaceChildren(...abilityRows);
}

function createTrainingControls(panel) {
  const title=document.createElement('h3'), instructions=document.createElement('p');
  const fields=document.createElement('div'), actions=document.createElement('div');
  const status=document.createElement('p'), feedback=document.createElement('p');
  const progress=document.createElement('progress');
  const mentor=crewChoice('Formateur','trainingMentor');
  const apprentice=crewChoice('Élève','trainingApprentice');
  const skill=crewChoice('Compétence','trainingSkill',Object.entries(SKILLS));
  const start=document.createElement('button'), cancel=document.createElement('button');
  const {hours,minMentorSkill,skillGap}=TRAINING_RULES;

  title.id='crewTrainingTitle';
  title.textContent='Formation';
  panel.setAttribute('aria-labelledby',title.id);
  instructions.className='muted';
  instructions.textContent='Cours de '+hours+' h de jeu à bord, à quai. Les deux participants doivent être au repos et à jour de leur solde. Le formateur doit avoir au moins '+minMentorSkill+' dans la compétence et plus de '+skillGap+' points d’avance. L’élève peut atteindre un niveau inférieur de '+skillGap+' points à celui du formateur.';
  fields.className='training-choices';
  fields.append(skill.field,mentor.field,apprentice.field);
  for(const field of [skill,mentor,apprentice])field.select.onchange=renderTraining;

  status.className='training-status';
  status.setAttribute('aria-live','polite');
  feedback.className='muted';
  feedback.setAttribute('aria-live','polite');
  progress.max=hours;
  progress.setAttribute('aria-label','Heures de formation effectuées');

  actions.className='toolbar training-actions';
  start.type=cancel.type='button';
  start.id='trainingStart';
  start.textContent='Démarrer le cours';
  cancel.id='trainingCancel';
  cancel.textContent='Annuler le cours';
  start.onclick=()=>{
    if(!startTraining(mentor.select.value,apprentice.select.value,skill.select.value))renderTraining();
  };
  cancel.onclick=cancelTraining;
  actions.append(start,cancel);
  panel.replaceChildren(title,instructions,fields,status,progress,feedback,actions);
  return {mentor:mentor.select,apprentice:apprentice.select,skill:skill.select,start,cancel,status,progress,feedback};
}

function trainingDefaultPair(characters,skill) {
  const level=actor=>actor.skills[skill]||0;
  const ranked=[...characters].sort((a,b)=>level(b)-level(a));
  const resting=ranked.filter(actor=>actor.role==='rest'&&!actor.debt);
  const mentor=resting.find(actor=>level(actor)>=TRAINING_RULES.minMentorSkill)||ranked[0];
  const learner=resting.filter(actor=>actor!==mentor).at(-1)||ranked.filter(actor=>actor!==mentor).at(-1);
  return {mentor:mentor?.id||'',apprentice:learner?.id||''};
}

function renderTraining() {
  trainingControls??=createTrainingControls($('crewTraining'));
  const {mentor,apprentice,skill,start,cancel,status,progress,feedback}=trainingControls;
  const lesson=W.training, characters=trainingCharacters();
  const focused=document.activeElement;
  if(lesson&&skill.value!==lesson.skill)skill.value=lesson.skill;
  const options=characters.map(actor=>[actor.id,actor.name+' · '+(actor.skills[skill.value]||0)+' / 100']);
  const defaults=trainingDefaultPair(characters,skill.value);
  const selectors=[[mentor,lesson?.mentorId??mentor.value,defaults.mentor],
    [apprentice,lesson?.apprenticeId??apprentice.value,defaults.apprentice]];
  for(const [control,previous,fallback] of selectors) {
    const keepPrevious=lesson||options.some(([id])=>id===previous);
    const value=keepPrevious?previous:fallback;
    updateCrewOptions(control,options);
    if(control.value!==value)control.value=value;
    control.disabled=!!lesson;
  }

  const decision=trainingDecision(mentor.value,apprentice.value,skill.value);
  skill.disabled=!!lesson;
  start.hidden=!!lesson;
  start.disabled=!!lesson||!decision.allowed;
  cancel.hidden=!lesson;
  status.hidden=progress.hidden=!lesson;
  if(lesson) {
    const activity=decision.allowed&&!paused?'En cours':'En pause';
    const summary=activity+' · '+lesson.hours+' / '+TRAINING_RULES.hours+' h';
    if(status.textContent!==summary)status.textContent=summary;
    progress.value=lesson.hours;
  }
  const message=characters.length<2&&!lesson?'Recrutez un marin pour former un binôme.'
    :!decision.allowed?decision.message:lesson&&paused?'Le temps de jeu est en pause.':'';
  feedback.hidden=!message;
  if(feedback.textContent!==message)feedback.textContent=message;
  if(lesson&&focused===start)cancel.focus({preventScroll:true});
  if(!lesson&&focused===cancel)(start.disabled?skill:start).focus({preventScroll:true});
}

function sailorNavigationPreview(sailor, hiring) {
  const text=document.createElement('small');
  text.className='sailor-capability';
  if(!hiring && sailor.debt) {
    text.textContent='Délégation suspendue par la solde impayée.';
    return text;
  }
  const potential={...sailor,kind:'sailor',role:'navigation'};
  const context={actors:[potential],station:'chart',equipment:['chartTable']};
  const options=navigationActions.filter(([id])=>evaluateCapability(id,context).allowed).map(([,label])=>label.toLowerCase());
  if(!options.length) {
    text.textContent='Navigation · aucun seuil atteint.';
  } else {
    text.textContent=(hiring||sailor.role!=='navigation'?'En l’affectant à Navigation · ':'Délégation possible · ')+options.join(', ')+'.';
  }
  return text;
}

function updateManualMissionBearing() {
  const display=$('manualMissionBearing');
  const mission=activeMaritimeMissions().find(item=>item.destination);
  if(!mission||scene||deckChartVisible()||shipCapability(NAV_CAPS.autoCourse).allowed) {
    display.hidden=true;
    return;
  }
  const ship=W.ship, target=mission.destination;
  const distance=dist(ship,target);
  const bearing=(Math.atan2(target.x-ship.x,ship.y-target.y)*180/Math.PI+360)%360;
  const compass=['nord','nord-est','est','sud-est','sud','sud-ouest','ouest','nord-ouest'];
  display.hidden=false;
  display.textContent=distance<5?'◆ Mission · À destination':
    '◆ Mission · '+compass[Math.round(bearing/45)%8]+' ('+Math.round(bearing)%360+'°) · '+seaDistance(distance);
}
