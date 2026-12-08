let hullCards, craftingControls;

function constructionElement(tag,className='',text='') {
  const element=document.createElement(tag);
  if(className)element.className=className;
  if(text)element.textContent=text;
  return element;
}

function updateConstructionText(element,text) {
  if(element.textContent!==text)element.textContent=text;
}

function updateConstructionNote(element,text) {
  element.hidden=!text;
  updateConstructionText(element,text);
}

function constructionButton(label,action) {
  const button=constructionElement('button','',label);
  button.type='button';
  button.onclick=action;
  return button;
}

function updateConstructionFocus(focused,controls,fallback) {
  if(!controls.includes(focused)||(!focused.hidden&&!focused.disabled))return;
  const next=controls.find(control=>!control.hidden&&!control.disabled);
  (next||fallback).focus({preventScroll:true});
}

function displayHullAdjustment(number,unit) {
  if(!number)return 'standard';
  return (number>0?'+':'−')+Math.abs(number)+' '+unit;
}

function createHullCard(id,model) {
  const card=constructionElement('article','construction-model');
  const title=constructionElement('h3','',model.label);
  const effects=constructionElement('p','construction-effects');
  const cost=Object.entries(model.parts||{}).filter(([,quantity])=>quantity>0)
    .map(([part,quantity])=>quantity+' '+SHIP_PARTS[part].toLowerCase());
  if(model.gold)cost.push(model.gold+' PO');
  const materials=constructionElement('p','muted',cost.length?cost.join(' · ')+' · '+model.hours+' h':'');
  const status=constructionElement('p','construction-equipped');
  const feedback=constructionElement('p','muted construction-model-note');
  const build=constructionButton('Commander',()=>{if(!startConstruction(id))renderConstruction()});
  const install=constructionButton('Installer',()=>{if(!installHull(id))renderConstruction()});
  build.dataset.buildHull=id;
  install.dataset.installHull=id;
  build.setAttribute('aria-label','Commander · '+model.label);
  install.setAttribute('aria-label','Installer · '+model.label);
  card.append(title,effects,materials,status,build,install,feedback);
  return {id,card,effects,materials,status,feedback,build,install};
}

function renderConstructionOrder(order) {
  $('constructionOrder').hidden=!order;
  const cancel=$('cancelConstruction');
  cancel.hidden=!order;
  if(!order)return;
  const model=SHIP_HULLS[order.hullId];
  const port=island(order.portId)?.name||'Chantier de la commande';
  const here=servicePort()?.id===order.portId;
  const activity=!here?'En attente à '+port:paused?'En pause à '+port:'En cours à '+port;
  updateConstructionText($('constructionOrderTitle'),'Commande · '+model.label);
  updateConstructionText($('constructionOrderStatus'),order.hours+' / '+model.hours+' h · '+activity);
  const progress=$('constructionOrderProgress');
  progress.max=model.hours;
  progress.value=order.hours;

  const decision=cancelConstructionDecision();
  cancel.disabled=!decision.allowed;
  updateConstructionNote($('constructionCancelNote'),decision.allowed?'Les pièces et les PO seront remboursés.':decision.message);
}

