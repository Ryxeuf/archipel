import argparse
import json
from pathlib import Path
import subprocess
import tempfile

from chromium_driver import Chromium


ROOT = Path(__file__).resolve().parents[1]
SCREENSHOTS = ROOT / 'docs' / 'screenshots'
MISSION = 'maritimeMission(MARITIME_MISSION_ID)'
DESTINATION = f'missionDestination({MISSION})'
QUALIFIED_CAPTAIN = 'if(W.captain) W.captain.skills.navigation=60;'
CHART_TABLE_FIXTURE = "W.ship.deckPosition={...stations.chart.access};deckView='chart';"


def passed(number, name):
    print(f'{number:02} OK · {name}', flush=True)


def select(browser, selector, value):
    browser.check("""const field=document.querySelector(arguments[0]);
      if(!field||![...field.options].some(option=>option.value===arguments[1]))return false;
      field.value=arguments[1];field.dispatchEvent(new Event('change',{bubbles:true}));return true""", selector, value)


def chart(browser):
    browser.click('#playShip')
    browser.click('[data-station="chart"]')
    browser.wait("return chartMode==='global' && $('openExpedition').checkVisibility()")


def open_missions(browser):
    browser.click('#playMissions')
    browser.wait("return $('missionsDialog').open")


def close_dialog(browser, name):
    browser.click(f'[data-close="{name}"]')


def advance(browser, seconds=None):
    return browser.js("""const duration=arguments[0], hour=CONFIG.tickMs/1000, frame=.25;
      let seconds=0;
      window.testHourProgress??=0;
      while(W.ship.target && seconds<(duration??600)) {
        advanceNavigation(frame);
        seconds+=frame;
        window.testHourProgress+=frame;
        if(seconds%1===0)reveal();
        if(window.testHourProgress>=hour){window.testHourProgress-=hour;tick()}
      }
      render();
      return {seconds, port:docked()?.id, target:W.ship.target, x:W.ship.x, y:W.ship.y};""", seconds)


def open_service(browser, key, dialog):
    browser.click('#playServices')
    browser.click(f'[data-service="{key}"]')
    browser.wait("return $(arguments[0]).open", dialog)


def legacy_migration(browser, target, scratch):
    legacy = scratch / 'archipel-0.7.2.html'
    legacy.write_bytes(subprocess.check_output(['git', 'show', 'v0.7.2:index.html'], cwd=ROOT))
    browser.go(legacy)
    before = browser.check("""paused=true;
      if (CONFIG.version!=='0.7.2') return false;
      W.time=23; W.ship.gold=224; W.ship.hp=83; W.ship.foodHours=17;
      W.ship.inv={wood:14,food:19,iron:2}; W.ship.upgrades.cargo=1;
      changeFitting('aft','reserve'); W.ship.deckPosition={x:4,y:3};
      const sailor=makeSailor('camille','camille');sailor.role='navigation';sailor.work=4;sailor.wageHours=8;
      W.ship.sailors=[sailor]; syncCrew();
      W.quest=1; W.contracts.active={origin:'p0',destination:'p1',good:'food',qty:5,reward:50};
      W.seen.p1=true; W.cartography.purchased.p1=true; localGrid(island('i0'))[2].qty=0;
      island('p0').stock.wood=16;
      W.ship.target={x:island('p1').x,y:island('p1').y,portId:'p1'};
      save(false);return JSON.parse(localStorage.getItem(KEY));""")
    fixture = scratch / 'archipel-0.7.2.json'
    fixture.write_text(json.dumps(before, ensure_ascii=False))
    browser.go(target)
    version, banner = browser.js('return [CONFIG.version, document.title]')
    assert tuple(map(int, version.split('.'))) >= (0, 8) and banner.endswith(f'— {version}'), banner
    browser.check("""paused=true;
      localStorage.removeItem(KEY);
      localStorage.setItem('archipel-mvp-v2', arguments[0]);
      return !localStorage.getItem(KEY);""", fixture.read_text())
    # Leave the legacy storage slot as the only source available on the next load.
    browser.js("window.addEventListener('beforeunload',event=>event.stopImmediatePropagation(),true)")
    browser.go(target)
    browser.check(f"""paused=true;const original=arguments[0], savedShip=original.ship;
      return W.seed===original.seed && W.time===original.time && W.ship.gold===savedShip.gold
      && W.ship.hp===savedShip.hp && W.ship.foodHours===savedShip.foodHours
      && W.ship.inv.wood===savedShip.inv.wood && W.ship.inv.food===savedShip.inv.food
      && W.ship.inv.iron===savedShip.inv.iron && W.ship.upgrades.cargo===1
      && deckFitting('aft')==='reserve' && W.ship.sailors[0].id==='camille'
      && W.ship.sailors[0].role==='navigation' && W.ship.sailors[0].wageHours===8
      && W.ship.target?.portId==='p1' && dist(W.ship,savedShip)<4
      && W.quest===1 && W.contracts.active.destination==='p1' && W.seen.p1 && W.cartography.purchased.p1
      && W.local.i0[2].qty===0 && island('p0').stock.wood===16 && {MISSION}.status==='available'
      && W.voyage.status==='draft' && voyageStops().length===0;""", before)
    browser.click('#playMenu')
    browser.open_file('#importSave', fixture)
    browser.wait("return $('saveTransferStatus').textContent.includes('import')")
    browser.check("return W.ship.sailors[0].id==='camille' && W.ship.target?.portId==='p1'")
    close_dialog(browser, 'gameMenuDialog')
    passed(1, 'Migration locale et import JSON v0.7.2 (cap, coque, cale, or, équipage, aménagement, carte et contrat)')


