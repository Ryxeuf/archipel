import argparse
import json
from pathlib import Path
import subprocess
import tempfile

from chromium_driver import Chromium
from test_expedition import QUALIFIED_CAPTAIN, ROOT, SCREENSHOTS, close_dialog, open_service, select


def report(message):
    print(f'OK · {message}', flush=True)


def migrate_archipel_08(browser, game, scratch):
    previous_game = scratch / 'archipel-0.8.html'
    previous_game.write_bytes(subprocess.check_output(['git', 'show', 'v0.8:index.html'], cwd=ROOT))
    browser.go(previous_game)
    previous = browser.check("""paused=true;
      if(CONFIG.version!=='0.8')return false;
      W.time=39; W.ship.gold=224; W.ship.hp=83; W.ship.foodHours=18;
      W.ship.inv={wood:25,food:21,iron:2}; W.ship.upgrades.cargo=1;
      changeFitting('aft','reserve'); W.ship.deckPosition={x:4,y:3};
      const sailor=makeSailor('camille','camille');sailor.role='fishing';sailor.work=4;sailor.wageHours=8;
      W.ship.sailors=[sailor]; syncCrew();
      W.quest=1; W.contracts.active={origin:'p0',destination:'p1',good:'food',qty:5,reward:50};
      W.seen.p1=true; W.cartography.purchased.p1=true; localGrid(island('i0'))[2].qty=0;
      island('p0').stock.wood=16;
      acceptMaritimeMission(MARITIME_MISSION_ID);
      const mission=maritimeMission(MARITIME_MISSION_ID), port=missionDestination(mission);
      voyageAddStop(port.id); voyageStart();advanceNavigation(5);reveal();
      save(false);return JSON.parse(localStorage.getItem(KEY));""")
    assert 'economy' not in previous and previous['voyage']['status'] == 'underway', previous['voyage']
    fixture = scratch / 'archipel-0.8.json'
    fixture.write_text(json.dumps(previous, ensure_ascii=False))
    browser.go(game)
    version, banner = browser.js('return [CONFIG.version, document.title]')
    assert tuple(map(int, version.split('.'))) >= (0, 9) and banner.endswith(f'— {version}'), banner
    browser.check("""paused=true;
      localStorage.removeItem(KEY);
      localStorage.setItem('archipel-mvp-v3', arguments[0]);
      window.addEventListener('beforeunload',event=>event.stopImmediatePropagation(),true);
      return LEGACY_KEYS.includes('archipel-mvp-v3')&&KEY!=='archipel-mvp-v3'&&!localStorage.getItem(KEY);""", fixture.read_text())
    browser.go(game)
    browser.check("""paused=true;
      const legacy=arguments[0], oldShip=legacy.ship, mission=maritimeMission(MARITIME_MISSION_ID);
      const oldMission=legacy.missions.find(item=>item.id===mission.id);
      return !!W.economy && !!localStorage.getItem(KEY) && W.seed===legacy.seed && W.time===legacy.time
        && dist(W.ship,oldShip)<5 && W.ship.gold===oldShip.gold && W.ship.hp===oldShip.hp
        && W.ship.foodHours===oldShip.foodHours && GOODS.every(good=>W.ship.inv[good]===oldShip.inv[good])
        && W.ship.upgrades.cargo===oldShip.upgrades.cargo && deckFitting('aft')==='reserve'
        && W.ship.sailors[0].id==='camille' && W.ship.sailors[0].role==='fishing'
        && W.ship.sailors[0].work===4 && W.ship.sailors[0].wageHours===8 && W.quest===1
        && W.contracts.active.destination==='p1' && W.cartography.purchased.p1 && W.local.i0[2].qty===0
        && island('p0').stock.wood===16 && W.voyage.status==='underway'
        && W.voyage.stops.join()===legacy.voyage.stops.join() && W.ship.target.route===true
        && W.ship.target.portId===oldShip.target.portId && mission.destination.id===oldMission.destination.id
        && mission.status===oldMission.status && !W.seen[mission.destination.id];""", previous)
    browser.click('#playMenu')
    browser.open_file('#importSave', fixture)
    browser.wait("return $('saveTransferStatus').textContent.includes('importée')")
    browser.check("return W.ship.target?.route && W.voyage.status==='underway' && !!W.economy")
    close_dialog(browser, 'gameMenuDialog')
    report(f'Migration locale v0.8 → v{version} et import JSON avec trajet actif, mission, équipage, aménagement et stock')


