import argparse
from pathlib import Path
import subprocess
import tempfile

from chromium_driver import Chromium
from test_expedition import DESTINATION, MISSION, ROOT, SCREENSHOTS, advance, close_dialog, open_missions


def report(message):
    print(f'OK · {message}', flush=True)


def migrate_archipel_092(browser, game, scratch):
    previous_game = scratch / 'archipel-0.9.2.html'
    previous_game.write_bytes(subprocess.check_output(['git', 'show', 'v0.9.2:index.html'], cwd=ROOT))
    browser.go(previous_game)
    old = browser.check(f"""if(CONFIG.version!=='0.9.2')return false;
      paused=true;W.time=11;W.ship.gold=224;
      W.captain.skills.navigation=67;W.captain.experience.navigation=2.5;
      setRole(W.captain.id,'rest');
      const mentor=makeSailor('camille','camille');mentor.role='rest';mentor.skills.fishing=65;mentor.experience={{fishing:3}};
      W.ship.sailors=[mentor];syncCrew();recordMarketObservation(island('p0'));
      if(!startTraining(mentor.id,W.captain.id,'fishing'))return false;
      tick();
      acceptMaritimeMission(MARITIME_MISSION_ID);
      W.ship.deckPosition={{...stations.chart.access}};deckView='chart';
      const port={DESTINATION};voyageAddStop(port.id);voyageStart();advanceNavigation(4);reveal();
      save(false);return JSON.parse(localStorage.getItem(KEY));""")
    assert 'adventure' not in old and old['training']['hours'] == 1 and old['voyage']['status'] == 'underway', old['voyage']
    browser.check("return !!localStorage.getItem('archipel-mvp-v6')&&!localStorage.getItem('archipel-mvp-v7')")
    browser.go(game)
    version, title, mode, key = browser.js('return [CONFIG.version,document.title,uiMode,KEY]')
    assert tuple(map(int,version.split('.'))) >= (0,10) and mode=='play' and title.endswith(f'— {version}'), (version, title, mode, key)
    migrated = browser.js(f"""paused=true;
      return {{captain:W.captain.skills, role:W.captain.role, experience:W.captain.experience,
        training:W.training, gold:W.ship.gold, cap:W.ship.target?.portId, route:W.ship.target?.route,
        stops:W.voyage.stops, mission:{MISSION}.status, time:W.time, sailorXP:members()[0].experience.fishing,
        market:W.economy.observations.p0?.t, stage:W.adventure?.stage, saved:!!localStorage.getItem(KEY)}};""")
    assert migrated == {
        'captain': old['captain']['skills'], 'role': old['captain']['role'], 'experience': old['captain']['experience'],
        'training': old['training'], 'gold': old['ship']['gold'], 'cap': old['ship']['target']['portId'], 'route': True,
        'stops': old['voyage']['stops'], 'mission': 'in_progress', 'time': old['time'], 'sailorXP': 3,
        'market': 11, 'stage': 'available', 'saved': True,
    }, migrated
    report(f'Migration du tag v0.9.2 vers {key.rsplit("-",1)[-1]} avec acquis, leçon, marché, mission et cap engagé')


def deterministic_wreck(browser):
    results = browser.check("""const seeds=['premiers-vents','îles-du-sud','contre-courant'], results=[];
      const sectors=[];
      for(let x=-5;x<=5;x++)for(let y=-5;y<=5;y++)sectors.push([x,y]);
      function sample(seed, order) {
        init(seed);paused=true;
        if(W.adventure.stage!=='available'||adventureDestination()||!adventureStartDecision().allowed)return null;
        for(const [x,y] of order)generate(x,y);
        const seen=Object.keys(W.seen).sort().join(), covered=Object.keys(W.cells).sort().join();
        if(!startAdventure()||startAdventure()||W.adventure.stage!=='wreck')return null;
        const wreck=adventureDestination(), origin=island('p0');
        if(wreck?.adventure!=='wreck'||!Number.isFinite(wreck.x)||!Number.isFinite(wreck.y)
          ||dist(wreck,origin)<560||dist(wreck,origin)>760||wreckDecision().allowed||recoverWreck()
          ||Object.keys(W.seen).sort().join()!==seen||Object.keys(W.cells).sort().join()!==covered)return null;
        return [wreck.id,wreck.x,wreck.y,wreck.name];
      }
      for(const seed of seeds){
        const forward=sample(seed,sectors), reverse=sample(seed,[...sectors].reverse());
        if(!forward||JSON.stringify(forward)!==JSON.stringify(reverse))return false;
        results.push({seed,x:forward[1],y:forward[2]});
      }
      return results;""")
    assert len({(result['x'], result['y']) for result in results}) == 3, results
    report('Épaves déterministes pour trois graines, à 560–760 unités, sans dévoiler la brume ni autoriser la récupération distante')