def visibility_and_metrics(browser):
    browser.check(f"""init('premiers-vents'); paused=true; render();return servicePort().id==='p0' && {MISSION}.status==='available';""")
    open_missions(browser)
    browser.check(f"""return $('missionsDialog').textContent.toLowerCase().includes('bois')
      && !chartPoints().some(port=>port.id==={DESTINATION}.id&&port.mission);""")
    browser.check("""return !!document.querySelector('[data-mission-action="accept"]:enabled')""")
    passed(2, 'Offre de transport maritime disponible à Port-Libre')

    before = browser.js('return [W.ship.gold, {...W.ship.inv}]')
    browser.click('[data-mission-action="accept"]')
    browser.check(f"""return activeMaritimeMissions().some(m=>m.id===MARITIME_MISSION_ID)
      && ['accepted','in_progress'].includes({MISSION}.status) && W.ship.gold===arguments[0][0]
      && GOODS.every(good=>W.ship.inv[good]===arguments[0][1][good]);""", before)
    passed(3, 'Acceptation sans octroi de cargaison ni de récompense')
    destination = browser.check(f"""const m={MISSION}, p={DESTINATION};
      return p?.port && p.outpost && island(p.id)?.outpost && dist(island(p.id),p)===0 && dist(island('p0'),p)>SIZE
        && !W.cartography.surveyed[p.id] && [p.id,p.x,p.y,p.name];""")
    browser.check(f"""const expected=arguments[0]; init('premiers-vents');paused=true;
      for(let y=15;y>=-15;y--)for(let x=15;x>=-15;x--)generate(x,y);
      acceptMaritimeMission(MARITIME_MISSION_ID);
      const port={DESTINATION};
      return JSON.stringify([port.id,port.x,port.y,port.name])===JSON.stringify(expected);""", destination)
    passed(4, 'Même comptoir lointain pour la même graine malgré un ordre de génération différent')

    browser.js("init('premiers-vents'); acceptMaritimeMission(MARITIME_MISSION_ID)")
    assert browser.js("return !$('openExpedition').checkVisibility()")
    chart(browser)
    browser.check(f"""const p={DESTINATION}, view=mapView();
      return chartPoints().some(i=>i.id===p.id&&i.mission) && mapLabels.some(label=>label.island.id===p.id&&label.island.mission)
        && $('mapMissionLegend').checkVisibility() && !W.cartography.surveyed[p.id]
        && [view.X(p.x),view.Y(p.y)].every(n=>n>0) && view.X(p.x)<view.width && view.Y(p.y)<view.height;""")
    click_chart_place(browser, destination[0])
    browser.check("return $('chartDestinationDialog').open&&$('chartDestinationTitle').textContent===arguments[0]", destination[3])
    browser.key('\ue00c')
    browser.check("return !$('chartDestinationDialog').open")
    passed(5, 'Repère, fiche et légende visibles sur la carte globale avant la découverte naturelle')
    browser.click('#mapBackToDeck')
    browser.click('#leaveDeck')

    browser.check(f"""init('premiers-vents');paused=true;acceptMaritimeMission(MARITIME_MISSION_ID);
      {QUALIFIED_CAPTAIN} {CHART_TABLE_FIXTURE}
      const stop={DESTINATION}, a=forecastVoyage([stop]);
      const before=W.ship.inv.food; W.ship.inv.food=before+6;
      const b=forecastVoyage([stop]);
      return a.seconds>0&&a.distance>0&&a.legs.length===1&&a.foodUsed>=0&&a.dailyConsumption===1
        && b.autonomyHours-a.autonomyHours===6*CONFIG.foodPersonHours;""")
    passed(6, 'Autonomie et consommation prévues avec capitaine, trajet et vivres réels')

    browser.check(f"""const stop={DESTINATION};
      W.ship.inv={{wood:39,food:26,iron:0}};W.ship.gold=160;
      const base=forecastVoyage([stop]);
      if(canStow('food',5))return false;
      changeFitting('aft','reserve');
      if(deckFitting('aft')!=='reserve'||reserveUsed()!==12||!canStow('food',5))return false;
      trade('food','buy'); const extra=forecastVoyage([stop]);
      return W.ship.inv.food===31 && extra.autonomyHours-base.autonomyHours===5*CONFIG.foodPersonHours;""")
    passed(7, 'La réserve permet de charger cinq vivres de plus et prolonge l’autonomie prévue')

    browser.check(f"""const stop={DESTINATION}, sailor=makeSailor('navigatrice','navigatrice');
      W.ship.sailors=[sailor]; syncCrew(); const before=forecastVoyage([stop]);
      const speed=navigationSpeed();setRole(sailor.id,'navigation');const after=forecastVoyage([stop]);
      return after.distance===before.distance&&after.seconds<before.seconds&&navigationSpeed()>speed
        && after.dailyConsumption===2;""")
    passed(8, 'Affecter un navigateur réduit la durée prévue et augmente la vitesse réelle')

    browser.check(f"""const port={DESTINATION}, sailor=W.ship.sailors[0];
      W.ship.inv={{wood:4,food:18,iron:0}};
      const base=forecastVoyage([port]); setRole(sailor.id,'fishing');const fishing=forecastVoyage([port]);
      if(!(fishing.dailyFishing>0&&fishing.fishCaught>base.fishCaught))return false;
      voyageAddStop(port.id);voyageStart();paused=true;
      return W.ship.target?.portId===port.id;""")
    report = advance(browser)
    assert report['port'] == destination[0], report
    fished = browser.js('return {food:W.ship.inv.food, fished:W.ship.sailors[0].contribution.food, hours:W.time}')
    assert fished['fished'] > 0 and fished['food'] == 18 + fished['fished'] - fished['hours'] // 12, fished
    passed(9, 'Prévision de pêche et vivres réellement remontés par le marin en route')


