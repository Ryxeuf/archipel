import argparse
import json
from pathlib import Path
import subprocess
import tempfile
import time

from chromium_driver import Chromium
from test_adventures import save_and_reload, touch
from test_expedition import DESTINATION, MISSION, ROOT, SCREENSHOTS, close_dialog, open_missions


def report(message):
    print(f'OK · {message}', flush=True)


def old_game(scratch, version):
    legacy = scratch / f'archipel-{version}.html'
    legacy.write_bytes(subprocess.check_output(['git', 'show', f'v{version}:index.html'], cwd=ROOT))
    return legacy


def active_world_from_v012(browser, game, scratch):
    browser.go(old_game(scratch, '0.12'))
    previous = browser.check(f"""if(CONFIG.version!=='0.12')return false;
      init('premiers-vents');paused=true;W.time=11;W.ship.gold=224;
      W.ship.inv={{wood:24,food:20,iron:2,planks:4,fasteners:2}};
      W.captain.skills.navigation=67;W.captain.experience.navigation=2.5;
      recordMarketObservation(island('p0'));
      function finishCourse() {{
        for(let i=0;i<1000&&W.ship.target;i++)advanceNavigation(.25);
        return !W.ship.target;
      }}
      if(!startAdventure()||!setCourse(adventureDestination())||!finishCourse()||!recoverWreck()
        ||!setCourse(island('p0'))||!finishCourse())return false;
      if(!takeCombatAction('accept')||!setCourse(combatDestination())||!finishCourse()
        ||!takeCombatAction('engage'))return false;
      for(let i=0;i<3;i++)if(!takeCombatAction('press'))return false;
      if(W.combat.stage!=='victory'||!setCourse(island('p0'))||!finishCourse())return false;
      setRole(W.captain.id,'rest');
      const mentor=makeSailor('camille','camille');mentor.role='rest';mentor.skills.fishing=65;mentor.experience={{fishing:3}};
      W.ship.sailors=[mentor];syncCrew();
      if(!startConstruction('cargo')||!startTraining(mentor.id,W.captain.id,'fishing'))return false;
      tick();tick();
      if(!acceptMaritimeMission(MARITIME_MISSION_ID))return false;
      W.ship.deckPosition={{...stations.chart.access}};deckView='chart';
      const stop={DESTINATION};
      if(!voyageAddStop(stop.id)||!voyageStart())return false;
      advanceNavigation(4);reveal();save(false);return JSON.parse(localStorage.getItem(KEY));""")
    assert previous['combat']['stage'] == 'victory' and previous['adventure']['stage'] == 'treasure'
    assert previous['ship']['construction']['order']['hours'] == 2 and previous['training']['hours'] == 2
    assert previous['voyage']['status'] == 'underway' and previous['missions'][0]['status'] == 'in_progress'
    browser.check("return !!localStorage.getItem('archipel-mvp-v9')&&!localStorage.getItem('archipel-mvp-v10')")
    browser.go(game)
    version, title, mode, key = browser.js('return [CONFIG.version,document.title,uiMode,KEY]')
    assert tuple(map(int,version.split('.'))) >= (0,13) and mode=='play' and key=='archipel-mvp-v10' and title.endswith(f'— {version}'), (version, title, mode, key)
    browser.js('paused=true;render()')
    check_mixed_world(browser, previous)
    browser.check("return !!localStorage.getItem(KEY)&&!localRecoveryRaw()")
    report('Migration du véritable tag v0.12 avec opération au chantier, victoire, indice, livraison, formation et cap simultanés')
    return previous


def check_mixed_world(browser, previous):
    current = browser.js(f"""return {{ship:{{gold:W.ship.gold,hp:W.ship.hp,inv:W.ship.inv,construction:W.ship.construction,
        cap:W.ship.target?.portId}}, adventure:W.adventure, combat:W.combat, training:W.training,
        captain:W.captain.skills, experience:W.captain.experience, voyage:W.voyage,
        market:W.economy.observations.p0?.t, mission:{MISSION}.status, time:W.time}};""")
    ship = previous['ship']
    assert current == {
        'ship': {**{key: ship[key] for key in ('gold', 'hp', 'inv', 'construction')}, 'cap': ship['target']['portId']},
        **{key: previous[key] for key in ('adventure', 'combat', 'training', 'voyage', 'time')},
        'captain': previous['captain']['skills'], 'experience': previous['captain']['experience'],
        'market': previous['economy']['observations']['p0']['t'], 'mission': 'in_progress',
    }, current