def open_adventure(browser):
    if not browser.js("return $('adventuresDialog').open"):
        open_missions(browser)
        browser.click('#openAdventures')
        browser.wait("return $('adventuresDialog').open")


def close_adventure(browser):
    if browser.js("return $('adventuresDialog').open"):
        close_dialog(browser, 'adventuresDialog')


def manual_chart_coordinates(browser, x, y):
    return browser.check("""const bounds=map.getBoundingClientRect(), view=mapView();
      const [x,y]=arguments, ship=W.ship;
      const dx=(x-ship.x)*view.scale, dy=(y-ship.y)*view.scale;
      const limit=Math.min(1,(bounds.width/2-24)/Math.max(1,Math.abs(dx)),
        (bounds.height/2-24)/Math.max(1,Math.abs(dy)));
      return chartVisible()&&chartMode==='centered'&&[bounds.left+bounds.width/2+dx*limit,bounds.top+bounds.height/2+dy*limit];""", x, y)


def manual_chart_click(browser, x, y):
    screen_x, screen_y = manual_chart_coordinates(browser, x, y)
    browser.js("map.dispatchEvent(new MouseEvent('click',{clientX:arguments[0],clientY:arguments[1]}))", screen_x, screen_y)
    browser.check("return W.ship.target?.manual===true && dist(W.ship,W.ship.target)<=MANUAL_COURSE_RANGE+.001")


def manual_passage(browser, destination):
    return browser.check("""const goal=arguments[0], step=.25, hour=CONFIG.tickMs/1000;
      let distance=0, legs=0, elapsed=0;paused=true;
      window.adventureFractionalHour??=0;
      while(dist(W.ship,goal)>.001 && legs<100) {
        const extension=Math.min(1,(MANUAL_COURSE_RANGE-1)/dist(W.ship,goal));
        const start={x:W.ship.x,y:W.ship.y};
        if(!setCourse({x:start.x+(goal.x-start.x)*extension,y:start.y+(goal.y-start.y)*extension})
          ||!W.ship.target?.manual||W.ship.target.portId)return false;
        while(W.ship.target&&elapsed<1800) {
          advanceNavigation(step);elapsed+=step;window.adventureFractionalHour+=step;
          if(window.adventureFractionalHour>=hour){window.adventureFractionalHour-=hour;tick()}
          else if(elapsed%1===0)reveal();
        }
        const moved=dist(W.ship,start);if(moved<=0||moved>MANUAL_COURSE_RANGE+.001)return false;
        distance+=moved;legs++;
      }
      render();return !W.ship.target&&dist(W.ship,goal)<.002&&{distance,legs,elapsed,port:docked()?.id};""", destination)


def save_and_reload(browser, game):
    browser.click('#playMenu')
    browser.click('#playSave')
    browser.check("return $('playSaveStatus').textContent.includes('sauvegardée')")
    browser.go(game)
    browser.js('paused=true;render()')