def plan(browser):
    browser.click('#openExpedition')
    browser.wait("return $('expeditionDialog').open")


def add_stop(browser, stop):
    select(browser, '#voyageSelect', stop)
    browser.click('#voyageAdd')


def click_chart_place(browser, place):
    browser.check("""const port=island(arguments[0]), view=mapView(), bounds=map.getBoundingClientRect();
      const x=view.X(port.x), y=view.Y(port.y);
      if(x<0||x>=bounds.width||y<0||y>=bounds.height)return false;
      map.dispatchEvent(new MouseEvent('click',{clientX:bounds.left+x,clientY:bounds.top+y}));
      return true;""", place)


def discover_boisvert(browser):
    if browser.js('return W.seen.p1'):
        return
    click_chart_place(browser, 'p1')
    browser.js('paused=true')
    advance(browser, 2.5)
    browser.check('return W.seen.p1 && W.cartography.surveyed.p1')
    browser.click('#mapHome')
    assert advance(browser)['port'] == 'p0'
    browser.js('paused=false;render()')


def itinerary_and_delivery(browser, target, screenshots):
    browser.js(f"init('premiers-vents');window.testHourProgress=0;{QUALIFIED_CAPTAIN}")
    open_missions(browser)
    browser.click('[data-mission-action="accept"]')
    destination = browser.check(f'return {DESTINATION}.id')
    close_dialog(browser, 'missionsDialog')
    discover_boisvert(browser)
    chart(browser)
    plan(browser)
    add_stop(browser, 'p1')
    add_stop(browser, destination)
    browser.check("""return voyageStops().map(stop=>stop.id||stop).join()===['p1',arguments[0]].join();""", destination)
    browser.click('[data-leg-control="1:Monter"]')
    browser.check("return voyageStops().map(stop=>stop.id).join()===[arguments[0],'p1'].join()", destination)
    browser.click('[data-leg-control="0:Retirer"]')
    browser.check("return voyageStops().map(stop=>stop.id).join()==='p1'")
    add_stop(browser, destination)
    browser.check("""const route=forecastVoyage(voyageStops());
      return route.legs.length===2&&route.distance>0&&route.seconds>0&&route.wages>=0
        && Number.isFinite(route.endingFood)&&Number.isFinite(route.autonomyHours);""")
    passed(10, 'Deux escales ajoutées dans le planificateur, réordonnées et retirées, prévision recalculée')

    if screenshots:
        SCREENSHOTS.mkdir(parents=True, exist_ok=True)
        browser.js("$('expeditionDialog').scrollTop=0")
        browser.image(SCREENSHOTS / 'expedition-desktop.png')

    port_libre = browser.js('return [W.ship.x,W.ship.y]')
    browser.click('#voyageStart')
    browser.check("""paused=true;
      return W.ship.target?.portId==='p1' && Math.hypot(W.ship.x-arguments[0][0],W.ship.y-arguments[0][1])<20;""", port_libre)
    sailing = advance(browser, 1)
    assert sailing['target']['portId'] == 'p1' and sailing['x'] > port_libre[0] + 10, sailing
    passed(11, 'Départ automatique vers Boisvert et déplacement progressif par le moteur de navigation')

    if not browser.js("return $('expeditionDialog').open"):
        plan(browser)
    browser.click('#voyageStop')
    stopped = browser.check("return !W.ship.target && [W.ship.x,W.ship.y,JSON.stringify(voyageStops())]")
    browser.js("paused=false;render()")
    browser.cdp('Runtime.evaluate', expression='new Promise(resolve=>setTimeout(resolve,350))', awaitPromise=True)
    browser.check("""return !W.ship.target&&W.ship.x===arguments[0][0]&&W.ship.y===arguments[0][1]
      && JSON.stringify(voyageStops())===arguments[0][2];""", stopped)
    if not browser.js("return $('expeditionDialog').open"):
        plan(browser)
    browser.click('#voyageStart')
    browser.check("return (paused=true)&&W.ship.target?.portId==='p1'")
    browser.click('#mapHome')
    browser.check("""return W.voyage.status==='paused'&&W.ship.target?.portId==='p0'
      && JSON.stringify(voyageStops())===arguments[0][2];""", stopped)
    plan(browser)
    browser.click('#voyageStart')
    browser.check("return W.ship.target?.portId==='p1'")
    arrival = advance(browser)
    assert arrival['port'] == 'p1' and arrival['target'] is None, arrival
    browser.check("return W.voyage.status==='at_stop'")
    passed(12, 'Interruption sans perte des escales, immobilité réelle, reprise et arrêt à Boisvert')

    if browser.js("return $('expeditionDialog').open"):
        close_dialog(browser, 'expeditionDialog')
    open_service(browser, 'market', 'marketDialog')
    cargo_before = browser.js('return {...W.ship.inv}')
    browser.click('[data-trade="foodsell"]')
    for _ in range(4):
        browser.check("return !document.querySelector('[data-trade=woodbuy]').disabled")
        browser.click('[data-trade="woodbuy"]')
    browser.check("return W.ship.inv.wood===arguments[0].wood+20 && W.ship.inv.food===arguments[0].food-5", cargo_before)
    close_dialog(browser, 'marketDialog')
    plan(browser)
    browser.click('#voyageStart')
    browser.check("return (paused=true)&&W.ship.target?.portId===arguments[0]", destination)
    at_sea = advance(browser, 8)
    assert at_sea['target']['portId'] == destination and at_sea['port'] is None, at_sea

    if browser.js("return $('expeditionDialog').open"):
        close_dialog(browser, 'expeditionDialog')
    browser.click('#playMenu')
    browser.click('#playSave')
    saved = browser.check(f"""return {{mission:{MISSION}.status, voyage:W.voyage.status, stops:voyageStops(),
       inv:W.ship.inv, target:W.ship.target, time:W.time}};""")
    browser.go(target)
    browser.check(f"""paused=true;const saved=arguments[0];
      return {MISSION}.status===saved.mission && W.voyage.status===saved.voyage
        && W.ship.target?.portId===saved.target.portId && dist(W.ship,arguments[1])<8
        && W.time===saved.time && GOODS.every(good=>W.ship.inv[good]===saved.inv[good])
        && voyageStops().length===saved.stops.length
        && voyageStops().every((stop,i)=>stop.id===saved.stops[i].id&&dist(stop,saved.stops[i])===0);""", saved, at_sea)
    passed(18, 'Sauvegarde manuelle et rechargement en pleine traversée avec cap, trajet, mission et cargaison')

    arrival = advance(browser)
    assert arrival['port'] == destination and arrival['target'] is None, arrival
    browser.check("return W.voyage.status==='completed' && W.cartography.surveyed[arguments[0]]", destination)
    open_missions(browser)
    browser.check(f"""const mission={MISSION}, port=island({DESTINATION}.id), good='wood', objective=mission.objectives[0];
      const available=W.ship.inv[good], before=[W.ship.gold,port.stock[good],mission.status];
      W.ship.inv[good]=objective.quantity-1; render();
      deliverMaritimeMission(MARITIME_MISSION_ID);
      const untouched=before[0]===W.ship.gold && before[1]===port.stock[good] && mission.status!=='completed' &&
        W.ship.inv[good]===objective.quantity-1;
      W.ship.inv[good]=available; render(); return untouched;""")
    passed(13, 'Refus au bon comptoir avec une unité de bois manquante, sans mouvement de stock ni d’or')
    delivery = browser.check(f"""const mission={MISSION}, port=island({DESTINATION}.id);
      return {{quantity:mission.objectives[0].quantity, wood:W.ship.inv.wood, stock:port.stock.wood,
        gold:W.ship.gold, reward:mission.reward.gold}};""")
    browser.click('[data-mission-action="deliver"]')
    browser.check(f"""const before=arguments[0]; return {MISSION}.status==='completed'
      && W.ship.inv.wood===before.wood-before.quantity && W.ship.gold===before.gold+before.reward;""", delivery)
    passed(14, 'Livraison au comptoir par le journal après deux traversées et les achats à Boisvert')
    browser.check(f'return island({DESTINATION}.id).stock.wood===arguments[0].stock+arguments[0].quantity', delivery)
    if browser.js("return $('missionsDialog').open"):
        close_dialog(browser, 'missionsDialog')
    open_service(browser, 'market', 'marketDialog')
    browser.check(f"""return Number($('market').querySelector('tbody tr').cells[1].textContent)===
      island({DESTINATION}.id).stock.wood;""")
    close_dialog(browser, 'marketDialog')
    passed(15, 'Quantité livrée ajoutée au stock du comptoir et visible sur les étals du marché')
    browser.check(f"""const before=arguments[0];deliverMaritimeMission(MARITIME_MISSION_ID);
      return W.ship.gold===before.gold+before.reward && W.ship.inv.wood===before.wood-before.quantity
        && island({DESTINATION}.id).stock.wood===before.stock+before.quantity;""", delivery)
    browser.go(target)
    browser.check(f"""paused=true;const before=arguments[0];deliverMaritimeMission(MARITIME_MISSION_ID);
      return {MISSION}.status==='completed' && W.ship.gold===before.gold+before.reward
        && W.ship.inv.wood===before.wood-before.quantity;""", delivery)
    passed(16, 'Récompense unique malgré des demandes répétées, y compris après rechargement')

    browser.js("init('premiers-vents')")
    open_missions(browser)
    browser.click('[data-mission-action="accept"]')
    browser.click('[data-mission-action="abandon"]')
    browser.check(f"""return {MISSION}.status==='abandoned' && !activeMaritimeMissions().length
      && W.ship.gold===120 && W.ship.inv.wood===4;""")
    assert browser.js("return !document.querySelector('[data-mission-action=deliver]:enabled')")
    passed(17, 'Abandon au journal, désactivation de la mission et aucune récompense')


