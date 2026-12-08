import argparse
from pathlib import Path
import subprocess
import tempfile

from chromium_driver import Chromium
from test_expedition import (
    DESTINATION, MISSION, ROOT, SCREENSHOTS, add_stop, advance, chart, close_dialog,
    open_missions, open_service, plan, select,
)


def report(message):
    print(f'OK · {message}', flush=True)


def ensure_version(browser):
    version, title, mode = browser.js('return [CONFIG.version,document.title,uiMode]')
    assert tuple(map(int, version.split('.'))) >= (0, 9, 1) and title.endswith(f'— {version}') and mode == 'play', (version, title, mode)


def rookie_capabilities(browser):
    browser.check("""init('premiers-vents');paused=true;
      return W.captain.skills.navigation===15 && members().length===0
        && shipCapability(NAV_CAPS.manual).allowed&&shipCapability(NAV_CAPS.home).allowed
        && shipCapability(NAV_CAPS.chart).reason==='station'&&!shipCapability(NAV_CAPS.autoCourse).allowed;""")
    browser.click('#playCrew')
    browser.check("return $('crewCapabilities').checkVisibility()&&$('crewCapabilities').textContent.includes('15')")
    close_dialog(browser, 'crewDialog')
    browser.js('paused=false;render()')
    open_missions(browser)
    browser.click('[data-mission-action=accept]')
    browser.check(f"""return {MISSION}.status==='accepted'&&document.querySelector('[data-mission-action=course]').disabled
      && !!document.querySelector('[data-mission-action=course]').closest('article').textContent.match(/20|qualifi|Navigation/i);""")
    close_dialog(browser, 'missionsDialog')
    chart(browser)
    browser.check(f"""const port={DESTINATION}, preview=previewVoyage([port]);
      return sameDeckTile(W.ship.deckPosition,stations.chart.access)&&shipCapability(NAV_CAPS.chart).allowed
        && !shipCapability(NAV_CAPS.plan).allowed&&!shipCapability(NAV_CAPS.forecast).allowed
        && forecastVoyage([port])===null && preview.distance>3000&&preview.seconds>0&&!(\'foodUsed\' in preview)
        && !voyageAddStop(port.id)&&!setCourse(port)&&!W.ship.target&&!W.seen[port.id]&&!!{MISSION};""")
    plan(browser)
    browser.check("""const text=$('expeditionCapabilityStatus').textContent;
      return $('voyageAdd').disabled&&text.trim()&&/40|60|Navigation|navigator|navigateur/i.test(text);""")
    close_dialog(browser, 'expeditionDialog')
    browser.click('#mapBackToDeck')
    browser.click('#leaveDeck')
    browser.check("""const point={x:W.ship.x+MANUAL_COURSE_RANGE,y:W.ship.y};
      return !setCourse({...point,x:point.x+1})&&!W.ship.target&&setCourse(point)&&W.ship.target.manual===true;""")
    browser.js('paused=true')
    traveled = advance(browser, 2)
    assert traveled['target']['manual'] is True and traveled['x'] > 70, traveled
    browser.click('#mapHome')
    browser.check("return W.ship.target?.portId==='p0'&&W.captain.skills.navigation===15")
    assert advance(browser)['port'] == 'p0'
    report('Capitaine novice, table physique, estimation simple, refus du cap nommé et sécurité de retour')


