"""Regression cases for mission withdrawal, planner state and equipment effects."""
import argparse
from pathlib import Path
import tempfile
import time

from chromium_driver import Chromium
from test_expedition import (
    CHART_TABLE_FIXTURE, DESTINATION, MISSION, QUALIFIED_CAPTAIN, ROOT,
    advance, chart, close_dialog, open_missions, plan, select,
)


def abandoned_course(browser):
    browser.check(f"""init('premiers-vents');paused=true;
      {QUALIFIED_CAPTAIN} {CHART_TABLE_FIXTURE}
      acceptMaritimeMission(MARITIME_MISSION_ID);
      const target={DESTINATION}, before=[W.ship.gold,W.ship.inv.wood,W.ship.x,W.ship.y];
      voyageAddStop(target.id);voyageStart();
      return !W.seen[target.id]&&abandonMaritimeMission(MARITIME_MISSION_ID)&&
        !W.ship.target&&!W.voyage.stops.length&&!voyageStart()&&
        before.every((v,n)=>[W.ship.gold,W.ship.inv.wood,W.ship.x,W.ship.y][n]===v)&&
        !chartPoints().some(port=>port.id===target.id);""")
    print('OK · abandon, itinéraire inconnu retiré et position/récompense inchangées')


def planner_controls(browser):
    browser.js(f"init('premiers-vents'); {QUALIFIED_CAPTAIN} acceptMaritimeMission(MARITIME_MISSION_ID);W.seen.p1=true;W.seen.p2=true")
    chart(browser)
    plan(browser)
    select(browser, '#voyageSelect', 'p1')
    close_dialog(browser, 'expeditionDialog')
    browser.click('#mapBackToDeck')
    open_missions(browser)
    browser.click('[data-mission-action="plan"]')
    browser.wait(f"return $('expeditionDialog').open&&$('voyageSelect').value==={DESTINATION}.id")
    browser.check(f"""voyageAddStop('p1');voyageAddStop('p2');voyageAddStop({DESTINATION}.id);
      document.querySelector('[data-leg-control="2:Monter"]').focus();
      return document.activeElement.dataset.legControl==='2:Monter';""")
    browser.key('\ue007')
    browser.check(f"""return W.voyage.stops[1]==={DESTINATION}.id&&
      document.activeElement.dataset.legControl==='1:Monter'""")
    browser.js("paused=true; voyageStart(); openChartDestination(island('p2'))")
    browser.check("return $('chartDestinationAdd').disabled")
    advance(browser)
    browser.check("""return W.voyage.status==='at_stop'&&W.voyage.arrivals[0].portId==='p1'&&
      !$('chartDestinationAdd').disabled""")
    browser.click('#chartDestinationAdd')
    browser.check("""return $('expeditionDialog').open&&W.voyage.stops[0]==='p2'&&
      $('voyageVisited').textContent.includes('Boisvert')""")
    browser.js("while(W.voyage.stops.length>1)voyageRemoveStop(1);voyageStart()")
    advance(browser)
    browser.check("""return W.voyage.status==='completed'&&$('voyageStatus').textContent.includes('terminé')&&
      $('expeditionDestination').textContent.includes('Rochefer')&&
      $('voyageVisited').textContent.includes('Boisvert → Rochefer')""")
    close_dialog(browser, 'expeditionDialog')
    print('OK · préréglage de mission, réordonnancement au clavier, fiche réactivée à l’escale et historique d’arrivée')


