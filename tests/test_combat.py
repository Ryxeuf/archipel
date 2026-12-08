import argparse
from pathlib import Path
import subprocess
import tempfile

from chromium_driver import Chromium
from test_adventures import manual_chart_click, manual_chart_coordinates, manual_passage, save_and_reload, touch
from test_expedition import DESTINATION, MISSION, ROOT, SCREENSHOTS, advance, close_dialog, open_missions


def report(message):
    print(f'OK · {message}', flush=True)


def migrate_archipel_010(browser, game, scratch):
    previous_game = scratch / 'archipel-0.10.html'
    previous_game.write_bytes(subprocess.check_output(['git', 'show', 'v0.10:index.html'], cwd=ROOT))
    browser.go(previous_game)
    original = browser.check(f"""if(CONFIG.version!=='0.10')return false;
      paused=true;W.time=11;W.ship.gold=224;
      W.captain.skills.navigation=67;W.captain.experience.navigation=2.5;
      recordMarketObservation(island('p0'));
      function finishCourse() {{
        for(let i=0;i<1000&&W.ship.target;i++)advanceNavigation(.25);
        return !W.ship.target;
      }}
      if(!startAdventure()||!setCourse(adventureDestination())||!finishCourse()||!recoverWreck()
        ||!setCourse(island('p0'))||!finishCourse())return false;
      setRole(W.captain.id,'rest');
      const mentor=makeSailor('camille','camille');mentor.role='rest';mentor.skills.fishing=65;mentor.experience={{fishing:3}};
      W.ship.sailors=[mentor];syncCrew();
      if(!startTraining(mentor.id,W.captain.id,'fishing'))return false;
      tick();acceptMaritimeMission(MARITIME_MISSION_ID);
      W.ship.deckPosition={{...stations.chart.access}};deckView='chart';
      const stop={DESTINATION};voyageAddStop(stop.id);voyageStart();advanceNavigation(4);reveal();
      save(false);return JSON.parse(localStorage.getItem(KEY));""")
    assert 'combat' not in original and original['adventure']['stage'] == 'treasure'
    assert original['training']['hours'] == 1 and original['voyage']['status'] == 'underway'
    browser.check("return !!localStorage.getItem('archipel-mvp-v7')&&!localStorage.getItem('archipel-mvp-v8')")
    browser.go(game)
    version, title, mode, key = browser.js('return [CONFIG.version,document.title,uiMode,KEY]')
    assert tuple(map(int,version.split('.'))) >= (0,11) and mode=='play' and title.endswith(f'— {version}'), (version, title, mode, key)
    restored = browser.js(f"""paused=true;
      return {{captain:W.captain.skills, role:W.captain.role, experience:W.captain.experience,
        training:W.training, gold:W.ship.gold, cap:W.ship.target?.portId, route:W.ship.target?.route,
        stops:W.voyage.stops, mission:{MISSION}.status, time:W.time, sailorXP:members()[0].experience.fishing,
        market:W.economy.observations.p0?.t, adventure:W.adventure, encounterStatuses:W.adventureTraffic.events.map(event=>event.status),
        combat:W.combat?.stage, saved:!!localStorage.getItem(KEY)}};""")
    assert restored == {
        'captain': original['captain']['skills'], 'role': original['captain']['role'], 'experience': original['captain']['experience'],
        'training': original['training'], 'gold': original['ship']['gold'], 'cap': original['ship']['target']['portId'], 'route': True,
        'stops': original['voyage']['stops'], 'mission': 'in_progress', 'time': original['time'], 'sailorXP': 3,
        'market': 11, 'adventure': original['adventure'],
        'encounterStatuses': [event['status'] for event in original['adventureTraffic']['events']],
        'combat': 'available', 'saved': True,
    }, restored
    report(f'Migration du tag v0.10 vers {key.rsplit("-",1)[-1]} avec indice de l’épave, rencontres, acquis, formation et itinéraire conservés')


