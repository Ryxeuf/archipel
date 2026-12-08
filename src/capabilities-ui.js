const navigationActions=[
  [NAV_CAPS.autoCourse,'Cap automatique'],
  [NAV_CAPS.plan,'Itinéraire multi-escales'],
  [NAV_CAPS.forecast,'Prévisions avancées']
];

function navigationAvailability(decision) {
  return decision.allowed?(decision.actor?'Exécutant · '+decision.actor.name:'Accessible'):decision.message;
}

function renderCrewCapabilities() {
  const panel=$('crewCapabilities'), captain=W.captain;
  const title=document.createElement('h3');
  title.textContent='Compétences du capitaine';
  const skills=document.createElement('dl');
  skills.className='captain-skills';
  for(const [key,label] of Object.entries(SKILLS)) {
    const row=document.createElement('div'), term=document.createElement('dt'), data=document.createElement('dd');
    term.textContent=label;
    data.textContent=captain.skills[key]+' / 100';
    row.append(term,data);
    skills.append(row);
  }
  const access=document.createElement('p');
  access.className='muted';
  access.textContent='Cap manuel, retour à Port-Libre et consultation de la Table des cartes accessibles sans seuil.';
  const list=document.createElement('ul');
  list.className='navigation-abilities';
  for(const [id,label] of navigationActions) {
    const entry=document.createElement('li'), name=document.createElement('b'), requirement=document.createElement('span');
    const decision=shipCapability(id);
    name.textContent=label+' · '+CAPABILITY_RULES[id].minimum+' / 100';
    requirement.textContent=navigationAvailability(decision);
    requirement.className=decision.allowed?'ability-ready':'muted';
    entry.append(name,requirement);
    list.append(entry);
  }
  panel.replaceChildren(title,skills,access,list);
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
