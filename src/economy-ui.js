function recordMarketObservation(port) {
  const goods=Object.fromEntries(GOODS.map(good=>[good,{
    stock:port.stock[good],buy:price(port,good,'buy'),sell:price(port,good,'sell')
  }]));
  W.economy.observations[port.id]={t:W.time,goods};
}

function observedQuote(port,good) {
  const observation=W.economy.observations[port.id], quote=observation?.goods?.[good];
  if(!Number.isFinite(observation?.t)||![quote?.stock,quote?.buy,quote?.sell].every(Number.isFinite))return null;
  return {t:observation.t,...quote};
}

function maritimeTraffic() {
  return [...W.npcs,...regionalMerchants()];
}

function merchantSourceLabel(id,unknown='Provenance non cartographiée') {
  if(id && (id==='p0'||W.seen[id]))return island(id)?.name||'Port connu';
  return unknown;
}

function renderTradeTraffic() {
  $('traffic').innerHTML=maritimeTraffic().map(ship=>{
    const legacy=typeof ship.id==='number', visible=legacy||dist(ship,W.ship)<=vision();
    const destination=id=>legacy?(island(id)?.name||'Port du pacte'):merchantSourceLabel(id,'Comptoir non cartographié');
    const cargo=visible?(ship.goods?esc(ship.qty)+' '+esc(NAMES[ship.goods]):'Cale vide'):'Cargaison hors de portée';
    const route=ship.target?'→ '+destination(ship.target):'À '+destination(ship.at);
    return '<div class="row"><span>'+esc(ship.name)+'<br><small>'+cargo+'</small></span><small>'+
      esc(route)+'</small></div>';
  }).join('');
}

function renderMarketEconomy(port) {
  recordMarketObservation(port);
  const profile=marketProfile(port), body=$('marketEconomyBody');
  const needs=GOODS.filter(good=>good!==profile.production && port.stock[good]<profile.targets[good]);
  const incoming=[
    ...W.npcs.filter(ship=>ship.target===port.id && GOODS.includes(ship.goods) && Number.isSafeInteger(ship.qty) && ship.qty>0)
      .map(ship=>({ship,speed:CONFIG.npcSpeed})),
    ...regionalIncoming(port.id).map(ship=>({ship,speed:ECONOMY.merchantSpeed}))
  ].sort((a,b)=>dist(a.ship,port)/a.speed-dist(b.ship,port)/b.speed);
  const history=marketHistory(port.id).filter(event=>validMarketFlow(event)&&
    Number.isFinite(event.t)&&(event.kind==='delivery'||event.kind==='merchant'&&event.direction==='in')).slice(0,4);
  const production=profile.production;
  body.innerHTML=`
    <div><h3>Production</h3><p>${esc(NAMES[production]||'—')} · +${profile.output} / ${ECONOMY.interval} h<br>
      <small>Cible de production · ${profile.targets[production]} u</small></p></div>
    <div><h3>Besoins</h3><p>${needs.length?needs.map(good=>
      esc(NAMES[good])+' · '+port.stock[good]+'/'+profile.targets[good]+' en stock').join('<br>')
      :'Stocks d’importation au niveau attendu.'}</p></div>
    <div><h3>Arrivages</h3>${incoming.length?'<ul>'+incoming.slice(0,4).map(({ship,speed})=>
      '<li>'+esc(ship.name)+' · '+ship.qty+' '+esc(NAMES[ship.goods].toLowerCase())+
      ' · '+seaDuration(dist(ship,port)/speed)+'<small>'+esc(merchantSourceLabel(ship.origin||ship.fromId))+'</small></li>'
    ).join('')+'</ul>':'<p>Aucun navire chargé en approche.</p>'}
    ${history.length?'<h4>Dernières livraisons</h4><ul>'+history.map(event=>
      '<li>'+esc(event.shipName||event.missionTitle||'Livraison')+' · '+event.qty+' '+
      esc(NAMES[event.good].toLowerCase())+'<small>'+timeInLog(event.t)+'</small></li>'
    ).join('')+'</ul>':''}</div>`;
}

function bestObservedTrade(observed) {
  const destinations=[...observed].sort((a,b)=>b.quote.sell-a.quote.sell).slice(0,2);
  let best=null;
  for(const source of observed) {
    if(source.quote.stock<5)continue;
    const destination=destinations.find(entry=>entry.port.id!==source.port.id);
    if(!destination)continue;
    const margin=destination.quote.sell-source.quote.buy;
    if(margin>0&&(!best||margin>best.margin))best={source,destination,margin};
  }
  return best;
}

function renderTradeBook() {
  const good=$('tradeGood').value;
  const scroll=$('tradeBookDialog').scrollTop;
  const ports=knownPorts();
  const quotes=ports.map(port=>({port,quote:observedQuote(port,good)}));
  const observed=quotes.filter(entry=>entry.quote);
  $('tradeBookRows').innerHTML=quotes.map(({port,quote})=>`
    <li data-trade-port="${esc(port.id)}">
      <div class="trade-market-title"><b>${esc(port.name)}</b><small>Production · ${esc(NAMES[marketProfile(port).production]||'—')}</small></div>
      ${quote?`<div class="trade-quote"><span><small>Achat</small><b data-trade-price="buy">${quote.buy} PO</b></span>
        <span><small>Vente</small><b data-trade-price="sell">${quote.sell} PO</b></span>
        <span><small>Stock</small><b>${quote.stock} u</b></span></div>
        <small class="trade-observation-date" data-observed-at="${quote.t}">Relevé ${timeInLog(quote.t)}</small>`
        :'<small class="trade-observation-date">Ouvrez le marché local pour relever ses prix.</small>'}
    </li>`).join('');
  const best=bestObservedTrade(observed);
  const summary=$('tradeBookOpportunity');
  summary.textContent=best
    ? 'Écart brut relevé · '+best.source.port.name+' → '+best.destination.port.name+' · +'+best.margin+' PO/u'
    : observed.length<2?'Relevez deux marchés pour comparer les prix.':'Aucun écart positif sur les relevés de cette marchandise.';
  $('tradeBookBack').hidden=!servicePort();
  $('tradeBookDialog').scrollTop=scroll;
}

function openTradeBook() {
  renderTradeBook();
  showGameDialog('tradeBookDialog');
}

$('openTradeBook').onclick=openTradeBook;
$('marketTradeBook').onclick=openTradeBook;
$('tradeGood').onchange=renderTradeBook;
$('tradeBookBack').onclick=()=>{
  closeServices();
  visitService('market');
};