def check_overview(browser):
    browser.check(f"""const overview=$('missionOverview'), mission={MISSION}, destination=missionDestination(mission);
      if(!overview?.checkVisibility()||!$('activityOverviewList')?.checkVisibility())return false;
      const row=kind=>overview.querySelector('[data-activity-kind='+kind+']')?.textContent||'';
      const contract=row('contract'), adventure=row('adventure'), patrol=row('patrol'), construction=row('construction');
      const voyage=row('voyage'), order=W.ship.construction.order, stage=W.adventure.treasure;
      return contract.includes(mission.title)&&contract.includes(destination.name)&&contract.includes(String(W.ship.inv.wood))
        &&contract.includes(String(mission.objectives[0].quantity))
        &&adventure.includes(ADVENTURE_TITLE)&&adventure.includes(stage.name)
        &&!patrol&&!$('activityPatrol')&&W.combat.stage==='victory'
        &&construction.includes(SHIP_HULLS[order.hullId].label)&&construction.includes(island(order.portId).name)
        &&construction.includes(String(order.hours))&&voyage.includes(W.voyage.stops.length?island(W.voyage.stops[0]).name:'');""")


def overview_with_shortcuts(browser, game, previous):
    open_missions(browser)
    check_overview(browser)
    for link, dialog in [('#activityAdventure', 'adventuresDialog'), ('#activityConstruction', 'constructionDialog')]:
        browser.click(link)
        browser.wait('return $(arguments[0]).open', dialog)
        if dialog == 'constructionDialog':
            browser.check("return $('constructionOrderStatus').textContent.includes('Port-Libre')&&$('cancelConstruction').disabled")
        close_dialog(browser, dialog)
        open_missions(browser)
        check_overview(browser)
    close_dialog(browser, 'missionsDialog')
    check_mixed_world(browser, previous)
    save_and_reload(browser, game)
    check_mixed_world(browser, previous)
    open_missions(browser)
    check_overview(browser)
    close_dialog(browser, 'missionsDialog')
    report('Quatre activités actives dans le tableau, victoire conservée à part et état identique après rechargement')


def patrol_overview(browser):
    browser.js("init('premiers-vents');paused=true")
    open_missions(browser)
    browser.check("""return $('activityOverviewGuide').checkVisibility()&&$('activityOverviewGuide').textContent.includes('Port-Libre')
      && !$('activityOverviewList').checkVisibility();""")
    close_dialog(browser, 'missionsDialog')
    browser.check("return takeCombatAction('accept')")
    open_missions(browser)
    browser.check("""const row=$('missionOverview').querySelector('[data-activity-kind=patrol]');
      return row?.textContent.includes(COMBAT_TITLE)&&row.textContent.includes(combatDestination().name)
        && $('activityPatrol').checkVisibility();""")
    browser.click('#activityPatrol')
    browser.wait("return $('combatDialog').open&&W.combat.stage==='tracking'")
    close_dialog(browser, 'combatDialog')
    report('Indications de départ à Port-Libre puis raccourci direct vers une patrouille active')


def mobile_overview(browser, screenshots):
    browser.cdp('Emulation.setDeviceMetricsOverride', width=390, height=844, deviceScaleFactor=2, mobile=True)
    browser.cdp('Emulation.setTouchEmulationEnabled', enabled=True, maxTouchPoints=1)
    open_missions(browser)
    check_overview(browser)
    if screenshots:
        SCREENSHOTS.mkdir(parents=True, exist_ok=True)
        browser.js("$('missionsDialog').scrollTop=0")
        browser.image(SCREENSHOTS / 'consolidation-mobile.png')
    x, y = browser.check("""const dialog=$('missionsDialog'), bounds=dialog.getBoundingClientRect();
      const button=$('activityAdventure');button.scrollIntoView({block:'center'});
      const action=button.getBoundingClientRect();
      return innerWidth===390&&bounds.left>=0&&bounds.right<=innerWidth&&dialog.scrollWidth<=dialog.clientWidth+1&&
        [action.left+action.width/2,action.top+action.height/2];""")
    touch(browser, x, y)
    browser.wait("return $('adventuresDialog').open&&W.adventure.stage==='treasure'")
    close_dialog(browser, 'adventuresDialog')
    browser.cdp('Emulation.clearDeviceMetricsOverride')
    browser.cdp('Emulation.setTouchEmulationEnabled', enabled=False)
    report('Tableau lisible à 390 × 844 et raccourci vers le journal d’aventure activé par un appui tactile émulé')


