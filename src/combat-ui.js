const combatStatusLabels={
  available:'Signalement disponible', tracking:'Corsaire signalé', engaged:'Combat engagé',
  victory:'Victoire', retreated:'Repli effectué', defeat:'Défaite'
};
const combatActionButtons=[
  ['combatAccept','accept'],['combatEngage','engage'],
  ['combatPress','press'],['combatGuard','guard'],['combatRetreat','retreat']
];
const combatControls=['combatCourse','combatStop',...combatActionButtons.map(([id])=>id)];

function combatUiText(id,text) {
  const element=$(id);
  if(element.textContent!==text)element.textContent=text;
}

function combatUiNotice(id,text) {
  $(id).hidden=!text;
  combatUiText(id,text);
}

function combatUiButton(id,visible,allowed=visible) {
  const element=$(id);
  element.hidden=!visible;
  element.disabled=!allowed;
}

function combatActionImpact(action) {
  const {enemyDamage,counterDamage}=COMBAT_RULES[action];
  const enemyLoss=Math.min(W.combat.enemyHull,enemyDamage);
  const opening='Corsaire −'+enemyLoss;
  if(enemyLoss===W.combat.enemyHull)return opening+' · victoire';
  const remaining=W.ship.hp-counterDamage;
  const damage=W.ship.hp-Math.max(COMBAT_RULES.minHull,remaining);
  return opening+' · votre coque −'+damage+(remaining<=COMBAT_RULES.minHull?' · défaite':'');
}

function combatUiSummary(combat) {
  if(combat.stage==='available')return 'Suivez le signalement pour localiser le corsaire. Une victoire rapporte '+combat.reward+' PO.';
  if(combat.stage==='tracking')return 'Approchez-vous à '+COMBAT_RULES.engageRange+' unités et arrêtez le navire pour engager le combat.';
  if(combat.stage==='engaged'&&combat.round===0)return 'Choisissez une action par tour. La coque doit rester au-dessus de '+COMBAT_RULES.minHull+' %.';
  const last=combat.history?.at(-1)?.message;
  return last||(combat.stage==='victory'?'Prime reçue · '+combat.reward+' PO.':'');
}

function renderCombat() {
  const focused=document.activeElement, combat=W.combat, stage=combat.stage;
  const destination=combatDestination(), target=W.ship.target;
  const tracking=stage==='tracking', fighting=stage==='engaged';
  const distance=destination?dist(W.ship,destination):0;
  const sailing=destination&&target&&dist(target,destination)<.001;
  const inRange=destination&&distance<=COMBAT_RULES.engageRange;
  const showCourse=tracking&&!!destination&&!inRange&&!sailing;
  const showStop=tracking&&!!inRange&&!!target&&!scene;
  const course=showCourse?courseDecision(destination):null;

  combatUiText('combatTitle',COMBAT_TITLE);
  $('combatStatus').className='combat-status combat-status-'+stage;
  combatUiText('combatStatus',combatStatusLabels[stage]);
  combatUiNotice('combatSummary',combatUiSummary(combat));
  combatUiNotice('combatPosition',tracking&&destination
    ? destination.name+' · '+(sailing?'En route · ':'')+adventureBearing(destination):'');

  $('combatHulls').hidden=stage==='available';
  combatUiText('combatOwnHull',W.ship.hp+' %');
  combatUiText('combatEnemyHull',combat.enemyHull+' / '+COMBAT_RULES.enemyHull);
  $('combatOwnMeter').value=W.ship.hp;
  $('combatEnemyMeter').max=COMBAT_RULES.enemyHull;
  $('combatEnemyMeter').value=combat.enemyHull;
  combatUiNotice('combatRound',stage!=='available'&&!tracking?'Tours joués · '+combat.round:'');

  combatUiButton('combatCourse',showCourse,!!course?.allowed);
  combatUiButton('combatStop',showStop);
  const notes=[];
  for(const [id,action] of combatActionButtons) {
    const visible=action==='accept'?stage==='available':action==='engage'?tracking:fighting;
    const decision=visible?combatDecision(action):null;
    combatUiButton(id,visible,!!decision?.allowed);
    if(decision&&!decision.allowed&&decision.message)notes.push(decision.message);
  }
  if(course&&!course.allowed&&course.message)notes.push(course.message);
  if(fighting) {
    combatUiText('combatPressImpact',combatActionImpact('press'));
    combatUiText('combatGuardImpact',combatActionImpact('guard'));
  }
  combatUiNotice('combatFeedback',[...new Set(notes)].join(' '));

  if($('combatDialog').open&&combatControls.includes(focused?.id)&&(focused.hidden||focused.disabled)) {
    const available=combatControls.map($).find(button=>!button.hidden&&!button.disabled);
    (available||$('combatClose')).focus({preventScroll:true});
  }
}

function showCombat() {
  renderCombat();
  showGameDialog('combatDialog');
}

function updateCombatMap() {
  const {stage}=W.combat, destination=combatDestination();
  const reportHere=stage==='available'&&combatDecision('accept').allowed;
  combatUiNotice('mapCombat',stage==='engaged'?'Reprendre le combat'
    :stage==='tracking'?'Consulter le signalement':reportHere?'Signalement de corsaire':'');
  const manual=stage==='tracking'&&destination&&!scene&&!deckChartVisible()&&!courseDecision(destination).allowed;
  combatUiNotice('combatBearing',manual?'Corsaire · '+adventureBearing(destination):'');
}

$('openCombat').onclick=showCombat;
$('mapCombat').onclick=showCombat;
for(const [id,action] of combatActionButtons) {
  $(id).onclick=()=>{if(!takeCombatAction(action))renderCombat()};
}
$('combatCourse').onclick=()=>{
  const destination=combatDestination();
  if(destination&&setCourse(destination))closeServices();
  else renderCombat();
};
$('combatStop').onclick=()=>{
  if(W.combat.stage==='tracking'&&W.ship.target)stopCourse();
  else renderCombat();
};