def deterministic_profiles(browser):
    results = browser.check("""const seeds=['premiers-vents','îles-du-sud','contre-courant'], results=[];
      const order=[];
      for(let x=-5;x<=5;x++)for(let y=-5;y<=5;y++)order.push([x,y]);
      function sample(seed,sectors) {
        init(seed);paused=true;
        const initialSeen=Object.keys(W.seen).sort().join(), initialCells=Object.keys(W.cells).sort().join();
        for(const [x,y] of sectors)generate(x,y);
        normalizeEconomy();
        const outposts=ports().filter(port=>port.outpost).sort((a,b)=>a.id.localeCompare(b.id));
        if(!outposts.length||outposts.some(port=>W.seen[port.id]||activateRegionalTrade(port)))return null;
        const profiles=outposts.map(port=>{
          const profile=marketProfile(port);
          return [port.id,profile.production,...GOODS.map(good=>profile.targets[good]),profile.output,...GOODS.map(good=>profile.demand[good]||0)];
        });
        if(Object.keys(W.seen).sort().join()!==initialSeen||Object.keys(W.cells).sort().join()!==initialCells
          ||regionalMerchants().length||outposts.some(port=>W.economy.observations[port.id]))return null;
        return profiles;
      }
      for(const seed of seeds){
        const forward=sample(seed,order), reverse=sample(seed,[...order].reverse());
        if(!forward||JSON.stringify(forward)!==JSON.stringify(reverse))return false;
        if(!forward.every(values=>GOODS.includes(values[1])&&values.slice(2).every(Number.isFinite)))return false;
        results.push({seed, examples:forward.length, signature:JSON.stringify(forward)});
      }
      return results;""")
    assert len({result['signature'] for result in results}) == len(results), results
    report('Profils stables pour 3 graines et deux ordres de génération, sans marchand ni relevé pour les comptoirs inconnus')


def production_and_market_trade(browser):
    browser.check("""init('premiers-vents');paused=true;
      for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++)generate(x,y);
      const port=ports().find(port=>port.outpost), profile=marketProfile(port), good=profile.production;
      const imports=GOODS.filter(item=>item!==good);
      port.stock[good]=0;
      for(const item of imports)port.stock[item]=profile.targets[item]+20;
      const original={...port.stock};updatePortStocks(port);
      if(port.stock[good]<=original[good]||!imports.every(item=>port.stock[item]<original[item]))return false;
      const scarce=imports[0];port.stock[scarce]=0;
      const expensive=price(port,scarce,'buy');port.stock[scarce]=profile.targets[scarce]+20;
      return expensive>price(port,scarce,'buy');""")
    report('La production crée la spécialité, les importations sont consommées et un stock rare renchérit le prix')
    browser.js("init('premiers-vents');paused=true;render()")
    open_service(browser, 'market', 'marketDialog')
    before = browser.check("""const port=servicePort();return {stock:port.stock.food, food:W.ship.inv.food,
      gold:W.ship.gold, cost:5*price(port,'food','buy')};""")
    browser.click('[data-trade=foodbuy]')
    browser.check("""const old=arguments[0], port=servicePort(), events=marketHistory(port.id);
      return port.stock.food===old.stock-5&&W.ship.inv.food===old.food+5&&W.ship.gold===old.gold-old.cost
        && events.some(event=>event.kind==='buy'&&event.good==='food'&&event.qty===5)
        && W.economy.observations[port.id].goods.food.stock===port.stock.food;""", before)
    revenue = browser.js("return 5*price(servicePort(),'food','sell')")
    browser.click('[data-trade=foodsell]')
    browser.check("""const old=arguments[0], port=servicePort(), events=marketHistory(port.id);
      return port.stock.food===old.stock&&W.ship.inv.food===old.food
        && W.ship.gold===old.gold-old.cost+arguments[1]
        && events.some(event=>event.kind==='sell'&&event.good==='food'&&event.qty===5)
        && W.economy.observations[port.id].goods.food.stock===port.stock.food;""", before, revenue)
    close_dialog(browser, 'marketDialog')
    report('Achats et ventes du joueur conservés avec mouvements de cale, du stock, de l’or et du registre')


