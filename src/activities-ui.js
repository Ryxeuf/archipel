let activityOverview;

function activityAdventureActive() {
  return W.adventure?.stage==='wreck'||W.adventure?.stage==='treasure';
}

function activityPatrolActive() {
  return W.combat?.stage==='tracking'||W.combat?.stage==='engaged';
}

function canOpenActivityConstruction() {
  if(!W.ship.construction?.order)return false;
  if(!scene)return true;
  const entrance=SERVICES.yard.entry;
  return !!servicePort()&&!path.length&&localPos.x===entrance.x&&localPos.y===entrance.y;
}

const activityOverviewLinks={
  adventure:{id:'activityAdventure', label:'Voir l’aventure', allowed:activityAdventureActive, open:()=>showAdventures()},
  patrol:{id:'activityPatrol', label:'Voir la patrouille', allowed:activityPatrolActive, open:()=>showCombat()},
  construction:{id:'activityConstruction', label:'Suivre la commande', allowed:canOpenActivityConstruction, open:()=>showConstruction()}
};

function activityOverviewGuide() {
  const clues=[];
  if(maritimeMissions().some(mission=>mission.status==='available'&&mission.originId==='p0')) {
    clues.push('le contrat dans « Disponibles »');
  }
  if(W.adventure?.stage==='available')clues.push('la rumeur dans « Aventures »');
  if(W.combat?.stage==='available')clues.push('le signalement dans « Patrouille corsaire »');
  return clues.length?'À Port-Libre, retrouvez '+clues.join(' · ')+'.':'Aucune activité en cours.';
}

function activityCargo(objectives) {
  const required=new Map();
  for(const {good,quantity} of objectives)required.set(good,(required.get(good)||0)+quantity);
  return [...required].map(([good,quantity])=>
    (W.ship.inv[good]||0)+' / '+quantity+' '+(NAMES[good]||good).toLowerCase()).join(' · ');
}

function activityOverviewEntries() {
  const entries=activeMaritimeMissions().map(mission=>({
    key:'mission:'+mission.id, kind:'contract', title:'Contrat · '+mission.title,
    detail:[missionStates[mission.status],missionDestination(mission)?.name,activityCargo(mission.objectives||[])].filter(Boolean).join(' · ')
  }));
  const contract=W.contracts?.active;
  if(contract) {
    const port=island(contract.destination);
    const ready=W.ship.inv[contract.good]>=contract.qty;
    const state=ready?(servicePort()?.id===port?.id?'Prêt à livrer':'Cargaison réunie'):'Cargaison à réunir';
    const cargo=activityCargo([{good:contract.good,quantity:contract.qty}]);
    entries.push({key:'trade-contract',kind:'contract',title:'Contrat de négoce',
      detail:[state,port?.name,cargo].filter(Boolean).join(' · ')});
  }
  if(activityAdventureActive()) {
    const step=W.adventure.stage==='wreck'?'Épave à retrouver':'Coffre à rejoindre';
    entries.push({key:'adventure',kind:'adventure',title:'Aventure · '+ADVENTURE_TITLE,
      detail:[step,adventureDestination()?.name].filter(Boolean).join(' · ')});
  }
  if(activityPatrolActive()) {
    const detail=W.combat.stage==='engaged'
      ? 'Combat engagé · '+W.combat.round+' tours joués'
      : ['Corsaire signalé',combatDestination()?.name].filter(Boolean).join(' · ');
    entries.push({key:'patrol',kind:'patrol',title:COMBAT_TITLE,detail});
  }
  const order=W.ship.construction?.order, model=order&&SHIP_HULLS[order.hullId];
  if(model) {
    const here=servicePort()?.id===order.portId;
    const state=!here?'En attente de votre retour':paused?'En pause':'En cours';
    entries.push({key:'construction',kind:'construction',title:'Chantier · '+model.label,
      detail:[island(order.portId)?.name,order.hours+' / '+model.hours+' h',state].filter(Boolean).join(' · ')});
  }
  const next=voyageStops()[0];
  if(next)entries.push({key:'voyage',kind:'voyage',title:'Itinéraire',detail:'Prochaine escale · '+next.name});
  return entries;
}

function createActivityOverview(panel) {
  const title=document.createElement('h3'), guide=document.createElement('p'), list=document.createElement('ul');
  title.id='activityOverviewTitle';
  title.tabIndex=-1;
  title.textContent='Suivi des activités';
  guide.id='activityOverviewGuide';
  guide.className='muted';
  list.id='activityOverviewList';
  panel.setAttribute('aria-labelledby',title.id);
  panel.replaceChildren(title,guide,list);
  return {title,guide,list,rows:new Map()};
}

function createActivityOverviewRow(kind) {
  const row=document.createElement('li'), copy=document.createElement('div');
  const title=document.createElement('strong'), detail=document.createElement('p');
  row.dataset.activityKind=kind;
  copy.append(title,detail);
  row.append(copy);
  const link=activityOverviewLinks[kind];
  const button=link?document.createElement('button'):null;
  if(button) {
    button.id=link.id;
    button.type='button';
    button.textContent=link.label;
    button.onclick=()=>{
      if(link.allowed())link.open();
      else renderActivityOverview();
    };
    row.append(button);
  }
  return {row,title,detail,button};
}

function renderActivityOverview() {
  activityOverview??=createActivityOverview($('missionOverview'));
  const {guide,list,rows,title}=activityOverview;
  const focused=document.activeElement;
  const restoreFocus=focused&&$('missionsDialog').open&&[...rows.values()].some(row=>row.button===focused);
  const entries=activityOverviewEntries(), updated=new Map();
  for(const entry of entries) {
    const row=rows.get(entry.key)||createActivityOverviewRow(entry.kind);
    if(row.title.textContent!==entry.title)row.title.textContent=entry.title;
    if(row.detail.textContent!==entry.detail)row.detail.textContent=entry.detail;
    if(row.button)row.button.hidden=!activityOverviewLinks[entry.kind].allowed();
    updated.set(entry.key,row);
  }
  const previousKeys=[...rows.keys()];
  if(previousKeys.length!==entries.length||entries.some((entry,index)=>entry.key!==previousKeys[index])) {
    list.replaceChildren(...[...updated.values()].map(row=>row.row));
  }
  activityOverview.rows=updated;
  list.hidden=!entries.length;
  guide.hidden=!!entries.length;
  if(!guide.hidden) {
    const message=activityOverviewGuide();
    if(guide.textContent!==message)guide.textContent=message;
  }
  if(restoreFocus) {
    const links=[...updated.values()].map(row=>row.button).filter(button=>button&&!button.hidden);
    const next=links.includes(focused)?focused:links[0]||title;
    if(document.activeElement!==next)next.focus({preventScroll:true});
  }
}