def procedural_target(browser):
    samples = browser.check("""const order=[];
      for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++)order.push([x,y]);
      function sample(seed,sectors) {
        init(seed);paused=true;
        if(W.combat.stage!=='available'||combatDestination()||!combatDecision('accept').allowed
          ||W.combat.enemyHull!==84||W.combat.round!==0||W.combat.reward!==85)return null;
        for(const [x,y] of sectors)generate(x,y);
        const seen=Object.keys(W.seen).sort().join(), fog=Object.keys(W.cells).sort().join();
        if(!takeCombatAction('accept')||takeCombatAction('accept')||W.combat.stage!=='tracking')return null;
        const target=combatDestination(), start=island('p0');
        if(!target||!Number.isFinite(target.x)||!Number.isFinite(target.y)||island(target.id)
          ||dist(start,target)<310||dist(start,target)>410||combatDecision('engage').allowed||takeCombatAction('engage')
          ||Object.keys(W.seen).sort().join()!==seen||Object.keys(W.cells).sort().join()!==fog)return null;
        return [target.id,target.x,target.y,target.name];
      }
      const result=[];
      for(const seed of ['premiers-vents','îles-du-sud','contre-courant']) {
        const direct=sample(seed,order), reverse=sample(seed,[...order].reverse());
        if(!direct||JSON.stringify(reverse)!==JSON.stringify(direct))return false;
        result.push(direct);
      }
      return result;""")
    assert len({(sample[1], sample[2]) for sample in samples}) == 3, samples
    report('Signalement déterministe pour trois graines, à 310–410 unités, sans dévoiler la brume')


def open_combat(browser):
    if not browser.js("return $('combatDialog').open"):
        open_missions(browser)
        browser.click('#openCombat')
        browser.wait("return $('combatDialog').open")


def close_combat(browser):
    if browser.js("return $('combatDialog').open"):
        close_dialog(browser, 'combatDialog')


def check_round(browser, stage, round_number, enemy, hull, gold):
    state = browser.js('return [W.combat.stage,W.combat.round,W.combat.enemyHull,W.ship.hp,W.ship.gold]')
    assert state == [stage, round_number, enemy, hull, gold], state


def engage_from_port_libre(browser):
    browser.js("init('premiers-vents');paused=true;window.testHourProgress=0;window.adventureFractionalHour=0")
    browser.check("return setCourse({x:W.ship.x-100,y:W.ship.y})")
    advance(browser)
    browser.check("return !docked()&&!combatDecision('accept').allowed&&!takeCombatAction('accept')")
    browser.click('#mapHome')
    assert advance(browser)['port'] == 'p0'
    open_combat(browser)
    browser.check("return !$('combatAccept').disabled&&W.combat.stage==='available'")
    browser.click('#combatAccept')
    destination = browser.check("""return W.combat.stage==='tracking'&&!$('combatAccept').checkVisibility()
      &&$('combatCourse').disabled&&W.combat.target&&combatDestination();""")
    close_combat(browser)
    browser.check("""const disembark=[...$('context').querySelectorAll('button')].find(button=>button.textContent==='Débarquer au port');
      if(!disembark)return false;disembark.click();
      return scene==='p0'&&!takeCombatAction('engage')&&combatDecision('engage').message.includes('bord');""")
    browser.click('#return')
    browser.wait('return !scene && chartVisible()')
    browser.check("""return $('mapCombat').checkVisibility()&&$('combatBearing').checkVisibility()
      && !shipCapability(NAV_CAPS.autoCourse).allowed&&!setCourse(arguments[0])
      && !setCourse({x:arguments[0].x,y:arguments[0].y})&&!W.ship.target;""", destination)
    manual_chart_click(browser, destination['x'], destination['y'])
    advance(browser)
    staging = browser.check("""const destination=arguments[0], dx=W.ship.x-destination.x, dy=W.ship.y-destination.y;
      const distance=Math.hypot(dx,dy);
      return distance>13&&{x:destination.x+dx/distance*13,y:destination.y+dy/distance*13};""", destination)
    manual_passage(browser, staging)
    browser.check("return !W.ship.target&&dist(W.ship,combatDestination())>12&&!takeCombatAction('engage')")
    browser.check("""const target=combatDestination();
      if(!setCourse({x:target.x,y:target.y}))return false;
      advanceNavigation(.25);
      return W.ship.target?.manual&&dist(W.ship,target)<12&&!takeCombatAction('engage');""")
    advance(browser)
    browser.check("""const hp=W.ship.hp;W.ship.hp=15;
      const denied=!W.ship.target&&!scene&&!combatDecision('engage').allowed&&!takeCombatAction('engage');
      W.ship.hp=hp;return denied&&combatDecision('engage').allowed;""")
    open_combat(browser)
    browser.check("return !$('combatEngage').disabled")
    browser.click('#combatEngage')
    check_round(browser, 'engaged', 0, 84, 100, 120)
    report('Départ novice par caps manuels. L’engagement demande la portée de 12 unités, l’arrêt et plus de 15 % de coque')