def open_trade_book(browser):
    if not browser.js("return $('openTradeBook').checkVisibility()"):
        browser.click('#playPorts')
    browser.click('#openTradeBook')
    browser.wait("return $('tradeBookDialog').open")


def check_market_panel(browser):
    browser.check("""const panel=$('marketEconomy'), market=$('market');
      return !!panel&&['Production','Besoins','Arrivages'].every(label=>panel.textContent.includes(label))
        && market.querySelector('tbody').rows.length===GOODS.length
        && Array.from(market.querySelector('tbody').rows).every(row=>row.querySelectorAll('[data-trade]').length===2);""")


def observation(browser, port_id):
    return browser.check("""const entry=W.economy.observations[arguments[0]];
      if(!entry||!Number.isFinite(entry.t))return false;
      const good=$('tradeGood').value;
      const card=[...$('tradeBookRows').querySelectorAll('[data-trade-port]')].find(row=>row.dataset.tradePort===arguments[0]);
      if(!card||!card.querySelector('.trade-observation-date')?.textContent.trim())return false;
      const read=side=>parseInt(card.querySelector('[data-trade-price='+side+']').textContent,10);
      return read('buy')===entry.goods[good].buy && read('sell')===entry.goods[good].sell && entry;""", port_id)


def pause_world(browser):
    browser.js('paused=true;render()')


def save_and_reload(browser, game):
    browser.click('#playMenu')
    browser.click('#playSave')
    browser.check("return $('playSaveStatus').textContent.includes('sauvegardée')")
    browser.go(game)
    pause_world(browser)


def discover_regional_port(browser):
    browser.js(f"init('premiers-vents');paused=true;{QUALIFIED_CAPTAIN}acceptMaritimeMission(MARITIME_MISSION_ID)")
    remote = browser.check("""const mission=maritimeMission(MARITIME_MISSION_ID), port=island(mission.destination.id);
      return port?.outpost&&!W.seen[port.id]&&!regionalMerchants().length&&port;""")
    open_trade_book(browser)
    browser.check("""return !W.economy.observations[arguments[0]]
      && ![...$('tradeBookRows').querySelectorAll('[data-trade-port]')].some(card=>card.dataset.tradePort===arguments[0]);""", remote['id'])
    close_dialog(browser, 'tradeBookDialog')
    open_service(browser, 'market', 'marketDialog')
    check_market_panel(browser)
    browser.click('#marketTradeBook')
    browser.wait("return $('tradeBookDialog').open")
    observation(browser, 'p0')
    close_dialog(browser, 'tradeBookDialog')
    if browser.js("return $('marketDialog').open"):
        close_dialog(browser, 'marketDialog')
    report('Carnet accessible depuis Ports et Marché, cotation datée à Port-Libre et aucune donnée pour le repère non visité')

    return browser.check("""const remote=island(arguments[0]), start={x:W.ship.x,y:W.ship.y};
      const startDistance=dist(start,remote), seen=Object.keys(W.seen);
      if(!setCourse(remote))return false;
      let steps=0;
      while(!W.seen[remote.id]&&W.ship.target&&steps<2400) {
        advanceNavigation(.25);steps++;reveal();
      }
      if(!W.seen[remote.id]||!W.cartography.surveyed[remote.id]||!regionalMerchants().length
        ||W.economy.observations[remote.id]||dist(start,W.ship)<startDistance-vision()-1)return false;
      const count=regionalMerchants().length;
      const hiddenPeers=regionalMerchants().filter(ship=>ship.ends.includes(remote.id)).flatMap(ship=>ship.ends)
        .filter(id=>id!==remote.id&&!W.seen[id]);
      reveal();activateRegionalTrade(remote);normalizeEconomy();
      if(regionalMerchants().length!==count||Object.keys(W.seen).length<=seen.length||!hiddenPeers.length
        ||hiddenPeers.some(id=>W.seen[id]||W.economy.observations[id]||chartPoints().some(port=>port.id===id)))return false;
      while(W.ship.target&&steps<2400) {advanceNavigation(.25);steps++;}
      if(docked()?.id!==remote.id)return false;
      render();return {id:remote.id, name:remote.name, steps, regionalMerchants:count};""", remote['id'])