def equipment(browser):
    results = browser.check(f"""const results=[];
      for(const bench of [false,true]) {{
        init('contre-courant');paused=true;
        {QUALIFIED_CAPTAIN} {CHART_TABLE_FIXTURE}
        W.ship.gold=220;
        if(bench)changeFitting('aft','bench');
        const builder=makeSailor('charpentier','charpentier');
        builder.role='repair';builder.skills.repair=30;W.ship.sailors=[builder];syncCrew();
        W.ship.hp=76;W.ship.inv={{wood:22,food:18,iron:0}};
        acceptMaritimeMission(MARITIME_MISSION_ID);
        const port={DESTINATION};
        const forecast=forecastVoyage([port]), wood=W.ship.inv.wood;
        if(!setCourse(port))return false;
        let elapsed=0;
        while(W.ship.target&&elapsed<650) {{
          advanceNavigation(.25);elapsed+=.25;
          if(elapsed%4===0)tick();
        }}
        if(!docked()||docked().id!==port.id)return false;
        const spent=wood-W.ship.inv.wood;
        const delivered=deliverMaritimeMission(MARITIME_MISSION_ID);
        results.push({{bench,spent,forecast:forecast.woodUsed,repair:builder.contribution.repair,delivered}});
      }}
      return results;""")
    assert results == [
        {'bench': False, 'delivered': False, 'forecast': 4, 'repair': 24, 'spent': 4},
        {'bench': True, 'delivered': True, 'forecast': 2, 'repair': 24, 'spent': 2},
    ], results

    browser.check(f"""init('îles-du-sud');paused=true;W.ship.gold=600;
      {QUALIFIED_CAPTAIN} {CHART_TABLE_FIXTURE}
      const origin=island('p0');
      for(let n=0;n<3;n++)recruit(candidates(origin).people[0].id);
      acceptMaritimeMission(MARITIME_MISSION_ID);
      const stop={DESTINATION}, before=forecastVoyage([stop]);
      const next=candidates(origin).people[0].id;
      recruit(next);
      if(members().length!==3)return false;
      changeFitting('aft','bunks');recruit(next);
      const after=forecastVoyage([stop]);
      return members().length===4&&after.dailyConsumption===before.dailyConsumption+1&&
        after.wagesDue===before.wagesDue+CONFIG.wagePerDay;""")
    print('OK · établi et charpentier changent la livraison, couchettes et quatrième marin changent les rations et la solde')


def poor_provisions_and_export(browser, scratch):
    browser.js(f"init('premiers-vents'); {QUALIFIED_CAPTAIN} W.ship.inv.food=0; acceptMaritimeMission(MARITIME_MISSION_ID)")
    chart(browser)
    plan(browser)
    browser.click('#voyageAdd')
    browser.check("return !$('expeditionWarning').hidden && !$('voyageStart').disabled")
    browser.click('#voyageStart')
    browser.wait("return W.ship.target?.route===true && W.voyage.status==='underway'")
    browser.cdp('Browser.setDownloadBehavior', behavior='allow', downloadPath=str(scratch))
    browser.click('#playMenu')
    browser.js("$('saveTools').open=true")
    browser.click('#exportSave')
    exported=scratch / 'archipel-sauvegarde.json'
    for _ in range(80):
        if exported.exists():
            break
        time.sleep(.025)
    assert exported.exists()
    close_dialog(browser, 'gameMenuDialog')
    browser.js("init('après-export')")
    browser.click('#playMenu')
    browser.js("$('saveTools').open=true")
    browser.open_file('#importSave',exported)
    browser.wait("return $('saveTransferStatus').textContent.includes('import')")
    browser.check(f"""return W.seed==='premiers-vents'&&W.ship.target?.route===true&&
      W.voyage.status==='underway'&&{MISSION}.status==='in_progress'&&W.ship.inv.food===0;""")
    print('OK · alerte de vivres sans blocage du départ, export et réimport d’une expédition en route')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Vérifie les cas complémentaires de voyage dans Chromium.')
    parser.add_argument('--game', type=Path, default=ROOT / 'index.html')
    options = parser.parse_args()
    with tempfile.TemporaryDirectory() as work, Chromium() as game:
        game.go(options.game.resolve())
        abandoned_course(game)
        planner_controls(game)
        equipment(game)
        poor_provisions_and_export(game, Path(work))
        assert not game.severe_errors(), game.severe_errors()
