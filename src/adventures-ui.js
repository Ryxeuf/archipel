const adventureStages={
  available:{
    status:'Rumeur disponible',
    description:'Une piste mène à une épave. Renseignez-vous à Port-Libre.',
    action:'adventureStart',decision:()=>adventureStartDecision()
  },
  wreck:{
    status:'Épave à retrouver',
    description:'Rejoignez le repère sur la carte et arrêtez le navire pour récupérer l’indice.',
    action:'adventureRecover',decision:()=>wreckDecision()
  },
  treasure:{
    status:'Indice déchiffré',
    description:'Débarquez sur l’île indiquée et rejoignez le coffre.',
    action:'adventureClaim',decision:()=>treasureDecision()
  },
  completed:{status:'Trésor récupéré'}
};

const adventureControls=['adventureStart','adventureCourse','adventureRecover','adventureClaim','encounterTrade','encounterStop','encounterPass'];
const adventureCompass=['nord','nord-est','est','sud-est','sud','sud-ouest','ouest','nord-ouest'];

function setAdventureText(id,text) {
  const element=$(id);
  if(element.textContent!==text)element.textContent=text;
}

function showAdventureText(id,text) {
  $(id).hidden=!text;
  setAdventureText(id,text);
}

function updateAdventureAction(id,visible,decision) {
  const control=$(id);
  control.hidden=!visible;
  control.disabled=!visible||!decision.allowed;
}

function adventureBearing(destination) {
  const ship=W.ship, distance=dist(ship,destination);
  if(distance<5)return 'À destination';
  const bearing=(Math.atan2(destination.x-ship.x,ship.y-destination.y)*180/Math.PI+360)%360;
  const direction=adventureCompass[Math.round(bearing/45)%8];
  return direction+' ('+Math.round(bearing)%360+'°) · '+seaDistance(distance).replace(' u','\u00a0u');
}

function renderAdventureEncounter() {
  const encounter=activeEncounter();
  $('seaEncounter').hidden=!encounter;
  if(!encounter)return;
  const trade=encounterDecision('trade'), pass=encounterDecision('pass');
  setAdventureText('encounterTitle',encounter.name);
  setAdventureText('encounterDescription',encounter.description);
  setAdventureText('encounterPosition',adventureBearing(encounter));
  setAdventureText('encounterTrade',encounter.offer.label);
  $('encounterTrade').disabled=!trade.allowed;
  $('encounterStop').hidden=!W.ship.target;
  $('encounterPass').disabled=!pass.allowed;
  showAdventureText('encounterFeedback',!trade.allowed?trade.message:!pass.allowed?pass.message:'');
}

function renderAdventures() {
  const focused=document.activeElement;
  const stage=adventureStages[W.adventure.stage];
  const decision=stage.decision?.();
  const destination=adventureDestination();
  const target=W.ship.target;
  const sailing=destination&&target&&dist(target,destination)<.001;
  const near=destination&&!target&&dist(W.ship,destination)<5;
  const offerCourse=!!destination&&!sailing&&!near&&!(W.adventure.stage==='wreck'&&decision.allowed);
  const course=offerCourse?courseDecision(destination):null;

  setAdventureText('adventureTitle',ADVENTURE_TITLE);
  setAdventureText('adventureStatus',stage.status);
  showAdventureText('adventureDescription',W.adventure.stage==='completed'
    ? 'Le coffre a rapporté '+W.adventure.reward+' PO.' : stage.description);
  showAdventureText('adventurePosition',destination
    ? destination.name+' · '+(sailing?'En route · ':'')+adventureBearing(destination) : '');
  for(const entry of Object.values(adventureStages)) {
    if(entry.action)updateAdventureAction(entry.action,entry===stage,decision);
  }
  updateAdventureAction('adventureCourse',offerCourse,course);
  const notes=[decision,course].filter(item=>item&&!item.allowed&&item.message).map(item=>item.message);
  showAdventureText('adventureFeedback',[...new Set(notes)].join(' '));
  renderAdventureEncounter();

  if($('adventuresDialog').open&&adventureControls.includes(focused?.id)&&(focused.disabled||focused.closest('[hidden]'))) {
    const next=adventureControls.map($).find(button=>!button.disabled&&!button.closest('[hidden]'));
    (next||$('adventuresClose')).focus({preventScroll:true});
  }
}

function showAdventures() {
  renderAdventures();
  showGameDialog('adventuresDialog');
}

function updateAdventureMap() {
  const destination=adventureDestination();
  const encounter=activeEncounter();
  const rumourHere=W.adventure.stage==='available'&&adventureStartDecision().allowed;
  const action=encounter?'Rencontre en mer':destination?'Journal d’aventure':rumourHere?'Rumeur à Port-Libre':'';
  showAdventureText('mapAdventure',action);

  const manual=destination&&!scene&&!deckChartVisible()&&!shipCapability(NAV_CAPS.autoCourse).allowed;
  showAdventureText('mapAdventureBearing',manual
    ? (destination.adventure==='wreck'?'Épave':'Trésor')+' · '+adventureBearing(destination) : '');

  const weather=seaWeather();
  const percentage=Math.round((weather.speedFactor-1)*100);
  const effect=percentage?' · vitesse '+(percentage>0?'+':'')+percentage+' %':'';
  const next=Number.isFinite(weather.nextChange)?' · prochain relevé '+timeInLog(weather.nextChange):'';
  showAdventureText('mapWeather','Météo · '+weather.label+effect+next);
}

$('openAdventures').onclick=showAdventures;
$('mapAdventure').onclick=showAdventures;
$('adventureStart').onclick=()=>startAdventure();
$('adventureRecover').onclick=()=>recoverWreck();
$('adventureClaim').onclick=()=>claimTreasure();
$('adventureCourse').onclick=()=>{
  const destination=adventureDestination();
  if(destination&&setCourse(destination))closeServices();
  else renderAdventures();
};
$('encounterStop').onclick=()=>{
  if(activeEncounter()&&W.ship.target)stopCourse();
  else renderAdventures();
};
for(const [id,action] of [['encounterTrade','trade'],['encounterPass','pass']]) {
  $(id).onclick=()=>{if(!resolveEncounter(action))renderAdventures()};
}