def capture_market_observation(browser, port_id):
    open_service(browser, 'market', 'marketDialog')
    check_market_panel(browser)
    browser.click('#marketTradeBook')
    browser.wait("return $('tradeBookDialog').open")
    observed = observation(browser, port_id)
    browser.check("""const p=island(arguments[0]), observed=arguments[1];
      return observed.t===W.time && GOODS.every(good=>observed.goods[good].stock===p.stock[good]
        && observed.goods[good].buy===price(p,good,'buy') && observed.goods[good].sell===price(p,good,'sell'));""", port_id, observed)
    close_dialog(browser, 'tradeBookDialog')
    if browser.js("return $('marketDialog').open"):
        close_dialog(browser, 'marketDialog')
    return observed


def start_regional_shipment(browser, remote_id):
    loaded = browser.check("""const remote=island(arguments[0]), player={x:W.ship.x,y:W.ship.y};
      setCourse({x:player.x-100,y:player.y});
      while(W.ship.target)advanceNavigation(.25);
      if(docked()||dist(W.ship,remote)<50)return false;
      for(let hours=0;hours<200;hours++) {
        advanceNavigation(CONFIG.tickMs/1000);
        W.time++;
        if(W.time%ECONOMY.interval===0)ports().forEach(updatePortStocks);
        const stocks=Object.fromEntries(ports().map(port=>[port.id,{...port.stock}]));
        const marketShips=regionalMerchants().filter(ship=>ship.ends.includes(remote.id));
        const gold=Object.fromEntries(marketShips.filter(ship=>!ship.target).map(ship=>[ship.id,ship.gold]));
        regionalEconomyTick();
        const ship=marketShips.find(ship=>ship.target&&ship.goods&&ship.qty>0&&Object.hasOwn(gold,ship.id));
        if(!ship)continue;
        const from=island(ship.origin), to=island(ship.target);
        if(!from||!to||from.id===to.id||ship.at||![from.id,to.id].includes(remote.id)
          ||ship.gold>=gold[ship.id]||dist(ship,from)>.001||stocks[from.id][ship.goods]-from.stock[ship.goods]!==ship.qty
          ||stocks[to.id][ship.goods]!==to.stock[ship.goods])return false;
        const purchase=marketHistory(from.id).find(entry=>entry.merchantId===ship.id&&entry.direction==='out');
        const unitPrice=price({...from,stock:stocks[from.id]},ship.goods,'buy');
        if(!purchase||purchase.good!==ship.goods||purchase.qty!==ship.qty||purchase.value!==unitPrice*ship.qty
          ||gold[ship.id]-ship.gold!==purchase.value||!regionalIncoming(to.id).some(incoming=>incoming.id===ship.id))return false;
        const details={id:ship.id, name:ship.name, from:from.id, to:to.id, x:ship.x,y:ship.y,
          good:ship.goods, quantity:ship.qty, destinationStock:to.stock[ship.goods], gold:ship.gold};
        advanceNavigation(2);
        return Math.abs(dist(ship,details)-2*ECONOMY.merchantSpeed)<.001
          && dist(ship,to)>.001 && to.stock[ship.goods]===details.destinationStock && details;
      }
      return false;""", remote_id)
    cargo_name = browser.js("return NAMES[arguments[0]].toLowerCase()", loaded["good"])
    report(f"Achat autonome de {loaded['quantity']} {cargo_name} par {loaded['name']}, avec débit du stock source")
    return loaded


