import argparse
from pathlib import Path
import subprocess
import tempfile

from chromium_driver import Chromium
from test_adventures import manual_passage, save_and_reload, touch
from test_expedition import DESTINATION, MISSION, ROOT, SCREENSHOTS, close_dialog, open_service


def report(message):
    print(f'OK · {message}', flush=True)


def migrate_archipel_011(browser, game, scratch):
    previous_game = scratch / 'archipel-0.11.html'
    previous_game.write_bytes(subprocess.check_output(['git', 'show', 'v0.11:index.html'], cwd=ROOT))
    browser.go(previous_game)
    original = browser.check(f"""if(CONFIG.version!=='0.11')return false;
      paused=true;W.time=11;W.ship.gold=224;
      W.ship.inv={{wood:14,food:20,iron:5}};W.ship.upgrades.cargo=1;W.ship.upgrades.sails=1;
      changeFitting('aft','reserve');W.captain.skills.navigation=67;W.captain.experience.navigation=2.5;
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
      setRole(W.captain.id,'rest');acceptMaritimeMission(MARITIME_MISSION_ID);
      W.ship.deckPosition={{...stations.chart.access}};deckView='chart';
      const stop={DESTINATION};voyageAddStop(stop.id);voyageStart();advanceNavigation(4);reveal();
      save(false);return JSON.parse(localStorage.getItem(KEY));""")
    assert 'construction' not in original['ship'] and original['combat']['stage'] == 'victory'
    assert original['adventure']['stage'] == 'treasure' and original['voyage']['status'] == 'underway'
    browser.check("return !!localStorage.getItem('archipel-mvp-v8')&&!localStorage.getItem('archipel-mvp-v9')")
    browser.go(game)
    version, title, mode, key = browser.js('return [CONFIG.version,document.title,uiMode,KEY]')
    assert tuple(map(int,version.split('.'))) >= (0,12) and mode=='play' and title.endswith(f'— {version}'), (version, title, mode, key)
    restored = browser.js(f"""paused=true;
      return {{captain:W.captain.skills, role:W.captain.role, experience:W.captain.experience, gold:W.ship.gold,
        cap:W.ship.target?.portId, route:W.ship.target?.route, stops:W.voyage.stops, mission:{MISSION}.status,
        market:W.economy.observations.p0?.t, adventure:W.adventure, combat:W.combat, loaded:load(), capacity:capacity(),
        inv:W.ship.inv, hp:W.ship.hp, fittings:W.ship.fittings, upgrades:W.ship.upgrades,
        hull:W.ship.construction?.hull, order:W.ship.construction?.order, saved:!!localStorage.getItem(KEY)}};""")
    old_ship = original['ship']
    assert restored == {
        'captain': original['captain']['skills'], 'role': original['captain']['role'], 'experience': original['captain']['experience'], 'gold': old_ship['gold'],
        'cap': old_ship['target']['portId'], 'route': True, 'stops': original['voyage']['stops'], 'mission': 'in_progress',
        'market': 11, 'adventure': original['adventure'], 'combat': original['combat'], 'loaded': sum(old_ship['inv'].values()) - 12,
        'capacity': 85, 'inv': {**old_ship['inv'], 'planks': 0, 'fasteners': 0}, 'hp': old_ship['hp'],
        'fittings': old_ship['fittings'], 'upgrades': old_ship['upgrades'], 'hull': 'standard', 'order': None, 'saved': True,
    }, restored
    report(f'Migration du tag v0.11 vers {key.rsplit("-",1)[-1]} avec victoire, indice de trésor, cale, réserve, améliorations et cap conservés')


def open_workshop(browser):
    browser.click('#playShip')
    browser.check("return deckVisible() && !$('workshopDialog').open")
    browser.click('[data-station="workshop"]')
    browser.wait("return $('workshopDialog').open&&sameDeckTile(W.ship.deckPosition,stations.workshop.access)")


def open_construction(browser):
    open_service(browser, 'yard', 'yardDialog')
    browser.click('#openConstruction')
    browser.wait("return $('constructionDialog').open")