def migrate_archipel_09(browser, game, scratch):
    legacy = scratch / 'archipel-0.9.html'
    legacy.write_bytes(subprocess.check_output(['git', 'show', 'v0.9:index.html'], cwd=ROOT))
    browser.go(legacy)
    snapshot = browser.check(f"""if(CONFIG.version!=='0.9')return false;
      paused=true; W.time=12; W.ship.gold=224;
      recordMarketObservation(island('p0'));
      acceptMaritimeMission(MARITIME_MISSION_ID);
      const port={DESTINATION};voyageAddStop(port.id);voyageStart();advanceNavigation(4);reveal();
      save(false);return JSON.parse(localStorage.getItem(KEY));""")
    assert 'captain' not in snapshot and snapshot['voyage']['status'] == 'underway', snapshot['voyage']
    browser.check("return !!localStorage.getItem('archipel-mvp-v4')&&!localStorage.getItem('archipel-mvp-v5')&&!localStorage.getItem('archipel-mvp-v6')")
    browser.go(game)
    ensure_version(browser)
    migrated = browser.js(f"""paused=true;const original=arguments[0], port={DESTINATION};
      const oldQuote=original.economy.observations.p0, newQuote=W.economy.observations.p0;
      return {{skill:W.captain.skills.navigation, saved:!!localStorage.getItem(KEY), gold:W.ship.gold,
        position:dist(W.ship,original.ship), time:W.time, cap:W.ship.target?.portId, route:W.ship.target?.route,
        voyage:W.voyage.status, stops:W.voyage.stops, mission:{MISSION}.status,
        market:newQuote?.t===oldQuote.t&&GOODS.every(good=>newQuote.goods[good].stock===oldQuote.goods[good].stock),
        automatic:shipCapability(NAV_CAPS.autoCourse).allowed, plan:shipCapability(NAV_CAPS.plan).allowed,
        forecast:forecastVoyage([port])}};""", snapshot)
    assert migrated.pop('position') < 10, migrated
    assert migrated == {
        'skill': 60, 'saved': True, 'gold': snapshot['ship']['gold'], 'time': snapshot['time'],
        'cap': snapshot['ship']['target']['portId'], 'route': True, 'voyage': 'underway',
        'stops': snapshot['voyage']['stops'], 'mission': 'in_progress', 'market': True,
        'automatic': True, 'plan': False, 'forecast': None,
    }, migrated
    browser.js('paused=false;render()')
    chart(browser)
    browser.check(f"""const port={DESTINATION}, plan=shipCapability(NAV_CAPS.plan), forecast=shipCapability(NAV_CAPS.forecast);
      const estimate=forecastVoyage([port]); return plan.allowed&&forecast.allowed&&forecast.actor?.id===plan.actor?.id
        && forecast.actor?.skills.navigation===60&&estimate.distance>3000&&Number.isFinite(estimate.foodUsed);""")
    report('Migration du tag v0.9 avec capitaine à 60, mission, trajet engagé et carnet conservés')


def requirements_and_thresholds(browser):
    browser.js("init('premiers-vents')")
    chart(browser)
    browser.check("""paused=true;
      const first=makeSailor('ana','ana'), second=makeSailor('marc','marc');
      first.skills.navigation=35;second.skills.navigation=35;first.role='navigation';second.role='navigation';
      W.ship.sailors=[first,second];syncCrew();
      if(!shipCapability(NAV_CAPS.autoCourse).allowed||shipCapability(NAV_CAPS.plan).allowed)return false;
      first.skills.navigation=40;
      if(!shipCapability(NAV_CAPS.plan).allowed||shipCapability(NAV_CAPS.plan).actor?.id!==first.id
        ||shipCapability(NAV_CAPS.forecast).allowed)return false;
      first.skills.navigation=60;
      if(shipCapability(NAV_CAPS.forecast).actor?.id!==first.id)return false;
      first.role='fishing';
      if(shipCapability(NAV_CAPS.plan).allowed)return false;
      first.role='navigation';first.debt=3;
      if(shipCapability(NAV_CAPS.forecast).allowed||!shipCapability(NAV_CAPS.autoCourse).allowed)return false;
      first.debt=0;
      return shipCapability(NAV_CAPS.forecast).actor?.id===first.id;""")
    report('Seuils distincts 20, 40 et 60, un seul exécutant et aucun cumul de compétences')

    browser.check(f"""const actor={{...members()[0],kind:'sailor'}}, port=island('p1');W.seen.p1=true;
      const environment={{actors:[actor],aboard:true,station:'chart',equipment:['chartTable']}};
      const works=evaluateCapability(NAV_CAPS.forecast,environment);
      const missingTool=evaluateCapability(NAV_CAPS.forecast,{{...environment,equipment:[]}});
      const missingStation=evaluateCapability(NAV_CAPS.forecast,{{...environment,station:null}});
      const occupied=evaluateCapability(NAV_CAPS.forecast,{{...environment,actors:[{{...actor,currentTask:{{mode:'continuous',task:'fishing'}}}}]}});
      if(occupied.allowed||occupied.reason!=='unavailable'||!works.allowed||missingTool.allowed||missingTool.reason!=='equipment'
        ||missingStation.allowed||missingStation.reason!=='station')return false;
      const assignedToFishing={{...actor,role:'fishing'}};
      if(evaluateCapability(NAV_CAPS.manual,{{actors:[assignedToFishing]}}).reason!=='unavailable')return false;
      if(!voyageAddStop(port.id))return false;
      const seat={{...W.ship.deckPosition}}; W.ship.deckPosition={{...deckStart}};
      const denied=forecastVoyage([port])===null&&!voyageRemoveStop(0)&&W.voyage.stops.length===1;
      W.ship.deckPosition=seat;
      return denied&&voyageRemoveStop(0)&&!!forecastVoyage([port]);""")
    report('Équipement, poste et disponibilité contrôlés par le registre et refus métier hors de la table')
    browser.check("""const sample={id:'essai-npc',name:'Navire d’essai'};const pilot=merchantPilot(sample);
      if(!merchantCanNavigate(sample)||!Number.isFinite(pilot.skills.navigation))return false;
      pilot.skills.navigation=19; if(merchantCanNavigate(sample))return false;
      pilot.skills.navigation=20;return merchantCanNavigate(sample);""")
    report('Même seuil de cap automatique avec un capitaine marchand non joueur')