def persist_and_deliver(browser, game, shipment):
    transit = browser.check("""const ship=regionalMerchants().find(ship=>ship.id===arguments[0]);
      return ship?.target&&{x:ship.x,y:ship.y,time:W.time};""", shipment['id'])
    save_and_reload(browser, game)
    browser.check("""const shipment=arguments[0], saved=arguments[1], ship=regionalMerchants().find(ship=>ship.id===shipment.id);
      return ship?.origin===shipment.from&&ship.target===shipment.to&&ship.goods===shipment.good&&ship.qty===shipment.quantity
        && ship.gold===shipment.gold&&dist(ship,saved)<5&&W.time===saved.time
        && island(shipment.to).stock[shipment.good]===shipment.destinationStock;""", shipment, transit)
    report('Sauvegarde manuelle et rechargement du marchand en transit, avec sa cargaison, son cap et sa position')

    arrived = browser.check("""const shipment=arguments[0], to=island(shipment.to);
      const ship=regionalMerchants().find(ship=>ship.id===shipment.id), start={x:ship.x,y:ship.y};
      const expectedRevenue=price(to,shipment.good,'sell')*shipment.quantity;
      let seconds=0;
      while(ship.target&&dist(ship,to)>.001&&seconds<12000) {
        advanceNavigation(2);seconds+=2;
      }
      if(dist(ship,start)<20||dist(ship,to)>.01)return false;
      regionalEconomyTick();
      const flows=marketHistory(to.id).filter(entry=>entry.merchantId===ship.id&&entry.direction==='in');
      if(ship.target||ship.goods||ship.qty||ship.at!==to.id||to.stock[shipment.good]!==shipment.destinationStock+shipment.quantity
        ||flows.length!==1||flows[0].qty!==shipment.quantity||flows[0].good!==shipment.good
        ||flows[0].value!==expectedRevenue||ship.gold!==shipment.gold+expectedRevenue)return false;
      W.time++;regionalEconomyTick();
      const count=marketHistory(to.id).filter(entry=>entry.merchantId===ship.id&&entry.direction==='in').length;
      return count===1&&{x:to.x,y:to.y,seconds,stock:to.stock[shipment.good],receipt:flows[0]};""", shipment)
    save_and_reload(browser, game)
    browser.check("""const [shipment, arrived]=arguments, port=island(shipment.to);
      const matching=marketHistory(port.id).filter(entry=>entry.merchantId===shipment.id&&entry.direction==='in');
      return port.stock[shipment.good]===arrived.stock&&matching.length===1
        && matching[0].qty===arrived.receipt.qty&&matching[0].t===arrived.receipt.t;""", shipment, arrived)
    report(f"Arrivée au vrai quai après {arrived['seconds']} s simulées et transfert au stock enregistré une seule fois après rechargement")
    return arrived


def check_stale_observation(browser, remote, previous):
    open_trade_book(browser)
    stale = observation(browser, remote['id'])
    assert stale == previous, (stale, previous)
    browser.check("""return [...$('tradeBookRows').querySelectorAll('[data-trade-port]')].every(card=>
      W.economy.observations[card.dataset.tradePort]||!card.querySelector('[data-trade-price]'));""")
    browser.check("""const entry=arguments[1], remote=island(arguments[0]);
      return W.time>entry.t && GOODS.some(good=>entry.goods[good].stock!==remote.stock[good]);""", remote['id'], previous)
    close_dialog(browser, 'tradeBookDialog')
    report('Le carnet conserve la date, les quantités et les prix relevés à l’escale malgré les échanges ultérieurs hors de vue')