def close_construction(browser):
    close_dialog(browser, 'constructionDialog')
    if browser.js("return $('yardDialog').open"):
        close_dialog(browser, 'yardDialog')


def workshop(browser):
    starting = browser.check("""init('premiers-vents');paused=true;
      W.ship.inv.wood=8;W.ship.inv.iron=4;render();
      return capacity()===65&&W.ship.construction.hull==='standard'&&!W.ship.construction.order
        &&W.ship.inv.planks===0&&W.ship.inv.fasteners===0&&!craftDecision('planks').allowed
        &&!craftPart('planks')&&{load:load(),gold:W.ship.gold};""")
    browser.js('paused=false;render()')
    open_workshop(browser)
    browser.js('paused=true;render()')
    for _ in range(4):
        browser.click('[data-craft-part="planks"]')
    for _ in range(2):
        browser.click('[data-craft-part="fasteners"]')
    browser.check("""const before=arguments[0], inventory=W.ship.inv;
      return !inventory.wood&&!inventory.iron&&inventory.planks===4&&inventory.fasteners===2
        && load()===before.load-6&&W.ship.gold===before.gold
        && !craftDecision('planks').allowed&&!craftPart('planks')&&!craftPart('unknown');""", starting)
    close_dialog(browser, 'workshopDialog')
    browser.click('#leaveDeck')
    browser.check("return !craftDecision('planks').allowed && !craftPart('fasteners') && chartVisible()")
    report('Atelier rejoint à pied. Quatre planches et deux attaches consomment huit bois, quatre fers et une place par pièce')


def start_cargo_order(browser):
    open_construction(browser)
    browser.check("return constructionDecision('cargo').allowed && W.ship.construction.hull==='standard'")
    gold = browser.js('return W.ship.gold')
    browser.click('[data-build-hull="cargo"]')
    browser.check("""const {construction,inv}=W.ship, order=construction.order;
      return order?.hullId==='cargo'&&order.portId==='p0'&&order.hours===0&&order.lastWorkedAt===W.time
        && !inv.planks&&!inv.fasteners && W.ship.gold===arguments[0]-45 && capacity()===65
        && !startConstruction('cargo')&&!startConstruction('cutter');""", gold)
    close_construction(browser)
    browser.check("""for(let i=0;i<3;i++)tick();
      return W.ship.construction.order.hours===3&&W.ship.construction.order.lastWorkedAt===W.time;""")
    report('Commande de coque de charge, débit unique de quatre planches, deux attaches et 45 PO, puis progression horaire')


def return_to_port_without_tick(browser, port_id):
    browser.check("""const port=island(arguments[0]);
      const target=port.id==='p0'?port:{x:port.x,y:port.y};
      if(!setCourse(target))return false;
      for(let i=0;i<1000&&W.ship.target;i++)advanceNavigation(.25);
      render();return servicePort()?.id===port.id;""", port_id)