def treasure_walk(browser, game):
    browser.js("init('premiers-vents');paused=true;window.testHourProgress=0;window.adventureFractionalHour=0")
    browser.check("""setCourse({x:W.ship.x-100,y:W.ship.y});return W.ship.target?.manual;""")
    advance(browser)
    browser.check("return !docked()&&!adventureStartDecision().allowed&&!startAdventure()")
    browser.click('#mapHome')
    assert advance(browser)['port'] == 'p0'
    open_adventure(browser)
    browser.check("""return ADVENTURE_TITLE&&$('adventuresDialog').textContent.includes(ADVENTURE_TITLE)
      &&W.adventure.stage==='available'&&!$('adventureStart').disabled;""")
    browser.click('#adventureStart')
    wreck = browser.check("""return W.adventure.stage==='wreck'&&!shipCapability(NAV_CAPS.autoCourse).allowed
      &&$('adventureCourse').disabled&&adventureDestination();""")
    original_quest = browser.js('return W.quest')
    close_adventure(browser)
    browser.check("""return $('mapAdventure').checkVisibility()&&!wreckDecision().allowed
      &&!setCourse(arguments[0])&&!setCourse({x:arguments[0].x,y:arguments[0].y})&&!W.ship.target;""", wreck)
    manual_chart_click(browser, wreck['x'], wreck['y'])
    first = advance(browser)
    assert first['target'] is None, first
    approach = manual_passage(browser, wreck)
    assert approach['legs'] >= 2 and approach['distance'] > 250, approach
    open_adventure(browser)
    browser.check("return wreckDecision().allowed&&!$('adventureRecover').disabled")
    browser.click('#adventureRecover')
    treasure = browser.check("""const marker=adventureDestination(), landfall=island(marker?.id);
      return W.adventure.stage==='treasure'&&marker?.adventure==='treasure'&&landfall&&!landfall.port
        && dist(marker,landfall)<.001&&!recoverWreck()&&!treasureDecision().allowed&&marker;""")
    close_adventure(browser)
    arrival = manual_passage(browser, treasure)
    assert arrival['port'] == treasure['id'], arrival
    browser.check("return !treasureDecision().allowed&&!claimTreasure()")
    browser.check("""const action=[...$('context').querySelectorAll('button')].find(button=>button.textContent==='Débarquer sur l’île');
      if(!action)return false;action.click();return scene===arguments[0];""", treasure['id'])
    spot = browser.check("""const cell=W.adventure.treasure.tile;
      return localGrid(island(scene)).some(tile=>tile.x===cell.x&&tile.y===cell.y&&tile.kind!=='rock')&&cell;""")
    browser.check("""const cell=arguments[0];
      if(localPos.x===cell.x&&localPos.y===cell.y)return true;
      if(treasureDecision().allowed||claimTreasure())return false;
      const point=iso(cell.x,cell.y), view=localCamera(), bounds=local.getBoundingClientRect();
      local.dispatchEvent(new MouseEvent('click',{clientX:bounds.left+view.ox+point.x*view.scale,
        clientY:bounds.top+view.oy+point.y*view.scale}));
      paused=false;return path.length>0;""", spot)
    browser.wait("return !path.length&&localPos.x===arguments[0].x&&localPos.y===arguments[0].y", spot)
    browser.js('paused=true;render()')
    open_adventure(browser)
    balance = browser.check("""return treasureDecision().allowed&&!$('adventureClaim').disabled&&{gold:W.ship.gold,reward:W.adventure.reward};""")
    browser.click('#adventureClaim')
    browser.check("""const before=arguments[0];return W.adventure.stage==='completed'&&W.adventure.treasure.status==='opened'
      && W.ship.gold===before.gold+before.reward&&before.reward===90&&W.quest===arguments[1]
      && !adventureDestination()&&!claimTreasure();""", balance, original_quest)
    close_adventure(browser)
    save_and_reload(browser, game)
    browser.check("""const before=arguments[0];return W.adventure.stage==='completed'&&W.adventure.treasure.status==='opened'
      && scene===arguments[1]&&!claimTreasure()&&W.ship.gold===before.gold+before.reward&&!adventureDestination();""", balance, treasure['id'])
    report('Épave et île rejointes en solo, marche vers le coffre et 90 PO versées une seule fois après rechargement')


def next_encounter(browser):
    return browser.check("""paused=true;
      if(activeEncounter())return false;
      let steps=0;
      while(!activeEncounter()&&steps<1600) {
        if(!W.ship.target&&!setCourse({x:W.ship.x+200,y:W.ship.y}))return false;
        advanceNavigation(.25);steps++;
        if(steps%16===0)tick();else if(steps%4===0)reveal();
      }
      render();return W.ship.target?.manual&&activeEncounter()&&{encounter:activeEncounter(),distance:W.adventureTraffic.distance};""")