def sail_to(browser, port_id):
    browser.check("""const port=island(arguments[0]);
      if(!port)return false;
      let steps=0;
      while(dist(W.ship,port)>.001 && steps<2400){
        if(!W.ship.target){
          const fraction=Math.min(1,230/dist(W.ship,port));
          const point=W.seen[port.id]?port:{x:W.ship.x+(port.x-W.ship.x)*fraction,y:W.ship.y+(port.y-W.ship.y)*fraction};
          if(!setCourse(point))return false;
        }
        advanceNavigation(.25);steps++;reveal();
      }
      render();return docked()?.id===port.id;""", port_id)


def market_receipt_and_screenshots(browser, shipment, remote, before, screenshots):
    home = browser.js("return W.economy.observations.p0")
    sail_to(browser, remote['id'])
    renewed = capture_market_observation(browser, remote['id'])
    assert renewed['t'] > before['t'] and renewed['goods'] != before['goods'], (before, renewed)
    assert browser.js("return W.economy.observations.p0") == home
    report('Retour à quai et ouverture du marché actualisant la cotation sans modifier les observations des autres ports')

    # Collect a real producer quote before comparing iron prices on the new chart.
    sail_to(browser, 'p2')
    capture_market_observation(browser, 'p2')
    sail_to(browser, shipment['to'])
    open_service(browser, 'market', 'marketDialog')
    check_market_panel(browser)
    browser.check("""const panel=$('marketEconomy'), shipment=arguments[0];
      return marketHistory(shipment.to).some(entry=>entry.merchantId===shipment.id&&entry.direction==='in')
        && panel.textContent.includes('Dernières livraisons')
        && panel.textContent.includes(shipment.name+' · '+shipment.quantity+' '+NAMES[shipment.good].toLowerCase());""", shipment)
    if screenshots:
        SCREENSHOTS.mkdir(parents=True, exist_ok=True)
        browser.js("const panel=$('marketEconomy');if(panel.tagName==='DETAILS')panel.open=true;$('marketDialog').scrollTop=0")
        browser.image(SCREENSHOTS / 'economy-desktop.png')

    browser.cdp('Emulation.setDeviceMetricsOverride', width=390, height=844, deviceScaleFactor=2, mobile=True)
    browser.cdp('Emulation.setTouchEmulationEnabled', enabled=True, maxTouchPoints=1)
    browser.check("""const bounds=$('marketDialog').getBoundingClientRect();
      return innerWidth===390 && bounds.left>=0 && bounds.right<=innerWidth && $('marketTradeBook').checkVisibility();""")
    browser.click('#marketTradeBook')
    browser.wait("return $('tradeBookDialog').open")
    browser.check("""const dialog=$('tradeBookDialog'), bounds=dialog.getBoundingClientRect();
      return bounds.left>=0&&bounds.right<=innerWidth&&dialog.scrollWidth<=dialog.clientWidth+1&&$('tradeGood').checkVisibility();""")
    select(browser, '#tradeGood', 'iron')
    observation(browser, shipment['to'])
    quotes = browser.check("""return Array.from($('tradeBookRows').querySelectorAll('[data-trade-port]'))
      .map(row=>{const port=island(row.dataset.tradePort), quote=W.economy.observations[port.id]?.goods.iron;
        return quote&&{id:port.id,name:port.name,...quote};}).filter(Boolean);""")
    opportunities = ((destination['sell'] - source['buy'], source['name'], destination['name'])
                     for source in quotes if source['stock'] >= 5
                     for destination in quotes if destination['id'] != source['id'])
    margin, source, destination = max(opportunities, key=lambda route: route[0])
    assert margin > 0, quotes
    browser.check("return $('tradeBookOpportunity').textContent.includes(arguments[0])", f'{source} → {destination} · +{margin} PO/u')
    if screenshots:
        browser.js("$('tradeBookDialog').scrollTop=0")
        browser.image(SCREENSHOTS / 'economy-mobile.png')
    browser.cdp('Emulation.clearDeviceMetricsOverride')
    browser.cdp('Emulation.setTouchEmulationEnabled', enabled=False)
    close_dialog(browser, 'tradeBookDialog')
    report('Marché et carnet utilisables en émulation tactile à 390 × 844')