def hire_navigator(browser):
    open_service(browser, 'tavern', 'recruitDialog')
    candidate = browser.check("""const choices=candidates(servicePort()).people;
      const index=choices.findIndex(member=>member.skills.navigation>=60);
      if(index<0)return false;
      const candidate=choices[index], card=$('recruitContent').querySelectorAll('.crew-card')[index];
      return card&&card.textContent.includes(candidate.name)&& /Navigation/.test(card.textContent)
        && card.querySelector('.sailor-capability')?.textContent.includes('prévisions avancées')
        && {index,id:candidate.id,name:candidate.name};""")
    browser.click(f"#recruitContent > .crew-card:nth-of-type({candidate['index']+1}) button")
    browser.check("return members().some(member=>member.id===arguments[0])&&W.ship.gold===120-CONFIG.hireCost", candidate['id'])
    close_dialog(browser, 'recruitDialog')
    return candidate


def assign(browser, candidate, role):
    browser.click('#playCrew')
    select(browser, f'[data-sailor="{candidate["id"]}"]', role)
    close_dialog(browser, 'crewDialog')


def loss_of_specialist(browser, game):
    browser.js("init('premiers-vents');paused=true")
    candidate = hire_navigator(browser)
    browser.check("return !shipCapability(NAV_CAPS.autoCourse).allowed && W.captain.skills.navigation===15")
    assign(browser, candidate, 'fishing')
    browser.check("return !shipCapability(NAV_CAPS.autoCourse).allowed")
    assign(browser, candidate, 'navigation')
    browser.check("return shipCapability(NAV_CAPS.autoCourse).actor?.id===arguments[0]&&W.captain.skills.navigation===15", candidate['id'])
    browser.js("W.seen.p1=true;W.seen.p2=true;paused=false;render()")
    chart(browser)
    plan(browser)
    browser.check("return !$('voyageAdd').disabled&&shipCapability(NAV_CAPS.forecast).actor?.id===arguments[0]", candidate['id'])
    add_stop(browser, 'p1')
    add_stop(browser, 'p2')
    browser.click('#voyageStart')
    browser.js('paused=true')
    engaged = browser.check("return W.ship.target?.portId==='p1'&&W.ship.target?.route && [W.ship.x,W.ship.y]")
    assign(browser, candidate, 'fishing')
    browser.check("""return W.ship.target?.portId==='p1'&&W.voyage.stops.join()==='p1,p2'
      && !shipCapability(NAV_CAPS.plan).allowed&&!setCourse(island('p2'))&&W.ship.target?.portId==='p1';""")
    assign(browser, candidate, 'navigation')
    browser.check("""const member=members().find(member=>member.id===arguments[0]);
      member.wageHours=DAY_HOURS-1;W.ship.gold=0;tick();
      return member.debt===CONFIG.wagePerDay&&!shipCapability(NAV_CAPS.autoCourse).allowed
        && !shipCapability(NAV_CAPS.forecast).allowed&&W.ship.target?.portId==='p1';""", candidate['id'])
    progress = advance(browser, 1)
    assert progress['x'] > engaged[0] and progress['target']['portId'] == 'p1', progress
    browser.click('#playMenu')
    browser.click('#playSave')
    browser.go(game)
    browser.check("""paused=true;return W.captain.skills.navigation===15&&members()[0].debt===CONFIG.wagePerDay
      && W.ship.target?.portId==='p1'&&W.voyage.status==='underway'&&W.voyage.stops.join()==='p1,p2';""")
    assert advance(browser)['port'] == 'p1'
    browser.check("""return W.voyage.status==='at_stop'&&W.voyage.stops.join()==='p2'&&W.voyage.arrivals[0].portId==='p1'
      && !voyageStart()&&!voyageRemoveStop(0)&&!W.ship.target;""")
    if browser.js('return deckVisible()'):
        browser.click('#leaveDeck')
    browser.click('#mapHome')
    browser.check("return W.ship.target?.portId==='p0'&&W.voyage.stops.join()==='p2'")
    assert advance(browser)['port'] == 'p0'
    report('Recrutement en jeu, affectation puis impayé, escale engagée conservée et retour sans spécialiste')