def cargo_order_and_installation(browser, game):
    browser.check("""if(!setCourse({x:W.ship.x-70,y:W.ship.y}))return false;
      for(let i=0;i<30&&W.ship.target;i++)advanceNavigation(.25);
      tick();tick();return !docked()&&W.ship.construction.order.hours===3&&!cancelConstructionDecision().allowed;""")
    browser.js('paused=false;render()')
    open_workshop(browser)
    browser.click('#deckConstruction')
    browser.check("return $('constructionDialog').open&&$('constructionOrderStatus').textContent.includes('En attente')&&$('cancelConstruction').disabled")
    close_construction(browser)
    browser.click('#leaveDeck')
    browser.js('paused=true;render()')
    port = browser.check("return island('p1')")
    berth = manual_passage(browser, port)
    assert berth['port'] == 'p1', berth
    pending = browser.check("""tick();tick();const order=W.ship.construction.order;
      return order.hours===3&&!cancelConstructionDecision().allowed&&!cancelConstruction()&&order;""")
    save_and_reload(browser, game)
    restored = browser.js('return W.ship.construction.order')
    assert restored == pending, (restored, pending)
    browser.check("return servicePort()?.id==='p1' && W.ship.gold===75 && W.ship.construction.hull==='standard'")
    return_to_port_without_tick(browser, 'p0')
    browser.check("""land();tick();
      if(scene!=='p0'||W.ship.construction.order.hours!==4)return false;
      goBack();if(scene)return false;
      for(let i=0;i<3;i++)tick();
      if(W.ship.construction.order?.hours!==7)return false;
      tick();return W.ship.construction.order===null&&W.ship.construction.owned.includes('cargo')
        && W.ship.construction.hull==='standard'&&capacity()===65;""")
    report('Commande suspendue en mer et à Boisvert, sauvegardée à trois heures puis achevée après huit heures à Port-Libre')

    return_to_port_without_tick(browser, 'p1')
    open_construction(browser)
    standard = browser.check("return installHullDecision('cargo').allowed&&{speed:navigationSpeed(),gold:W.ship.gold,load:load()}")
    browser.click('[data-install-hull="cargo"]')
    browser.check("""const old=arguments[0];return W.ship.construction.hull==='cargo'&&capacity()===80
      &&Math.abs(navigationSpeed()/old.speed-.92)<.00001&&W.ship.gold===old.gold&&load()===old.load;""", standard)
    close_construction(browser)
    save_and_reload(browser, game)
    browser.check("""const old=arguments[0];return W.ship.construction.hull==='cargo'&&capacity()===80
      &&Math.abs(navigationSpeed()/old.speed-.92)<.00001&&W.ship.construction.owned.includes('cargo');""", standard)
    browser.check("""const speed=navigationSpeed(), start={x:W.ship.x,y:W.ship.y};
      if(!setCourse({x:start.x+100,y:start.y}))return false;
      advanceNavigation(.5);return Math.abs(dist(start,W.ship)-speed*.5)<.001;""")
    report('Coque de charge installée séparément à Boisvert, persistante, cale de 80 et vitesse ×0,92 observée en mer')


def cutter_capacity_guard(browser):
    browser.js("init('premiers-vents');paused=true;W.ship.gold=150;W.ship.inv.planks=3;W.ship.inv.fasteners=3")
    open_construction(browser)
    browser.click('[data-build-hull="cutter"]')
    browser.check("""const order=W.ship.construction.order;
      if(order?.hullId!=='cutter'||order.hours!==0||W.ship.gold!==85||W.ship.inv.planks||W.ship.inv.fasteners)return false;
      for(let i=0;i<11;i++)tick();
      if(W.ship.construction.order?.hours!==11)return false;
      tick();return W.ship.construction.order===null&&W.ship.construction.owned.includes('cutter')&&capacity()===65;""")
    old = browser.check("""W.ship.inv.wood=44;render();
      const button=document.querySelector('[data-install-hull=cutter]');
      return load()===62&&button?.disabled&&!installHullDecision('cutter').allowed&&!installHull('cutter')
        &&W.ship.construction.hull==='standard'&&{speed:navigationSpeed(),gold:W.ship.gold};""")
    browser.js('W.ship.inv.wood-=2;render()')
    browser.check("return load()===60 && installHullDecision('cutter').allowed")
    browser.click('[data-install-hull="cutter"]')
    browser.check("""const before=arguments[0];return capacity()===60&&W.ship.construction.hull==='cutter'&&load()===60
      &&Math.abs(navigationSpeed()/before.speed-1.12)<.00001&&W.ship.gold===before.gold&&!installHull('cutter');""", old)
    close_construction(browser)
    report('Coque fine terminée après douze heures. Installation refusée à 62 unités, autorisée à 60, et vitesse ×1,12')


def cancellation_invariants(browser):
    browser.js("init('premiers-vents');paused=true;W.ship.inv.planks=4;W.ship.inv.fasteners=2")
    open_construction(browser)
    browser.click('[data-build-hull="cargo"]')
    browser.check("""tick();const paid=W.ship.gold;
      W.ship.inv.wood=capacity()-W.ship.inv.food;render();
      if(load()!==capacity()||!$('cancelConstruction').disabled||cancelConstructionDecision().allowed||cancelConstruction()
        ||W.ship.gold!==paid||W.ship.construction.order?.hours!==1)return false;
      W.ship.inv.wood-=6;render();return !$('cancelConstruction').disabled&&cancelConstructionDecision().allowed;""")
    browser.click('#cancelConstruction')
    browser.check("""return W.ship.construction.order===null&&W.ship.inv.planks===4&&W.ship.inv.fasteners===2
      &&W.ship.gold===120&&load()===capacity()&&!cancelConstruction()&&!W.ship.construction.owned.includes('cargo');""")
    close_construction(browser)
    report('Annulation bloquée sans place de cale puis remboursement intégral et unique des six pièces et des 45 PO')