def victory_and_exclusivity(browser, game):
    browser.click('#combatGuard')
    check_round(browser, 'engaged', 1, 70, 95, 120)
    close_combat(browser)
    saved = browser.check("""const before={x:W.ship.x,y:W.ship.y,wood:W.ship.inv.wood};
      const denied=!setCourse({x:W.ship.x+30,y:W.ship.y})&&!setCourse(island('p0'));
      advanceNavigation(10);repair();
      return denied&&!W.ship.target&&dist(W.ship,before)===0&&W.ship.hp===95&&W.ship.inv.wood===before.wood&&before;""")
    save_and_reload(browser, game)
    check_round(browser, 'engaged', 1, 70, 95, 120)
    browser.check("return !W.ship.target&&dist(W.ship,arguments[0])<.001&&W.ship.inv.wood===arguments[0].wood", saved)
    report('Garde à −14 et −5 de coque, cap et réparation bloqués, reprise du premier tour après rechargement')

    open_combat(browser)
    browser.click('#combatPress')
    check_round(browser, 'engaged', 2, 42, 81, 120)
    browser.check("""const carpenter=makeSailor('combat-repair-test','combat-repair-test');
      carpenter.role='repair';carpenter.work=3;W.ship.sailors.push(carpenter);syncCrew();
      const wood=W.ship.inv.wood;tick();
      W.ship.sailors.pop();syncCrew();
      return W.ship.hp===81&&W.ship.inv.wood===wood&&carpenter.work===3;""")
    browser.click('#combatPress')
    check_round(browser, 'engaged', 3, 14, 67, 120)
    browser.click('#combatPress')
    check_round(browser, 'victory', 4, 0, 67, 205)
    browser.check("""return W.combat.reward===85&&dist(W.ship,arguments[0])<.001&&W.ship.inv.wood===arguments[0].wood
      &&!combatDestination()&&!takeCombatAction('press')&&!takeCombatAction('guard')&&!takeCombatAction('engage');""", saved)
    close_combat(browser)
    save_and_reload(browser, game)
    check_round(browser, 'victory', 4, 0, 67, 205)
    browser.check("return !takeCombatAction('press')&&!takeCombatAction('engage')&&W.ship.gold===205")
    report('Pression à −28 et −14 si l’autre navire reste en combat, pas de riposte au dernier tour et 85 PO versées une seule fois')


def start_new_engagement(browser):
    destination = browser.check("""init('premiers-vents');paused=true;window.adventureFractionalHour=0;
      return takeCombatAction('accept')&&combatDestination();""")
    arrival = manual_passage(browser, destination)
    assert arrival['distance'] >= 310 and arrival['legs'] >= 2, arrival
    browser.check("return combatDecision('engage').allowed&&takeCombatAction('engage')")


def retreat(browser, game):
    start_new_engagement(browser)
    open_combat(browser)
    browser.click('#combatGuard')
    before = browser.js('return {x:W.ship.x,y:W.ship.y,inv:W.ship.inv,gold:W.ship.gold,hp:W.ship.hp}')
    browser.click('#combatRetreat')
    check_round(browser, 'retreated', 1, 70, 95, 120)
    browser.check("""const saved=arguments[0];return dist(saved,W.ship)===0&&W.ship.hp===saved.hp
      &&!W.ship.target&&GOODS.every(good=>saved.inv[good]===W.ship.inv[good])
      &&W.ship.gold===saved.gold&&!takeCombatAction('retreat')&&!takeCombatAction('press');""", before)
    close_combat(browser)
    save_and_reload(browser, game)
    check_round(browser, 'retreated', 1, 70, 95, 120)
    browser.check("return dist(W.ship,arguments[0])===0&&setCourse({x:W.ship.x+30,y:W.ship.y})", before)
    advance(browser)
    browser.check("return Math.abs(dist(W.ship,arguments[0])-30)<.001", before)
    report('Fuite volontaire persistante, sans déplacement ni pertes, puis retour au cap manuel')