def maritime_encounters(browser, game):
    browser.check("""init('premiers-vents');paused=true;window.adventureFractionalHour=0;
      for(let hour=0;hour<24;hour++)tick();
      return !activeEncounter()&&W.adventureTraffic.distance===0;""")
    first = next_encounter(browser)
    fishers = first['encounter']
    assert 280 <= first['distance'] < 290, first
    assert {key: fishers['offer'][key] for key in ('direction', 'good', 'quantity', 'gold')} == {
        'direction': 'buy', 'good': 'food', 'quantity': 3, 'gold': 12,
    }, fishers
    open_adventure(browser)
    browser.click('#encounterStop')
    browser.check("return !W.ship.target&&activeEncounter()?.id===arguments[0]", fishers['id'])
    close_adventure(browser)
    manual_passage(browser, {'x': fishers['x'], 'y': fishers['y'] + 96})
    browser.check("""return activeEncounter()?.id===arguments[0]&&!encounterDecision('trade').allowed&&!resolveEncounter('trade')
      &&W.adventureTraffic.events.some(event=>event.id===arguments[0]&&event.status==='active');""", fishers['id'])
    open_adventure(browser)
    browser.check("return $('encounterTrade').disabled&&$('encounterFeedback').textContent.includes('85')")
    close_adventure(browser)
    manual_passage(browser, fishers)
    save_and_reload(browser, game)
    browser.check("return activeEncounter()?.id===arguments[0]&&encounterDecision('trade').allowed", fishers['id'])
    open_adventure(browser)
    balance = browser.check("return !$('encounterTrade').disabled&&{gold:W.ship.gold,food:W.ship.inv.food}")
    browser.click('#encounterTrade')
    browser.check("""const [before,id]=arguments;
      return !activeEncounter()&&!resolveEncounter('trade')&&W.ship.gold===before.gold-12&&W.ship.inv.food===before.food+3
        &&W.adventureTraffic.events.some(event=>event.id===id&&event.status==='traded');""", balance, fishers['id'])
    close_adventure(browser)
    report('Pêcheurs après 280 unités réelles, refus hors portée, rencontre conservée en sauvegarde et achat unique de trois vivres')

    second = next_encounter(browser)
    coaster = second['encounter']
    assert 950 <= second['distance'] < 960, second
    assert coaster['id'] != fishers['id'], second
    assert {key: coaster['offer'][key] for key in ('direction', 'good', 'quantity', 'gold')} == {
        'direction': 'sell', 'good': 'wood', 'quantity': 3, 'gold': 24,
    }, coaster
    browser.js('stopCourse()')
    open_adventure(browser)
    unchanged = browser.check("return !$('encounterPass').disabled&&[W.ship.gold,W.ship.inv.wood]")
    browser.click('#encounterPass')
    browser.check("""const [before,id]=arguments;
      return !activeEncounter()&&!resolveEncounter('pass')&&!resolveEncounter('trade')
        &&W.adventureTraffic.events.some(event=>event.id===id&&event.status==='passed')
        &&W.ship.gold===before[0]&&W.ship.inv.wood===before[1];""", unchanged, coaster['id'])
    close_adventure(browser)
    save_and_reload(browser, game)
    browser.check("""const [first,second]=arguments;
      return !activeEncounter()&&W.adventureTraffic.events.some(event=>event.id===first&&event.status==='traded')
        && W.adventureTraffic.events.some(event=>event.id===second&&event.status==='passed');""", fishers['id'], coaster['id'])
    manual_passage(browser, {'x': coaster['x'] + 220, 'y': coaster['y']})
    browser.check("return !activeEncounter()&&W.adventureTraffic.events.length===2")
    report('Caboteur après 950 unités réelles, offre de bois distincte et passage sans échange ni recréation après rechargement')


def weather_and_forecast(browser):
    result = browser.check("""init('premiers-vents');paused=true;
      const early=seaWeather(W.seed,0), beforeStart=seaWeather(W.seed,23), rows=[];
      if(early.id!==beforeStart.id||early.speedFactor!==beforeStart.speedFactor||early.speedFactor!==1)return false;
      for(let hour=24;hour<=140;hour++) {
        const sample=seaWeather(W.seed,hour);
        if(JSON.stringify(sample)!==JSON.stringify(seaWeather(W.seed,hour))||!sample.label
          ||!Number.isFinite(sample.speedFactor)||sample.speedFactor<=0
          ||sample.nextChange<=hour||sample.nextChange-hour>12)return false;
        rows.push({hour,...sample});
      }
      const weather=rows.find(row=> row.speedFactor!==early.speedFactor);
      if(!weather)return false;
      W.time=0;const calmSpeed=navigationSpeed();W.time=weather.hour;
      const speed=navigationSpeed(), from={x:W.ship.x,y:W.ship.y};
      if(!setCourse({x:from.x-100,y:from.y}))return false;
      advanceNavigation(.5);render();
      if(Math.abs(speed/calmSpeed-weather.speedFactor)>.00001||Math.abs(dist(from,W.ship)-speed*.5)>.001
        ||!$('mapWeather').textContent.includes(weather.label))return false;
      return {weather,speed,calmSpeed,changes:new Set(rows.map(row=>row.id)).size};""")
    assert result['changes'] > 1, result
    report('Météo reproductible, mer stable au premier jour, affichage local et déplacement influencés par la phase')

    estimate = browser.check("""init('premiers-vents');paused=true;
      const hours=Array.from({length:110},(_,i)=>24+i);
      const boundary=hours.find(hour=>seaWeather(W.seed,hour).speedFactor!==seaWeather(W.seed,hour+1).speedFactor);
      if(!Number.isFinite(boundary))return false;
      W.time=boundary;W.captain.skills.navigation=67;
      W.ship.deckPosition={...stations.chart.access};deckView='chart';
      const target={name:'Essai de météo',x:W.ship.x-230,y:W.ship.y};
      const state=JSON.stringify(W), forecast=forecastVoyage([target]), preview=previewVoyage([target]);
      if(!forecast||JSON.stringify(W)!==state||!setCourse(target))return false;
      let elapsed=0;const hoursPerTick=CONFIG.tickMs/1000;
      while(W.ship.target&&elapsed<60){advanceNavigation(.125);elapsed+=.125;if(elapsed%hoursPerTick===0)tick()}
      if(W.ship.target||W.time<=boundary||dist(target,W.ship)>.001)return false;
      return {elapsed,seconds:forecast.seconds,preview:preview.seconds,previous:seaWeather(W.seed,boundary).id,
        now:seaWeather().id};""")
    assert abs(estimate['elapsed'] - estimate['seconds']) <= .126, estimate
    assert abs(estimate['seconds'] - estimate['preview']) > .02, estimate
    report('Prévision avancée conforme au mouvement réel lors d’un changement de phase, estimation simple à vitesse courante')