def regressions(browser):
    browser.js("init('premiers-vents')")
    browser.check("""const action=[...$('context').querySelectorAll('button')].find(b=>b.textContent==='Débarquer au port');
      if(!action)return false;action.click();return scene==='p0';""")
    for service, dialog in [('market','marketDialog'), ('tavern','recruitDialog'),
                            ('yard','yardDialog'), ('cartographer','chartDialog')]:
        open_service(browser, service, dialog)
        browser.check("""return localPos.x===SERVICES[arguments[0]].entry.x && localPos.y===SERVICES[arguments[0]].entry.y;""", service)
        close_dialog(browser, dialog)
    browser.click('#return')
    browser.wait('return !scene && chartVisible()')
    passed(19, 'Débarquement et accès à pied aux quatre services, retour au navire depuis un service')

    browser.click('#playShip')
    browser.check("return deckVisible() && !chartVisible() && !$('openExpedition').checkVisibility()")
    browser.click('[data-station="chart"]')
    browser.wait("return chartMode==='global' && $('openExpedition').checkVisibility()")
    browser.click('#mapZoomIn')
    browser.check('return !!chartCamera')
    browser.click('#mapBackToDeck')
    browser.check("return deckVisible()&&W.ship.deckPosition.x===stations.chart.access.x&&!chartCamera")
    browser.click('#leaveDeck')
    browser.check("return chartVisible()&&chartMode==='centered'&&!$('openExpedition').checkVisibility()")
    passed(20, 'Déplacement sur le pont, table des cartes, zoom et retour normal à la navigation')

    click_chart_place(browser, 'i0')
    browser.js('paused=true')
    assert advance(browser)['port'] == 'i0'
    browser.check("""const button=[...$('context').querySelectorAll('button')].find(b=>b.textContent==='Débarquer sur l’île');
      if(!button)return false;button.click();return scene==='i0';""")
    browser.check("""const cells=localGrid(island(scene));
      for(const cell of cells.filter(cell=>['food','tree'].includes(cell.kind)&&cell.qty>0)) {
        walkTo(cell.x,cell.y);
        if(path.length) {window.testHarvest=cell;paused=false;return true}
      }
      return false;""")
    browser.wait("return path.length===0 && localPos.x===window.testHarvest.x && localPos.y===window.testHarvest.y")
    harvested = browser.check("""const cell=window.testHarvest, good=cell.kind==='tree'?'wood':'food';
      return {good, quantity:W.ship.inv[good], resource:cell.qty, count:W.stats.harvest};""")
    browser.click('#context button')
    browser.check("""const old=arguments[0];return W.ship.inv[old.good]===old.quantity+1
      && window.testHarvest.qty===old.resource-1&&W.stats.harvest===old.count+1;""", harvested)
    browser.click('#return')
    browser.wait('return !scene && chartVisible()')
    passed(21, 'Traversée, récolte d’une ressource naturelle et retour depuis la plage')