def defeat(browser, game):
    for starting_gold in (120, 7):
        start_new_engagement(browser)
        position = browser.check("W.ship.hp=16;W.ship.gold=arguments[0];return {x:W.ship.x,y:W.ship.y};", starting_gold)
        open_combat(browser)
        browser.click('#combatPress')
        check_round(browser, 'defeat', 1, 56, 15, max(0, starting_gold - 20))
        browser.check("return dist(W.ship,arguments[0])===0&&!takeCombatAction('press')&&!takeCombatAction('engage')", position)
        close_combat(browser)
    save_and_reload(browser, game)
    check_round(browser, 'defeat', 1, 56, 15, 0)
    browser.check("return !takeCombatAction('press')&&W.ship.gold===0&&setCourse(island('p0'))")
    report('Défaite à 15 % de coque et perte unique jusqu’à 20 PO, avec retour de sécurité possible')


def touch_button(browser, button):
    x, y = browser.check("""const button=$(arguments[0]);button.scrollIntoView({block:'center'});
      const box=button.getBoundingClientRect();return !button.disabled&&button.checkVisibility()&&
        [box.left+box.width/2,box.top+box.height/2];""", button)
    touch(browser, x, y)


def mobile(browser, screenshots):
    browser.cdp('Emulation.setDeviceMetricsOverride', width=390, height=844, deviceScaleFactor=2, mobile=True)
    browser.cdp('Emulation.setTouchEmulationEnabled', enabled=True, maxTouchPoints=1)
    browser.js("init('premiers-vents');paused=true;window.adventureFractionalHour=0")
    open_combat(browser)
    browser.check("""const dialog=$('combatDialog'), bounds=dialog.getBoundingClientRect();
      return innerWidth===390&&bounds.left>=0&&bounds.right<=innerWidth&&dialog.scrollWidth<=dialog.clientWidth+1;""")
    touch_button(browser, 'combatAccept')
    destination = browser.wait("return W.combat.stage==='tracking'&&combatDestination()")
    close_combat(browser)
    x, y = manual_chart_coordinates(browser, destination['x'], destination['y'])
    touch(browser, x, y)
    browser.wait("return W.ship.target?.manual===true&&dist(W.ship,W.ship.target)<=MANUAL_COURSE_RANGE+.001")
    advance(browser)
    manual_passage(browser, destination)
    open_combat(browser)
    touch_button(browser, 'combatEngage')
    browser.wait("return W.combat.stage==='engaged'&&$('combatGuard').checkVisibility()")
    touch_button(browser, 'combatGuard')
    check_round(browser, 'engaged', 1, 70, 95, 120)
    if screenshots:
        SCREENSHOTS.mkdir(parents=True, exist_ok=True)
        browser.js("$('combatDialog').scrollTop=0")
        browser.image(SCREENSHOTS / 'combat-mobile.png')
    close_combat(browser)
    browser.cdp('Emulation.clearDeviceMetricsOverride')
    browser.cdp('Emulation.setTouchEmulationEnabled', enabled=False)
    report('À 390 × 844, acceptation, cap manuel, engagement et garde pilotés par des appuis tactiles émulés')


def main():
    parser = argparse.ArgumentParser(description='Vérifie le combat naval d’Archipel v0.11 dans Chromium.')
    parser.add_argument('--game', type=Path, default=ROOT / 'index.html')
    parser.add_argument('--screenshots', action='store_true', help='Recrée la capture de combat sur mobile.')
    options = parser.parse_args()
    game = options.game.resolve()
    with tempfile.TemporaryDirectory() as work, Chromium() as browser:
        browser.cdp('Network.enable')
        browser.cdp('Network.emulateNetworkConditions', offline=True, latency=0, downloadThroughput=0, uploadThroughput=0)
        migrate_archipel_010(browser, game, Path(work))
        procedural_target(browser)
        engage_from_port_libre(browser)
        victory_and_exclusivity(browser, game)
        retreat(browser, game)
        defeat(browser, game)
        mobile(browser, options.screenshots)
        errors = browser.severe_errors()
        assert not errors, errors
        browser.check("return !navigator.onLine&&!performance.getEntriesByType('resource').some(entry=>/^https?:/.test(entry.name))")
        report('Parcours local hors ligne, aucune ressource HTTP(S) chargée ni erreur JavaScript')


if __name__ == '__main__':
    main()