def mobile(browser, screenshots):
    browser.cdp('Emulation.setDeviceMetricsOverride', width=390, height=844, deviceScaleFactor=2, mobile=True)
    browser.cdp('Emulation.setTouchEmulationEnabled', enabled=True, maxTouchPoints=1)
    browser.js("init('premiers-vents');paused=true")
    open_adventure(browser)
    x, y = browser.check("""const dialog=$('adventuresDialog'), bounds=dialog.getBoundingClientRect();
      const action=$('adventureStart');action.scrollIntoView({block:'center'});const button=action.getBoundingClientRect();
      return innerWidth===390&&bounds.left>=0&&bounds.right<=innerWidth&&dialog.scrollWidth<=dialog.clientWidth+1&&
        [button.left+button.width/2,button.top+button.height/2];""")
    touch(browser, x, y)
    wreck = browser.wait("return W.adventure.stage==='wreck'&&adventureDestination()")
    if screenshots:
        SCREENSHOTS.mkdir(parents=True, exist_ok=True)
        browser.js("$('adventuresDialog').scrollTop=0")
        browser.image(SCREENSHOTS / 'adventure-mobile.png')
    close_adventure(browser)
    browser.check("""return $('mapAdventure').checkVisibility()&&$('mapWeather').checkVisibility()&&
      map.getBoundingClientRect().right<=innerWidth;""")
    x, y = manual_chart_coordinates(browser, wreck['x'], wreck['y'])
    touch(browser, x, y)
    browser.wait("return W.ship.target?.manual===true&&dist(W.ship,W.ship.target)<=MANUAL_COURSE_RANGE+.001")
    browser.cdp('Emulation.clearDeviceMetricsOverride')
    browser.cdp('Emulation.setTouchEmulationEnabled', enabled=False)
    report('À 390 × 844, acceptation de l’aventure et tracé manuel par de vrais appuis en émulation tactile')


def touch(browser, x, y):
    browser.cdp('Input.dispatchTouchEvent', type='touchStart', touchPoints=[{'x': x, 'y': y}])
    browser.cdp('Input.dispatchTouchEvent', type='touchEnd', touchPoints=[])


def main():
    parser = argparse.ArgumentParser(description='Vérifie les aventures, rencontres et la météo d’Archipel v0.10 dans Chromium.')
    parser.add_argument('--game', type=Path, default=ROOT / 'index.html')
    parser.add_argument('--screenshots', action='store_true', help='Recrée la capture de l’aventure sur mobile.')
    options = parser.parse_args()
    game = options.game.resolve()
    with tempfile.TemporaryDirectory() as work, Chromium() as browser:
        browser.cdp('Network.enable')
        browser.cdp('Network.emulateNetworkConditions', offline=True, latency=0, downloadThroughput=0, uploadThroughput=0)
        migrate_archipel_092(browser, game, Path(work))
        deterministic_wreck(browser)
        treasure_walk(browser, game)
        maritime_encounters(browser, game)
        weather_and_forecast(browser)
        mobile(browser, options.screenshots)
        errors = browser.severe_errors()
        assert not errors, errors
        browser.check("return !navigator.onLine&&!performance.getEntriesByType('resource').some(entry=>/^https?:/.test(entry.name))")
        report('Parcours local hors ligne, aucune ressource HTTP(S) chargée ni erreur JavaScript')


if __name__ == '__main__':
    main()
