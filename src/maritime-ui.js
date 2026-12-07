const missionStates = {
  available:'Disponible', accepted:'Acceptée', in_progress:'En cours',
  objectives_complete:'Prête à livrer', completed:'Terminée', abandoned:'Abandonnée', failed:'Échouée'
};
const voyageStates = {
  draft:'En préparation', underway:'En route', paused:'Itinéraire interrompu',
  at_stop:'Escale atteinte · départ à votre signal', completed:'Itinéraire terminé'
};
let missionTab='available';
let selectedChartPort=null;
let expeditionMissionId=null;
let preferredExpeditionPort=null;
let preferredLegFocus=null;

const seaNumber = new Intl.NumberFormat('fr-FR',{maximumFractionDigits:1});
function seaDistance(distance) {
  return seaNumber.format(Math.round(distance))+' u';
}

function seaDuration(seconds) {
  const count=Math.ceil(seconds);
  return count>=60?Math.floor(count/60)+' min '+String(count%60).padStart(2,'0')+' s':count+' s';
}

function seaTime(realSeconds) {
  const hours=realSeconds/(CONFIG.tickMs/1000);
  return seaDuration(realSeconds)+' · '+seaNumber.format(hours)+' h de jeu';
}

function timeInLog(hour) {
  return 'J'+(1+Math.floor(hour/DAY_HOURS))+' · '+String(hour%DAY_HOURS).padStart(2,'0')+' h';
}

function portChoices() {
  const choices=new Map(knownPorts().map(port=>[port.id,port]));
  for(const port of missionMapDestinations()) {
    choices.set(port.id,{...(island(port.id)||port),mission:true});
  }
  return [...choices.values()];
}

function chartPoints() {
  const points=new Map(all().filter(place=>W.seen[place.id]).map(place=>[place.id,place]));
  for(const port of missionMapDestinations())points.set(port.id,{...(island(port.id)||port),mission:true});
  return [...points.values()];
}

function missionMatches(mission,tab) {
  if(tab==='active')return ACTIVE_MARITIME_STATUSES.has(mission.status);
  if(tab==='closed')return mission.status==='abandoned'||mission.status==='failed';
  return mission.status===tab;
}

function restorePanelControl(container,attribute,focus) {
  if(!focus)return;
  [...container.querySelectorAll('['+attribute+']')]
    .find(button=>button.getAttribute(attribute)===focus&&!button.disabled)?.focus({preventScroll:true});
}

function showMissions(tab=activeMaritimeMissions().length?'active':'available') {
  missionTab=tab;
  refreshMissionPanel();
  showGameDialog('missionsDialog');
}

function missionButton(card,mission,action,label,handler,disabled=false,primary=false) {
  const button=b(label,handler,disabled);
  button.dataset.missionAction=action;
  button.dataset.missionId=mission.id;
  button.dataset.missionControl=mission.id+':'+action;
  if(primary)button.classList.add('primary');
  card.append(button);
}

function prepareMissionAtTable(id) {
  if(scene)return;
  expeditionMissionId=id;
  preferredExpeditionPort=maritimeMission(id)?.destination.id;
  if(deckChartVisible()) {
    openExpedition();
    return;
  }
  closeServices();
  openDeck();
  walkDeck(stations.chart.access,'expedition');
}