def mobile(browser, screenshots):
    browser.cdp('Emulation.setDeviceMetricsOverride', width=390, height=844, deviceScaleFactor=2, mobile=True)
    browser.cdp('Emulation.setTouchEmulationEnabled', enabled=True, maxTouchPoints=1)
    browser.js(f"init('premiers-vents');{QUALIFIED_CAPTAIN}")
    open_missions(browser)
    browser.click('[data-mission-action="accept"]')
    browser.click('[data-mission-action=plan]')
    browser.wait("return chartMode==='global' && $('openExpedition').checkVisibility()")
    browser.check("""const canvas=$('map').getBoundingClientRect();
      return innerWidth===390 && canvas.width>200 && canvas.right<=innerWidth && $('openExpedition').checkVisibility();""")
    browser.wait("return $('expeditionDialog').open")
    browser.check("""const dialog=$('expeditionDialog'), bounds=dialog.getBoundingClientRect();
      return bounds.left>=0 && bounds.right<=innerWidth && dialog.scrollWidth<=dialog.clientWidth+1;""")
    destination = browser.check(f'return {DESTINATION}.id')
    if not browser.js("return voyageStops().some(port=>port.id===arguments[0])", destination):
        add_stop(browser, destination)
    browser.js("$('expeditionDialog').scrollTop=0")
    if screenshots:
        browser.image(SCREENSHOTS / 'expedition-mobile.png')
    browser.click('#voyageStart')
    browser.check("return W.ship.target?.portId===arguments[0]", destination)
    browser.cdp('Emulation.clearDeviceMetricsOverride')
    browser.cdp('Emulation.setTouchEmulationEnabled', enabled=False)
    passed(22, 'Mission, carte globale, planificateur et lancement du cap à 390 × 844')