def recovery_fixture(browser, scratch):
    browser.go(old_game(scratch, '0.11'))
    raw = browser.check("""if(KEY!=='archipel-mvp-v8')return false;
      init('ancienne-partie-à-reprendre');paused=true;W.time=11;W.ship.gold=357;
      W.ship.inv.wood=16;W.captain.skills.navigation=61;recordMarketObservation(island('p0'));
      if(!startAdventure())return false;
      save(false);return localStorage.getItem(KEY);""")
    storage_page = scratch / 'stockage.html'
    storage_page.write_text('<!doctype html><meta charset="utf-8"><title>Fixture de stockage</title>', encoding='utf-8')
    return raw, storage_page


def autosave_on_background(browser):
    browser.check("""paused=true;
      save(false);
      const before=W.ship.gold;
      const background=()=>document.dispatchEvent(new Event('visibilitychange'));
      Object.defineProperty(document,'visibilityState',{configurable:true,value:'hidden'});
      try {
        W.ship.gold+=1;
        background();
        const updated=localStorage.getItem(KEY);
        if(JSON.parse(updated).ship.gold!==before+1)return false;
        const changedElsewhere=updated+'\\n';
        localStorage.setItem(KEY,changedElsewhere);
        W.ship.gold+=1;
        background();
        const preserved=localStorage.getItem(KEY)===changedElsewhere;
        localStorage.setItem(KEY,updated);
        return preserved;
      } finally {
        delete document.visibilityState;
      }""")
    report('Le passage en arrière-plan sauvegarde la partie et laisse intacte une clé modifiée depuis le dernier instantané')


def recover_legacy_without_current(browser, game, scratch):
    valid, storage_page = recovery_fixture(browser, scratch)
    bad = '{"ancienne-partie-interrompue":'
    browser.go(storage_page)
    browser.js("""localStorage.removeItem('archipel-mvp-v10');localStorage.removeItem('archipel-mvp-v10-recovery');
      localStorage.setItem('archipel-mvp-v9',arguments[0]);localStorage.setItem('archipel-mvp-v8',arguments[1]);""", bad, valid)
    browser.go(game)
    browser.check("""paused=true;
      return W.seed==='ancienne-partie-à-reprendre'&&localRecoveryRaw()===arguments[0]
        &&localStorage.getItem(KEY+'-recovery')===arguments[0]&&localStorage.getItem('archipel-mvp-v9')===arguments[0];""", bad)
    report('Sans sauvegarde courante, une ancienne sauvegarde illisible est préservée et la génération valide suivante est reprise')


def corrupt_current_and_legacy(browser, game, scratch):
    valid, storage_page = recovery_fixture(browser, scratch)
    corrupted = '{"navire": "sauvegarde v10 incomplète à archiver 🔧",  \n'
    invalid_legacy = '{"stats":{},"ship":{"gold":9999}}'
    browser.go(storage_page)
    browser.check("""const [valid, newest, legacy]=arguments;
      localStorage.setItem('archipel-mvp-v8',valid);
      localStorage.setItem('archipel-mvp-v9',legacy);
      localStorage.setItem('archipel-mvp-v10',newest);
      localStorage.removeItem('archipel-mvp-v10-recovery');
      return localStorage.getItem('archipel-mvp-v10')===newest;""", valid, corrupted, invalid_legacy)
    browser.go(game)
    browser.js('paused=true;render()')
    browser.check("""const [legacy, corrupt, badLegacy]=arguments, before=JSON.parse(legacy), current=JSON.parse(localStorage.getItem(KEY));
      return W.seed===before.seed&&W.ship.gold===357&&W.ship.inv.wood===16&&W.time===11
        &&W.captain.skills.navigation===61&&W.adventure.stage==='wreck'&&current.seed===before.seed
        && localRecoveryRaw()===corrupt&&localStorage.getItem(KEY+'-recovery')===corrupt
        && localStorage.getItem('archipel-mvp-v9')===badLegacy&&localStorage.getItem('archipel-mvp-v8')===legacy
        && !!localRecoveryMessage()?.trim();""", valid, corrupted, invalid_legacy)
    browser.go(game)
    browser.check("""paused=true;
      return W.seed==='ancienne-partie-à-reprendre'&&W.ship.gold===357&&localRecoveryRaw()===arguments[0]
        && localStorage.getItem(KEY+'-recovery')===arguments[0];""", corrupted)
    report('Deux générations invalides ignorées, reprise depuis une vraie v0.11 et archive v10 brute conservée au rechargement')
    return corrupted, storage_page