def travel_in_manual_legs(browser, port_id):
    return browser.check("""paused=true;
      const port=island(arguments[0]), step=.25, hour=CONFIG.tickMs/1000;
      let legs=0, elapsed=0, sailed=0;
      while(dist(W.ship,port)>.001 && legs<100) {
        const distance=dist(W.ship,port), fraction=Math.min(1,(MANUAL_COURSE_RANGE-1)/distance);
        const point={x:W.ship.x+(port.x-W.ship.x)*fraction,y:W.ship.y+(port.y-W.ship.y)*fraction};
        if(!setCourse(point)||!W.ship.target?.manual||W.ship.target.portId)return false;
        const start={x:W.ship.x,y:W.ship.y};
        while(W.ship.target&&elapsed<1800) {
          advanceNavigation(step);elapsed+=step;
          if(elapsed%hour===0)tick();else if(elapsed%1===0)reveal();
        }
        const covered=dist(W.ship,start);if(covered<=0||covered>MANUAL_COURSE_RANGE+.001)return false;
        sailed+=covered;legs++;
      }
      render();return docked()?.id===port.id&&W.seen[port.id]&&{port:port.id, legs, elapsed, sailed};""", port_id)


def novice_long_mission(browser):
    browser.js("init('premiers-vents');paused=true")
    open_missions(browser)
    browser.click('[data-mission-action=accept]')
    destination = browser.check(f'return {DESTINATION}.id')
    close_dialog(browser, 'missionsDialog')
    browser.check("return $('manualMissionBearing').checkVisibility()&&$('manualMissionBearing').textContent.includes('°')")
    assert travel_in_manual_legs(browser, 'p1')['legs'] == 1
    open_service(browser, 'market', 'marketDialog')
    browser.click('[data-trade=foodsell]')
    for _ in range(4):
        browser.check("return !document.querySelector('[data-trade=woodbuy]').disabled")
        browser.click('[data-trade=woodbuy]')
    close_dialog(browser, 'marketDialog')
    browser.check("return W.ship.inv.wood===24&&W.ship.gold>=0&&W.captain.skills.navigation===15&&members().length===0")
    passage = travel_in_manual_legs(browser, destination)
    assert passage['legs'] >= 13 and passage['sailed'] > 3000, passage
    open_missions(browser)
    payment = browser.check(f"""return {{gold:W.ship.gold, cargo:W.ship.inv.wood, reward:{MISSION}.reward.gold,
      stock:island({DESTINATION}.id).stock.wood, quantity:{MISSION}.objectives[0].quantity}};""")
    browser.click('[data-mission-action=deliver]')
    browser.check(f"""const before=arguments[0];return {MISSION}.status==='completed'
      && W.ship.gold===before.gold+before.reward&&W.ship.inv.wood===before.cargo-before.quantity
      && island({DESTINATION}.id).stock.wood===before.stock+before.quantity
      && (CONFIG.version==='0.9.1'?W.captain.skills.navigation===15:W.captain.skills.navigation>=15)
      && members().length===0&&uiMode==='play';""", payment)
    report(f"Mission v0.8 accomplie en solo après {passage['legs']} caps manuels depuis Boisvert et livraison des 20 bois")