function missionCard(mission) {
  const card=document.createElement('article');
  const destination=missionDestination(mission);
  const title=document.createElement('h3'), state=document.createElement('span');
  const banner=document.createElement('div'), description=document.createElement('p');
  card.className='mission-card';
  banner.className='row';
  title.textContent=mission.title;
  state.className='mission-state';
  state.textContent=missionStates[mission.status]||mission.status;
  banner.append(title,state);
  description.textContent=mission.description;
  card.append(banner,description);

  const cargo=document.createElement('ul');
  for(const objective of mission.objectives||[]) {
    const row=document.createElement('li'), name=NAMES[objective.good]?.toLowerCase()||objective.good;
    const delivered=mission.progress?.delivered?.[objective.good]||0;
    const count=W.ship.inv[objective.good]||0;
    row.textContent=mission.status==='completed'
      ? delivered+' '+name+' livrés'
      : objective.quantity+' '+name+' à livrer · '+count+' en cale';
    cargo.append(row);
  }
  const facts=document.createElement('p');
  const distance=destination?(mission.status==='completed'?0:dist(W.ship,destination)):0;
  facts.className='mission-target';
  facts.textContent=(destination?.name||'Destination à établir')+' · '+seaDistance(distance)+' restantes · '+mission.reward.gold+' PO';
  const issuer=document.createElement('p');
  issuer.className='muted';
  issuer.textContent=mission.issuer+(mission.acceptedAt==null?'':' · Acceptée '+timeInLog(mission.acceptedAt))
    +(mission.completedAt==null?'':' · Livrée '+timeInLog(mission.completedAt));
  card.append(facts,issuer,cargo);

  const port=servicePort();
  const actions=document.createElement('div');
  actions.className='toolbar mission-actions';
  if(mission.status==='available') {
    missionButton(actions,mission,'accept','Accepter le contrat',()=>{
      if(acceptMaritimeMission(mission.id)){missionTab='active';refreshMissionPanel();}
    },port?.id!==mission.originId,true);
    const note=document.createElement('small');
    note.textContent=port?.id===mission.originId
      ? 'Les matériaux sont à acquérir. Boisvert, au nord-est de Port-Libre, produit du bois.'
      : 'Contrat à accepter à Port-Libre.';
    actions.append(note);
  }
  if(ACTIVE_MARITIME_STATUSES.has(mission.status)) {
    const atDestination=port?.id===destination?.id;
    const delivery=missionDeliveryCargo(mission,port);
    missionButton(actions,mission,'deliver','Livrer la cargaison',()=>{
      if(deliverMaritimeMission(mission.id)){missionTab='completed';refreshMissionPanel();}
    },!delivery,true);
    missionButton(actions,mission,'course','Mettre le cap',()=>{
      if(setCourse(destination))closeServices();
    },!!scene||atDestination);
    missionButton(actions,mission,'plan','Préparer à la table des cartes',()=>prepareMissionAtTable(mission.id),!!scene);
    missionButton(actions,mission,'abandon','Abandonner',()=>{
      if(abandonMaritimeMission(mission.id)){missionTab='closed';refreshMissionPanel();}
    });
    const note=document.createElement('small');
    note.textContent=atDestination?(delivery?'La cargaison peut être remise ici.':'Il manque des marchandises pour livrer.')
      :(scene?'Remontez à bord pour prendre le cap.':'Livraison au comptoir, une fois à quai.');
    actions.append(note);
  }
  if(actions.children.length)card.append(actions);
  if(mission.history.length) {
    const history=document.createElement('details'), summary=document.createElement('summary');
    summary.textContent='Historique';
    history.append(summary);
    history.open=openedMissionHistory.has(mission.id);
    history.ontoggle=()=>{
      if(history.isConnected) {
        if(history.open)openedMissionHistory.add(mission.id);
        else openedMissionHistory.delete(mission.id);
      }
    };
    for(const entry of mission.history) {
      const row=document.createElement('p');
      row.textContent=timeInLog(entry.time)+' · '+(missionStates[entry.status]||entry.status);
      history.append(row);
    }
    card.append(history);
  }
  return card;
}

const openedMissionHistory=new Set();
function refreshMissionPanel() {
  const panel=$('missionCards');
  const focus=document.activeElement?.dataset.missionControl;
  const scroll=$('missionsDialog').scrollTop;
  for(const tab of $('missionTabs').querySelectorAll('button'))tab.setAttribute('aria-pressed',tab.dataset.missionTab===missionTab);
  const list=maritimeMissions().filter(mission=>missionMatches(mission,missionTab));
  panel.replaceChildren(...list.map(missionCard));
  if(!list.length) {
    const empty=document.createElement('p');
    empty.className='muted';
    empty.textContent='Aucune mission dans cette rubrique.';
    panel.append(empty);
  }
  restorePanelControl(panel,'data-mission-control',focus);
  $('missionsDialog').scrollTop=scroll;
}

function relevantMission() {
  return activeMaritimeMissions().find(mission=>mission.id===expeditionMissionId)||activeMaritimeMissions()[0];
}

function openExpedition() {
  if(!deckChartVisible())return;
  renderExpedition();
  showGameDialog('expeditionDialog');
}

function fillVoyageSelect(choices,mission) {
  const select=$('voyageSelect');
  const current=preferredExpeditionPort||select.value;
  preferredExpeditionPort=null;
  const key=JSON.stringify(choices.map(port=>[port.id,port.name,port.mission]));
  if(select.dataset.choices!==key) {
    select.dataset.choices=key;
    select.replaceChildren(...choices.map(port=>{
      const option=document.createElement('option');
      option.value=port.id;
      option.textContent=(port.mission?'◆ ':'')+port.name;
      return option;
    }));
  }
  const target=mission?.destination?.id;
  if(choices.some(port=>port.id===current))select.value=current;
  else if(target&&choices.some(port=>port.id===target))select.value=target;
}