def import_integrity_and_fog(browser, game):
    browser.js("init('premiers-vents');paused=true; acceptMaritimeMission(MARITIME_MISSION_ID)")
    unknown = browser.check("""const mission=maritimeMission(MARITIME_MISSION_ID);
      const port=island(mission.destination.id);
      // A fixture of a discovered home with a regional lane into unsurveyed waters.
      W.seen[port.id]=true;activateRegionalTrade(port);
      const names=[];
      for(let hour=0;hour<80&&!names.length;hour++) {
        tick();
        for(const ship of regionalMerchants()) {
          const id=ship.target||ship.at;
          if(id&&!W.seen[id])names.push(island(id).name);
        }
      }
      if(!names.length)return false;
      W.economy.ledger.p0=[
        {kind:'merchant',direction:'in',good:'wood',qty:'quantité invalide',t:0},
        {kind:'delivery',good:'wood',qty:5,t:0}
      ];
      W.economy.observations.p0={t:0,goods:{wood:{buy:'prix invalide',sell:1,stock:5}}};
      save(false);
      return names;""")
    browser.go(game)
    pause_world(browser)
    browser.check("""return marketHistory('p0').length===1 && marketHistory('p0')[0].qty===5 &&
      !W.economy.observations.p0 && regionalMerchants().length>0""")
    report('Une sauvegarde chargée conserve les livraisons valides et écarte les données de marché mal formées')
    browser.click('#playMenu')
    browser.click('#enterLab')
    browser.check("""return !$('labMain').classList.contains('hide') && arguments[0].every(name=>
      !$('traffic').textContent.includes(name))&& $('traffic').textContent.includes('Comptoir non cartographié');""", unknown)
    browser.click('#leaveLab')
    report('Le suivi des marchands masque les noms des comptoirs non cartographiés jusque dans le laboratoire')


def main():
    parser = argparse.ArgumentParser(description='Vérifie l’économie d’Archipel v0.9 dans Chromium.')
    parser.add_argument('--game', type=Path, default=ROOT / 'index.html')
    parser.add_argument('--screenshots', action='store_true', help='Recrée les captures du marché et du carnet.')
    options = parser.parse_args()
    game = options.game.resolve()
    with tempfile.TemporaryDirectory() as scratch, Chromium() as browser:
        migrate_archipel_08(browser, game, Path(scratch))
        deterministic_profiles(browser)
        production_and_market_trade(browser)
        remote = discover_regional_port(browser)
        report(f"Découverte effective du comptoir {remote['name']} par le navire et activation sans doublon")
        previous = capture_market_observation(browser, remote['id'])
        shipment = start_regional_shipment(browser, remote['id'])
        persist_and_deliver(browser, game, shipment)
        check_stale_observation(browser, remote, previous)
        market_receipt_and_screenshots(browser, shipment, remote, previous, options.screenshots)
        import_integrity_and_fog(browser, game)
        errors = browser.severe_errors()
        assert not errors, errors
        browser.check("return !performance.getEntriesByType('resource').some(entry=>/^https?:/.test(entry.name))")
        report('Aucune erreur JavaScript ni ressource HTTP(S) chargée')


if __name__ == '__main__':
    main()