def mobile(browser, screenshots):
    browser.cdp('Emulation.setDeviceMetricsOverride', width=390, height=844, deviceScaleFactor=2, mobile=True)
    browser.cdp('Emulation.setTouchEmulationEnabled', enabled=True, maxTouchPoints=1)
    browser.js("init('premiers-vents')")
    browser.click('#playCrew')
    browser.check("""const dialog=$('crewDialog'), bounds=dialog.getBoundingClientRect();
      return innerWidth===390 && bounds.left>=0 && bounds.right<=innerWidth
        && $('crewCapabilities').checkVisibility() && $('crewCapabilities').textContent.includes('15');""")
    close_dialog(browser, 'crewDialog')
    open_missions(browser)
    browser.click('[data-mission-action=accept]')
    close_dialog(browser, 'missionsDialog')
    chart(browser)
    plan(browser)
    browser.check("""const dialog=$('expeditionDialog'), bounds=dialog.getBoundingClientRect();
      return bounds.left>=0&&bounds.right<=innerWidth&&dialog.scrollWidth<=dialog.clientWidth+1
        && $('expeditionCapabilityStatus').checkVisibility()&&$('voyageAdd').disabled;""")
    if screenshots:
        SCREENSHOTS.mkdir(parents=True, exist_ok=True)
        browser.image(SCREENSHOTS / 'capabilities-mobile.png')
    close_dialog(browser, 'expeditionDialog')
    browser.click('#mapBackToDeck')
    browser.click('#leaveDeck')
    x, y = browser.check("""paused=true;
      const bounds=map.getBoundingClientRect();
      return chartMode==='centered'&&!W.ship.target&&[bounds.left+bounds.width/2,bounds.top+bounds.height/4];""")
    browser.cdp('Input.dispatchTouchEvent', type='touchStart', touchPoints=[{'x': x, 'y': y}])
    browser.cdp('Input.dispatchTouchEvent', type='touchEnd', touchPoints=[])
    browser.wait("return W.ship.target?.manual===true && dist(W.ship,W.ship.target)<=MANUAL_COURSE_RANGE+.001")
    browser.cdp('Emulation.clearDeviceMetricsOverride')
    browser.cdp('Emulation.setTouchEmulationEnabled', enabled=False)
    report('Équipage, expédition et cap manuel par appui sur la carte en émulation tactile à 390 × 844')


def main():
    parser = argparse.ArgumentParser(description='Vérifie les capacités de navigation d’Archipel dans Chromium.')
    parser.add_argument('--game', type=Path, default=ROOT / 'index.html')
    parser.add_argument('--screenshots', action='store_true', help='Recrée la capture de l’expédition novice sur mobile.')
    options = parser.parse_args()
    game = options.game.resolve()
    with tempfile.TemporaryDirectory() as scratch, Chromium() as browser:
        migrate_archipel_09(browser, game, Path(scratch))
        rookie_capabilities(browser)
        requirements_and_thresholds(browser)
        loss_of_specialist(browser, game)
        novice_long_mission(browser)
        mobile(browser, options.screenshots)
        errors = browser.severe_errors()
        assert not errors, errors
        browser.check("return !performance.getEntriesByType('resource').some(entry=>/^https?:/.test(entry.name))")
        report('Aucune erreur JavaScript ni ressource HTTP(S) chargée')


if __name__ == '__main__':
    main()