function expeditionMetrics(forecast) {
  const ship=W.ship, section=$('expeditionMetrics');
  const days=forecast.autonomyHours===null?'Plus d’un an':seaNumber.format(forecast.autonomyHours/DAY_HOURS)+' j';
  const values=[
    ['Distance restante',seaDistance(forecast.distance)],['Temps de mer',seaTime(forecast.seconds)],
    ['Vitesse actuelle',seaNumber.format(navigationSpeed())+' u/s'],['Coque',ship.hp+' %'],
    ['Équipage',ship.crew?'Capitaine + '+ship.crew+' marin'+(ship.crew>1?'s':''):'Capitaine seul'],['Cale',load()+' / '+capacity()+' u'],
    ['Vivres à bord',ship.inv.food+(fittingLocation('reserve')?' · '+reserveUsed()+'/12 en réserve':'')],
    ['Consommation',seaNumber.format(forecast.dailyConsumption)+' '+(forecast.dailyConsumption===1?'vivre':'vivres')+' / j'],
    ['Pêche estimée sur 24 h',forecast.dailyFishing+' vivres'],
    ['Autonomie alimentaire',days],
    ['Entretien estimé',forecast.woodUsed+' bois · +'+forecast.repairAmount+' % coque'],
    ['Vivres consommés en route',forecast.foodUsed+' · '+forecast.fishCaught+' pêchés'],
    ['Soldes en route',forecast.wages+' PO'+(forecast.unpaidWages?' · '+forecast.unpaidWages+' PO impayés':'')],
    ['Trésorerie',ship.gold+' PO']
  ];
  section.replaceChildren(...values.map(([label,value])=>{
    const item=document.createElement('div'), term=document.createElement('dt'), data=document.createElement('dd');
    term.textContent=label;
    data.textContent=value;
    item.append(term,data);
    return item;
  }));
}

function expeditionCargo(mission,forecast) {
  const section=$('expeditionCargo');
  section.replaceChildren();
  const warnings=[];
  if(forecast.foodExhausted && forecast.seconds>0) {
    warnings.push('Les vivres pourraient s’épuiser en mer. Ajoutez une escale ou ravitaillez avant le départ.');
  }
  if(forecast.unpaidWages && forecast.seconds>0)warnings.push('La trésorerie pourrait laisser des soldes impayées.');
  if(mission) {
    const title=document.createElement('h3'), rows=document.createElement('ul');
    title.textContent='Cargaison · '+mission.title;
    for(const {good,quantity} of mission.objectives) {
      const row=document.createElement('li');
      const available=W.ship.inv[good]||0;
      row.textContent=available+' / '+quantity+' '+NAMES[good].toLowerCase()+' en cale';
      rows.append(row);
      const arrival=forecast.legs.findIndex(leg=>leg.id===mission.destination.id);
      const used=good==='wood'
        ? forecast.legs.slice(0,arrival<0?forecast.legs.length:arrival+1).reduce((sum,leg)=>sum+leg.woodUsed,0)
        : 0;
      if(available>=quantity && available-used<quantity)warnings.push('L’entretien pourrait entamer le bois réservé à la livraison.');
    }
    section.append(title,rows);
  }
  const warning=$('expeditionWarning'), text=warnings.join(' ');
  warning.hidden=!text;
  if(warning.textContent!==text)warning.textContent=text;
}

function renderVoyageLegs(stops,forecast) {
  const list=$('voyageLegs'), focus=preferredLegFocus||document.activeElement?.dataset.legControl;
  preferredLegFocus=null;
  if(!stops.length) {
    list.replaceChildren();
    return;
  }
  const busy=W.voyage.status==='underway';
  const direct=forecast.legs;
  list.replaceChildren(...stops.map((stop,index)=>{
    const row=document.createElement('li'), display=document.createElement('div');
    const label=document.createElement('span'), actions=document.createElement('div');
    display.className='voyage-leg';
    actions.className='leg-actions';
    const leg=direct[index];
    label.textContent=stop.name+(leg?' · '+seaDistance(leg.distance)+' · '+seaDuration(leg.seconds):'');
    for(const [text,verb,command,disabled] of [
      ['↑','Monter',()=>movePlannerStop(index,-1,'Monter'),index===0],
      ['↓','Descendre',()=>movePlannerStop(index,1,'Descendre'),index===stops.length-1],
      ['×','Retirer',()=>voyageRemoveStop(index),false]
    ]) {
      const control=b(text,command,busy||disabled);
      control.dataset.legControl=index+':'+verb;
      control.setAttribute('aria-label',verb+' '+stop.name);
      actions.append(control);
    }
    display.append(label,actions);
    row.append(display);
    return row;
  }));
  if(focus) {
    const buttons=[...list.querySelectorAll('button:enabled')];
    const row=focus.split(':')[0]+':';
    (buttons.find(button=>button.dataset.legControl===focus)||
      buttons.find(button=>button.dataset.legControl.startsWith(row))||$('voyageSelect')).focus({preventScroll:true});
  }
}