def export_recovery(browser, scratch, corrupted):
    browser.cdp('Browser.setDownloadBehavior', behavior='allow', downloadPath=str(scratch))
    before = set(scratch.iterdir())
    browser.click('#playMenu')
    browser.js("$('saveTools').open=true")
    browser.check("return $('saveRecovery').checkVisibility()&&$('exportRecovery').checkVisibility()")
    browser.click('#exportRecovery')
    exported = None
    for _ in range(120):
        exported = next((path for path in scratch.iterdir() if path not in before and path.is_file() and not path.name.endswith('.crdownload')), None)
        if exported:
            break
        time.sleep(.025)
    assert exported and exported.read_bytes() == corrupted.encode('utf-8'), exported
    close_dialog(browser, 'gameMenuDialog')
    report('Archive de récupération téléchargeable sans modification des octets ni du contenu invalide')


def invalid_import_rollback(browser, scratch, corrupted):
    before = browser.js("save(false);return {raw:snapshot(),storage:localStorage.getItem(KEY),archive:localRecoveryRaw()}")
    altered = json.loads(before['raw'])
    altered['seed'] = 'fichier-invalide-qui-ne-doit-pas-remplacer-la-partie'
    altered['ship']['gold'] = 9999
    altered['playerScene'] = 'p0'
    altered['playerLocalPos'] = {'x': 99, 'y': 99}
    fixtures = [('import-tronque.json', '{"navire":'), ('import-coordonnees-invalides.json', json.dumps(altered))]
    browser.click('#playMenu')
    browser.js("$('saveTools').open=true")
    for filename, text in fixtures:
        fixture = scratch / filename
        fixture.write_text(text, encoding='utf-8')
        browser.js("$('saveTransferStatus').textContent=''")
        browser.open_file('#importSave', fixture)
        browser.wait("return /invalide|ne contient pas|refus/i.test($('saveTransferStatus').textContent)")
        after = browser.js("return {raw:snapshot(),storage:localStorage.getItem(KEY),archive:localRecoveryRaw()}")
        assert after == before and after['archive'] == corrupted, browser.js('return [W.seed,W.ship.gold]')
    close_dialog(browser, 'gameMenuDialog')
    report('Deux imports invalides refusés sans modifier la partie, l’enregistrement local ni son archive brute')


def preserve_existing_archive(browser, game, storage_page, archived):
    second = '{"seconde": "sauvegarde cassée à préserver",\n'
    browser.go(storage_page)
    browser.js("localStorage.setItem('archipel-mvp-v10',arguments[0])", second)
    browser.go(game)
    browser.check("""paused=true;
      return W.seed==='ancienne-partie-à-reprendre'&&W.ship.gold===357&&localRecoveryRaw()===arguments[0]
        &&localStorage.getItem(KEY)===arguments[0]&&localStorage.getItem(KEY+'-recovery')===arguments[1];""", second, archived)
    browser.click('#playMenu')
    browser.click('#playSave')
    browser.check("return localStorage.getItem(KEY)===arguments[0]&&localStorage.getItem(KEY+'-recovery')===arguments[1]", second, archived)
    close_dialog(browser, 'gameMenuDialog')
    report('Deux sauvegardes endommagées distinctes restent récupérables quand une première archive existe déjà')


def main():
    parser = argparse.ArgumentParser(description='Vérifie le suivi des activités et la récupération d’Archipel v0.13 dans Chromium.')
    parser.add_argument('--game', type=Path, default=ROOT / 'index.html')
    parser.add_argument('--screenshots', action='store_true', help='Recrée la capture du tableau de suivi sur mobile.')
    options = parser.parse_args()
    game = options.game.resolve()
    with tempfile.TemporaryDirectory() as work, Chromium() as browser:
        scratch = Path(work)
        browser.cdp('Network.enable')
        browser.cdp('Network.emulateNetworkConditions', offline=True, latency=0, downloadThroughput=0, uploadThroughput=0)
        previous = active_world_from_v012(browser, game, scratch)
        overview_with_shortcuts(browser, game, previous)
        mobile_overview(browser, options.screenshots)
        patrol_overview(browser)
        autosave_on_background(browser)
        recover_legacy_without_current(browser, game, scratch)
        corrupted, storage_page = corrupt_current_and_legacy(browser, game, scratch)
        export_recovery(browser, scratch, corrupted)
        invalid_import_rollback(browser, scratch, corrupted)
        preserve_existing_archive(browser, game, storage_page, corrupted)
        errors = browser.severe_errors()
        assert not errors, errors
        browser.check("return !navigator.onLine&&!performance.getEntriesByType('resource').some(entry=>/^https?:/.test(entry.name))")
        report('Parcours local hors ligne, aucune ressource HTTP(S) chargée ni erreur JavaScript')


if __name__ == '__main__':
    main()