function renderConstruction() {
  const ship=W.ship, state=ship.construction, focused=document.activeElement;
  if(!hullCards) {
    hullCards=Object.entries(SHIP_HULLS).map(([id,model])=>createHullCard(id,model));
    $('constructionModels').replaceChildren(...hullCards.map(row=>row.card));
  }
  updateConstructionText($('constructionShipHull'),'Coque installée · '+hullModel(ship).label);
  const stores=Object.entries(SHIP_PARTS).map(([id,label])=>label+' '+ship.inv[id]);
  updateConstructionText($('constructionStores'),
    ['Cale '+load()+' / '+capacity()+' u',...stores,ship.gold+' PO'].join(' · '));
  renderConstructionOrder(state.order);

  for(const row of hullCards) {
    const model=SHIP_HULLS[row.id];
    const base=model.cargo?' ('+displayHullAdjustment(model.cargo,'u')+')':'';
    const speed=Math.round((model.speedFactor-1)*100);
    updateConstructionText(row.effects,'Cale '+capacity(ship,row.id)+' u'+base+' · Vitesse '+displayHullAdjustment(speed,'%'));
    const mounted=state.hull===row.id, owned=state.owned.includes(row.id);
    const ordered=state.order?.hullId===row.id;
    row.materials.hidden=owned||!row.materials.textContent;
    updateConstructionNote(row.status,mounted?'Installée':owned?'Prête à monter':ordered?'Commande en cours':'');
    row.build.hidden=owned||ordered;
    row.install.hidden=!owned||mounted;
    const buildDecision=row.build.hidden?null:constructionDecision(row.id);
    const installDecision=row.install.hidden?null:installHullDecision(row.id);
    row.build.disabled=!buildDecision?.allowed;
    row.install.disabled=!installDecision?.allowed;
    const decision=buildDecision||installDecision;
    updateConstructionNote(row.feedback,decision&&!decision.allowed?decision.message:'');
  }
  $('constructionBack').hidden=!servicePort();
  if($('constructionDialog').open) {
    const controls=[$('cancelConstruction'),...hullCards.flatMap(row=>[row.install,row.build])];
    updateConstructionFocus(focused,controls,$('constructionClose'));
  }
}

function showConstruction() {
  renderConstruction();
  showGameDialog('constructionDialog');
}

function createCraftingControls() {
  const title=constructionElement('h3','','Fabrication de pièces');
  title.id='workshopCraftingTitle';
  title.tabIndex=-1;
  const hold=constructionElement('p','muted');
  const recipes=constructionElement('div','craft-recipes');
  const cards=Object.entries(CRAFT_RECIPES).map(([id,recipe])=>{
    const card=constructionElement('article','craft-recipe');
    const name=constructionElement('h4','',recipe.label);
    const cost=constructionElement('p','muted','Coût · '+recipe.quantity+' '+NAMES[recipe.good].toLowerCase());
    const stock=constructionElement('p','craft-stock');
    const feedback=constructionElement('p','muted craft-recipe-note');
    const button=constructionButton('Fabriquer',()=>{if(!craftPart(id))renderCrafting()});
    button.dataset.craftPart=id;
    button.setAttribute('aria-label','Fabriquer · '+recipe.label);
    const recycle=constructionButton('Recycler',()=>{if(!recyclePart(id))renderCrafting()});
    recycle.dataset.recyclePart=id;
    recycle.setAttribute('aria-label','Recycler · '+recipe.label+' · rend 1 '+NAMES[recipe.good].toLowerCase());
    const actions=constructionElement('div','toolbar');
    actions.append(button,recycle);
    card.append(name,cost,stock,actions,feedback);
    recipes.append(card);
    return {id,stock,feedback,button,recycle};
  });
  const panel=$('workshopCrafting');
  panel.setAttribute('aria-labelledby',title.id);
  panel.replaceChildren(title,hold,recipes);
  return {title,hold,cards};
}

function renderCrafting() {
  craftingControls??=createCraftingControls();
  const {title,hold,cards}=craftingControls, focused=document.activeElement;
  updateConstructionText(hold,'Cale '+load()+' / '+capacity()+' u');
  for(const row of cards) {
    const decision=craftDecision(row.id);
    updateConstructionText(row.stock,W.ship.inv[row.id]+' en cale');
    row.button.disabled=!decision.allowed;
    row.recycle.disabled=!recyclePartDecision(row.id).allowed;
    row.recycle.title='Rend 1 '+NAMES[CRAFT_RECIPES[row.id].good].toLowerCase();
    updateConstructionNote(row.feedback,decision.allowed?'':decision.message);
  }
  if($('workshopDialog').open)updateConstructionFocus(focused,cards.flatMap(row=>[row.button,row.recycle]),title);
}

$('openConstruction').onclick=showConstruction;
$('deckConstruction').onclick=showConstruction;
$('cancelConstruction').onclick=()=>{if(!cancelConstruction())renderConstruction()};
$('constructionBack').onclick=()=>openService('yardDialog');