function movePlannerStop(index,delta,verb) {
  preferredLegFocus=(index+delta)+':'+verb;
  if(!voyageMoveStop(index,delta))preferredLegFocus=null;
}

function renderExpedition() {
  const mission=relevantMission();
  const choices=portChoices().filter(port=>port.id!==servicePort()?.id);
  fillVoyageSelect(choices,mission);
  const stops=voyageStops();
  const completed=W.voyage.status==='completed'&&!stops.length;
  const preview=!stops.length&&!completed;
  const previewTarget=choices.find(port=>port.id===$('voyageSelect').value)||missionDestination(mission);
  const forecast=forecastVoyage(preview&&previewTarget?[previewTarget]:stops);
  const last=island(W.voyage.lastPortId);
  const destination=completed?last:stops.at(-1)||previewTarget;
  $('expeditionDestination').textContent=destination?(completed?'Arrivée · ':preview?'Trajet direct estimé vers ':'Dernière étape · ')+destination.name:'Choisissez une destination.';
  expeditionMetrics(forecast);
  expeditionCargo(mission,forecast);
  renderVoyageLegs(stops,forecast);
  const state=W.voyage.status;
  $('voyageStatus').textContent=stops.length||completed
    ? voyageStates[state]+(state==='at_stop'&&last?' · '+last.name:'')
    : 'Ajoutez une destination pour tracer l’itinéraire.';
  const visited=W.voyage.arrivals.map(event=>island(event.portId)?.name).filter(Boolean);
  $('voyageVisited').hidden=!visited.length;
  $('voyageVisited').textContent=visited.length?'Étapes atteintes · '+visited.join(' → '):'';
  const busy=W.voyage.status==='underway';
  $('voyageAdd').disabled=busy||!choices.length;
  $('voyageStop').disabled=!busy;
  $('voyageStart').disabled=busy||!stops.length||!!scene;
  $('voyageStart').textContent=W.voyage.status==='paused'||W.voyage.status==='at_stop'?'Reprendre l’itinéraire':'Prendre le départ';
}

function openChartDestination(port) {
  selectedChartPort=port;
  refreshChartDestination();
  showGameDialog('chartDestinationDialog');
}

function refreshChartDestination() {
  const port=selectedChartPort;
  if(!port)return;
  $('chartDestinationTitle').textContent=port.name;
  $('chartDestinationInfo').textContent=(port.mission?'Destination de mission':port.outpost?'Comptoir connu':'Port connu')
    +' · '+seaDistance(dist(W.ship,port));
  $('chartDestinationCourse').disabled=!!scene||servicePort()?.id===port.id;
  const busy=W.voyage.status==='underway';
  $('chartDestinationAdd').disabled=busy||servicePort()?.id===port.id;
  $('chartDestinationNote').textContent=busy?'Interrompez l’itinéraire pour modifier les escales.':'';
}

function syncMaritimeControls() {
  $('mapMissionLegend').hidden=!activeMaritimeMissions().length;
  $('openExpedition').hidden=!deckChartVisible();
  const resume=!!W.voyage.stops.length&&W.voyage.status!=='underway'&&!scene;
  $('mapVoyageResume').hidden=!resume;
  $('mapVoyageResume').textContent=W.voyage.status==='draft'?'Suivre l’itinéraire':'Reprendre l’itinéraire';
}

function updateMaritimeDialogs() {
  if($('missionsDialog').open)refreshMissionPanel();
  if($('expeditionDialog').open)renderExpedition();
  if($('chartDestinationDialog').open)refreshChartDestination();
}

$('playMissions').onclick=()=>showMissions();
for(const tab of $('missionTabs').querySelectorAll('button')) {
  tab.onclick=()=>{missionTab=tab.dataset.missionTab;refreshMissionPanel()};
}
$('openExpedition').onclick=openExpedition;
$('voyageSelect').onchange=renderExpedition;
$('voyageAdd').onclick=()=>voyageAddStop($('voyageSelect').value);
$('voyageStart').onclick=()=>{
  if(voyageStart())closeServices();
};
$('voyageStop').onclick=()=>{
  if(voyageInterrupt('stopped')){save(false);render();}
};
$('mapVoyageResume').onclick=()=>voyageStart();
$('chartDestinationCourse').onclick=()=>{
  if(selectedChartPort&&setCourse(selectedChartPort))closeServices();
};
$('chartDestinationAdd').onclick=()=>{
  if(selectedChartPort&&voyageAddStop(selectedChartPort.id,{next:true}))openExpedition();
};
