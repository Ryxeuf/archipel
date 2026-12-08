const MANUAL_COURSE_RANGE=240;

function courseDecision(target) {
  if(W.combat?.stage==='engaged') {
    return {allowed:false,actor:null,reason:'combat',message:'Terminez le combat ou retirez-vous avant de reprendre la navigation.'};
  }
  if(!target||!Number.isFinite(target.x)||!Number.isFinite(target.y)) {
    return {allowed:false,actor:null,reason:'destination',message:'Destination invalide.'};
  }
  if(!target.id) {
    const decision=shipCapability(NAV_CAPS.manual);
    if(!decision.allowed)return decision;
    if(dist(W.ship,target)>MANUAL_COURSE_RANGE+.0001) {
      return {allowed:false,actor:null,reason:'range',
        message:'Un cap manuel couvre au plus '+MANUAL_COURSE_RANGE+' unités à la fois.'};
    }
    return decision;
  }
  const marker=adventurePlace(target.id)||combatPlace(target.id), place=marker||island(target.id);
  if(!place||(!marker&&place.id!=='p0'&&!W.seen[place.id]&&!missionMapDestinations().some(port=>port.id===place.id))) {
    return {allowed:false,actor:null,reason:'destination',message:'Ce lieu doit être connu pour y mettre automatiquement le cap.'};
  }
  return shipCapability(place.id==='p0'?NAV_CAPS.home:NAV_CAPS.autoCourse);
}

function showCourseNotice(message='') {
  const notice=$('mapCapabilityStatus');
  notice.textContent=message;
  notice.hidden=!message;
}

function setCourse(target,{route=false}={}) {
  if(route && (!target?.port || W.voyage.status!=='underway' || W.voyage.stops[0]!==target.id)) {
    showCourseNotice('Cette destination n’est pas la prochaine étape de l’itinéraire.');
    return false;
  }
  const decision=courseDecision(target);
  if(!decision.allowed) {
    showCourseNotice(decision.message);
    return false;
  }
  const place=target.id?(adventurePlace(target.id)||combatPlace(target.id)||island(target.id)):target;
  if(!route)voyageInterrupt('manual');
  const ship=W.ship;
  ship.target=dist(ship,place)<.001?null:{x:place.x,y:place.y};
  if(ship.target) {
    if(place.port)ship.target.portId=place.id;
    if(place.adventure)ship.target.adventureId=place.id;
    if(place.combat)ship.target.combatId=place.id;
    if(route)ship.target.route=true;
    if(!place.id)ship.target.manual=true;
    if(place.id) {
      markMissionVoyage(place.id);
      if(decision.actor)ship.target.plottedBy=decision.actor.name;
      msg('Cap sur '+place.name+(ship.target.plottedBy?' · tracé par '+ship.target.plottedBy:'')+'.');
    }
  }
  showCourseNotice();
  render();
  save(false);
  return true;
}

function setManualBearing(target) {
  const ship=W.ship, distance=dist(ship,target);
  const fraction=distance>MANUAL_COURSE_RANGE?MANUAL_COURSE_RANGE/distance:1;
  return setCourse({x:ship.x+(target.x-ship.x)*fraction,y:ship.y+(target.y-ship.y)*fraction});
}

function headToPort(id) {
  const port=portChoices().find(place=>place.id===id);
  if(!port)return;
  if(deckChartVisible())openChartDestination(port);
  else setCourse(port);
}

function stopCourse() {
  voyageInterrupt('stopped');
  W.ship.target=null;
  showCourseNotice();
  render();
  save(false);
}

function merchantCanNavigate(ship) {
  return evaluateCapability(NAV_CAPS.autoCourse,{actors:[merchantPilot(ship)]}).allowed;
}