def accelerated_matrix(browser):
    results = browser.check(f"""const results=[];
      for(const seed of ['premiers-vents','îles-du-sud','contre-courant']) {{
        for(const roles of [[],['fishing'],['navigation','fishing']]) {{
          init(seed); paused=true;
          {QUALIFIED_CAPTAIN} {CHART_TABLE_FIXTURE}
          W.ship.sailors=roles.map((role,index)=>{{const id='essai-'+index;const sailor=makeSailor(id,id);
            sailor.role=role;return sailor;}});
          syncCrew();W.ship.inv={{wood:24,food:18,iron:0}};
          acceptMaritimeMission(MARITIME_MISSION_ID);
          const p=island({DESTINATION}.id), before=W.ship.inv.food;
          function sail() {{
            const hours=CONFIG.tickMs/1000;let elapsed=0, nextHour=hours;
            while(W.ship.target&&elapsed<600) {{
              advanceNavigation(.25);elapsed+=.25;
              if(elapsed>=nextHour){{tick();nextHour+=hours}}
            }}
            return elapsed;
          }}
          voyageAddStop(p.id);const forecast=forecastVoyage(voyageStops()), goldAtStart=W.ship.gold;voyageStart();
          const elapsed=sail(), fished=members().reduce((sum,sailor)=>sum+sailor.contribution.food,0);
          const arriving=docked()?.id===p.id&&W.voyage.status==='completed';
          const stock=p.stock.wood, reward={MISSION}.reward.gold, quantity={MISSION}.objectives[0].quantity;
          const gold=W.ship.gold;deliverMaritimeMission(MARITIME_MISSION_ID);
          results.push({{seed,roles,elapsed,predictedSeconds:forecast.seconds,
            predictedFood:forecast.endingFood,food:W.ship.inv.food,fished,predictedFishing:forecast.fishCaught,
            predictedWages:forecast.wages,wages:goldAtStart-gold,
            consumed:before+fished-W.ship.inv.food,arriving,delivered:{MISSION}.status==='completed' &&
              W.ship.gold===gold+reward && p.stock.wood===stock+quantity}});
        }}
      }}
      return results;""")
    assert len(results) == 9, results
    for result in results:
        assert result['arriving'] and result['delivered'], result
        assert abs(result['predictedSeconds'] - result['elapsed']) <= 1, result
        assert abs(result['predictedFood'] - result['food']) <= 1, result
        assert abs(result['predictedFishing'] - result['fished']) <= 1, result
        assert result['predictedWages'] == result['wages'], result
        assert result['food'] > 0, result
        if 'fishing' in result['roles']:
            assert result['fished'] > 0, result
    print('OK · Simulations accélérées sur trois graines et trois équipages', flush=True)
    for result in results:
        print(json.dumps(result, ensure_ascii=False), flush=True)


def main():
    parser = argparse.ArgumentParser(description='Vérifie les expéditions maritimes d’Archipel dans Chromium.')
    parser.add_argument('--game', type=Path, default=ROOT / 'index.html')
    parser.add_argument('--screenshots', action='store_true', help='Recrée les captures dans docs/screenshots.')
    options = parser.parse_args()
    target = options.game.resolve()
    with tempfile.TemporaryDirectory() as scratch, Chromium() as browser:
        legacy_migration(browser, target, Path(scratch))
        visibility_and_metrics(browser)
        itinerary_and_delivery(browser, target, options.screenshots)
        regressions(browser)
        mobile(browser, options.screenshots)
        accelerated_matrix(browser)
        failures = browser.severe_errors()
        assert not failures, failures
        browser.check("return !performance.getEntriesByType('resource').some(entry=>/^https?:/.test(entry.name))")
        passed(23, 'Aucune erreur JavaScript dans Chromium et aucune ressource externe chargée')


if __name__ == '__main__':
    main()