def recycle_at_capacity(browser):
    browser.check("""init('premiers-vents');
      W.ship.inv={wood:64,food:0,iron:0,planks:1,fasteners:0};render();
      return load()===65&&!recyclePart('planks');""")
    open_workshop(browser)
    browser.js('paused=true;render()')
    browser.click('[data-recycle-part=planks]')
    browser.check("return W.ship.inv.wood===65&&W.ship.inv.planks===0&&load()===65&&!recyclePart('planks')")
    browser.click('[data-craft-part=planks]')
    browser.click('[data-recycle-part=planks]')
    browser.check("return W.ship.inv.wood===64&&W.ship.inv.planks===0&&load()===64")
    report('Recycler à cale pleine restitue une matière, et un cycle fabrication-recyclage consomme une unité')


def mobile(browser, screenshots):
    browser.cdp('Emulation.setDeviceMetricsOverride', width=390, height=844, deviceScaleFactor=2, mobile=True)
    browser.cdp('Emulation.setTouchEmulationEnabled', enabled=True, maxTouchPoints=1)
    browser.js("init('premiers-vents');paused=true;W.ship.inv.planks=4;W.ship.inv.fasteners=2")
    open_construction(browser)
    x, y = browser.check("""const dialog=$('constructionDialog'), bounds=dialog.getBoundingClientRect();
      const action=dialog.querySelector('[data-build-hull=cargo]');action.scrollIntoView({block:'center'});
      const button=action.getBoundingClientRect();
      return innerWidth===390&&bounds.left>=0&&bounds.right<=innerWidth&&dialog.scrollWidth<=dialog.clientWidth+1&&
        [button.left+button.width/2,button.top+button.height/2];""")
    touch(browser, x, y)
    browser.wait("return W.ship.construction.order?.hullId==='cargo'")
    browser.js("tick();tick();$('constructionDialog').scrollTop=0")
    if screenshots:
        SCREENSHOTS.mkdir(parents=True, exist_ok=True)
        browser.image(SCREENSHOTS / 'construction-mobile.png')
    close_construction(browser)
    browser.cdp('Emulation.clearDeviceMetricsOverride')
    browser.cdp('Emulation.setTouchEmulationEnabled', enabled=False)
    report('À 390 × 844, démarrage du chantier par un appui tactile émulé et suivi de la commande')


def main():
    parser = argparse.ArgumentParser(description='Vérifie l’atelier et le chantier naval d’Archipel v0.12 dans Chromium.')
    parser.add_argument('--game', type=Path, default=ROOT / 'index.html')
    parser.add_argument('--screenshots', action='store_true', help='Recrée la capture de construction sur mobile.')
    options = parser.parse_args()
    game = options.game.resolve()
    with tempfile.TemporaryDirectory() as work, Chromium() as browser:
        browser.cdp('Network.enable')
        browser.cdp('Network.emulateNetworkConditions', offline=True, latency=0, downloadThroughput=0, uploadThroughput=0)
        migrate_archipel_011(browser, game, Path(work))
        workshop(browser)
        start_cargo_order(browser)
        cargo_order_and_installation(browser, game)
        cutter_capacity_guard(browser)
        cancellation_invariants(browser)
        recycle_at_capacity(browser)
        mobile(browser, options.screenshots)
        errors = browser.severe_errors()
        assert not errors, errors
        browser.check("return !navigator.onLine&&!performance.getEntriesByType('resource').some(entry=>/^https?:/.test(entry.name))")
        report('Parcours local hors ligne, aucune ressource HTTP(S) chargée ni erreur JavaScript')


if __name__ == '__main__':
    main()
