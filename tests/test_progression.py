import argparse
import json
from pathlib import Path
import subprocess
import tempfile
import time

from chromium_driver import Chromium
from test_capabilities import hire_navigator
from test_expedition import DESTINATION, MISSION, ROOT, SCREENSHOTS, advance, close_dialog, open_missions, select


def report(message):
    print(f'OK · {message}', flush=True)


def migrate_archipel_091(browser, game, scratch):
    previous_game = scratch / 'archipel-0.9.1.html'
    previous_game.write_bytes(subprocess.check_output(['git', 'show', 'v0.9.1:index.html'], cwd=ROOT))
    browser.go(previous_game)
    old = browser.check(f"""if(CONFIG.version!=='0.9.1')return false;
      paused=true;W.time=11;W.ship.gold=224;
      W.captain.skills.navigation=67;W.captain.skills.fishing=18;
      const sailor=makeSailor('camille','camille');sailor.role='fishing';sailor.experience={{fishing:3}};
      W.ship.sailors=[sailor];syncCrew();recordMarketObservation(island('p0'));
      acceptMaritimeMission(MARITIME_MISSION_ID);
      W.ship.deckPosition={{...stations.chart.access}};deckView='chart';
      const port={DESTINATION};voyageAddStop(port.id);voyageStart();advanceNavigation(4);reveal();
      save(false);return JSON.parse(localStorage.getItem(KEY));""")
    assert 'training' not in old and old['voyage']['status'] == 'underway', old['voyage']
    browser.check("return !!localStorage.getItem('archipel-mvp-v5')&&!localStorage.getItem('archipel-mvp-v6')")
    browser.go(game)
    version, title, mode, key = browser.js('return [CONFIG.version,document.title,uiMode,KEY]')
    assert tuple(map(int,version.split('.'))) >= (0,9,2) and mode=='play' and title.endswith(f'— {version}'), (version, title, mode, key)
    migrated = browser.js(f"""paused=true;
      return {{captain:W.captain.skills, role:W.captain.role, experience:W.captain.experience,
        mentorTraining:W.training, gold:W.ship.gold, cap:W.ship.target?.portId, route:W.ship.target?.route,
        stops:W.voyage.stops, mission:{MISSION}.status, time:W.time,
        sailor:members()[0].role, sailingSkill:members()[0].experience.fishing,
        market:W.economy.observations.p0?.t, saved:!!localStorage.getItem(KEY)}};""")
    assert migrated.pop('captain') == old['captain']['skills'], migrated
    assert isinstance(migrated.pop('experience'), dict), migrated
    assert migrated == {
        'role': 'navigation', 'mentorTraining': None, 'gold': 224,
        'cap': old['ship']['target']['portId'], 'route': True, 'stops': old['voyage']['stops'],
        'mission': 'in_progress', 'time': 11, 'sailor': 'fishing', 'sailingSkill': 3,
        'market': 11, 'saved': True,
    }, migrated
    report(f'Migration du tag v0.9.1 vers {key.rsplit("-",1)[-1]} avec compétences, rôle du marin, expérience, marché, cap et mission')


def fresh_captain(browser):
    browser.check("""init('premiers-vents');paused=true;
      return W.captain.role==='navigation'&&W.captain.skills.navigation===15&&W.training===null
        && Object.values(W.captain.experience).every(xp=>xp===0)&&!members().length
        && !shipCapability(NAV_CAPS.autoCourse).allowed;""")
    browser.click('#playCrew')
    browser.check("return $('captainRole').checkVisibility()&&$('captainRole').value==='navigation'&&$('trainingStart').disabled")
    select(browser, '#captainRole', 'fishing')
    browser.check("return W.captain.role==='fishing'&&$('captainRole').value==='fishing'")
    select(browser, '#captainRole', 'navigation')
    close_dialog(browser, 'crewDialog')
    report('Nouvelle partie avec capitaine novice, affectations modifiables et leçon indisponible en solo')


def distance_practice(browser):
    results = browser.check("""init('premiers-vents');paused=true;
      const lookout=makeSailor('vigie-essai','vigie-essai');lookout.role='lookout';lookout.skills.lookout=20;
      W.ship.sailors=[lookout];syncCrew();
      const practice=()=>[W.captain.experience.navigation||0,lookout.experience.lookout||0];
      const before=practice();for(let i=0;i<8;i++)tick();const dockedPractice=practice();
      const goal={x:W.ship.x+220,y:W.ship.y};if(!setCourse(goal))return false;
      for(let i=0;i<8;i++)tick();const stationary=practice();
      const start={x:W.ship.x,y:W.ship.y};
      for(let i=0;i<80&&W.ship.target;i++)advanceNavigation(.25);
      const moved=practice(), distance=dist(start,W.ship);
      for(let i=0;i<8;i++)tick();const stopped=practice();
      return {before,dockedPractice,stationary,moved,stopped,distance};""")
    assert results['before'] == results['dockedPractice'] == results['stationary'] == [0, 0], results
    assert 219 < results['distance'] < 221 and min(results['moved']) > 0, results
    assert results['stopped'] == results['moved'], results
    report('Navigation et vigie progressent sur la distance parcourue, sans gain à quai ou avec un cap immobile')


def practical_work(browser):
    browser.check("""init('premiers-vents');paused=true;W.ship.gold=500;
      const fish=makeSailor('peche-essai','peche-essai');fish.role='fishing';fish.skills.fishing=20;
      const repairer=makeSailor('entretien-essai','entretien-essai');repairer.role='repair';repairer.skills.repair=20;
      W.ship.sailors=[fish,repairer];syncCrew();
      const xp=(actor,skill)=>actor.experience[skill]||0;
      for(let i=0;i<20;i++)tick();
      if(xp(fish,'fishing')||xp(repairer,'repair'))return false;
      setCourse({x:W.ship.x-100,y:W.ship.y});while(W.ship.target)advanceNavigation(.25);
      tick();if(xp(fish,'fishing')||fish.contribution.food)return false;
      for(let i=0;i<24&&!fish.contribution.food;i++)tick();
      if(!fish.contribution.food||!xp(fish,'fishing')||xp(repairer,'repair'))return false;
      W.ship.hp=76;W.ship.inv.wood=0;
      for(let i=0;i<6;i++)tick();
      if(W.ship.hp!==76||xp(repairer,'repair'))return false;
      W.ship.inv.wood=12;
      for(let i=0;i<4;i++)tick();
      return W.ship.hp>76&&W.ship.inv.wood<12&&xp(repairer,'repair')>0;""")
    report('La pêche et l’entretien n’apportent de pratique qu’après une prise ou une réparation effective')

    browser.check("""init('premiers-vents');paused=true;
      const helper=makeSailor('recolte-essai','recolte-essai');helper.role='harvest';helper.skills.harvest=20;
      W.ship.sailors=[helper];syncCrew();
      const islandDestination=island('i0');
      setCourse({x:islandDestination.x,y:islandDestination.y});while(W.ship.target)advanceNavigation(.25);
      land();setRole(W.captain.id,'harvest');const cells=localGrid(islandDestination), tree=cells.find(cell=>cell.kind==='tree'&&cell.qty>=2);
      if(!tree||scene!=='i0')return false;
      localPos={x:tree.x,y:tree.y};const qty=tree.qty;
      W.ship.inv={wood:capacity(),food:0,iron:0};harvest();
      if(tree.qty!==qty||helper.experience.harvest||W.captain.experience.harvest)return false;
      W.ship.inv.wood=0;harvest();
      if(W.ship.inv.wood!==2||tree.qty!==qty-2||helper.experience.harvest!==1
        ||W.captain.experience.harvest!==1)return false;
      helper.skills.harvest=60;tree.qty=3;harvest();
      if(W.ship.inv.wood!==5||tree.qty!==0||helper.experience.harvest!==3
        ||W.captain.experience.harvest!==2)return false;
      W.captain.skills.harvest=60;tree.qty=3;harvest();
      if(W.ship.inv.wood!==8||tree.qty!==0||helper.experience.harvest!==4
        ||W.captain.experience.harvest!==4)return false;
      W.ship.inv.wood=capacity()-1;tree.qty=3;harvest();harvest();
      return W.ship.inv.wood===capacity()&&tree.qty===2&&helper.experience.harvest===4
        && W.captain.experience.harvest===5;""")
    report('Récolte à 60 pour le capitaine ou le marin, avec quantité et pratique limitées au gisement et à la cale')



def decreasing_progression(browser):
    results = browser.check("""init('premiers-vents');paused=true;
      const levels=[0,19,20,39,40,59,60,79,80,99];
      const thresholds=levels.map(level=>practiceThreshold(level));
      const scores=[];
      for(const level of [19,79]) {
        const sailor=makeSailor('comparaison','comparaison');
        sailor.role='repair';sailor.skills.repair=level;
        W.ship.sailors=[sailor];syncCrew();W.ship.hp=72;W.ship.inv.wood=10;
        const before=practiceThreshold(19)-1;
        sailor.experience.repair=before;
        for(let i=0;i<4;i++)tick();
        scores.push({skill:sailor.skills.repair,xp:sailor.experience.repair,hp:W.ship.hp});
      }
      return {thresholds,scores};""")
    assert results['thresholds'] == [10, 10, 12, 12, 14, 14, 16, 16, 18, 18], results
    low, high = results['scores']
    assert low['hp'] > 72 and high['hp'] > 72 and low['skill'] == 20 and high['skill'] == 79, results
    report('Les besoins d’expérience augmentent avec la maîtrise et la même intervention fait progresser le débutant en premier')


def captain_fishing_forecast(browser):
    forecast = browser.check(f"""init('premiers-vents');paused=true;
      const navigator=makeSailor('delegation-essai','delegation-essai');
      navigator.role='navigation';navigator.skills.navigation=60;
      W.ship.sailors=[navigator];syncCrew();setRole(W.captain.id,'fishing');
      acceptMaritimeMission(MARITIME_MISSION_ID);
      W.ship.deckPosition={{...stations.chart.access}};deckView='chart';
      const port={DESTINATION}, before=JSON.stringify(W), estimate=forecastVoyage([port]);
      if(!estimate||estimate.fishCaught<1||JSON.stringify(W)!==before||!setCourse(port))return false;
      return {{port:port.id,fish:estimate.fishCaught,food:estimate.endingFood}};""")
    assert advance(browser)['port'] == forecast['port']
    current = browser.js('return {fish:W.captain.experience.fishing,food:W.ship.inv.food}')
    assert current['fish'] > 0 and abs(current['fish'] - forecast['fish']) <= 1, (current, forecast)
    assert abs(current['food'] - forecast['food']) <= 1, (current, forecast)
    report('La prévision déléguée compte la pêche réelle du capitaine sans faire progresser la partie')


def navigation_level_near_ration_tick(browser):
    browser.check("""init('premiers-vents');paused=true;
      const navigator=makeSailor('ration-essai','ration-essai');
      navigator.role='navigation';navigator.skills.navigation=60;navigator.experience.navigation=15.999;
      W.ship.sailors=[navigator];syncCrew();W.ship.inv.food=1;W.ship.foodHours=22;
      W.captain.skills.navigation=60;W.ship.deckPosition={...stations.chart.access};deckView='chart';
      const stop={x:W.ship.x+110.52,y:W.ship.y};
      const estimate=forecastVoyage([stop]);
      if(!estimate||estimate.seconds>=4||estimate.endingFood!==1||navigator.skills.navigation!==60)return false;
      if(!setCourse(stop)||!advanceNavigation(estimate.seconds))return false;
      return navigator.skills.navigation===61&&dist(W.ship,stop)<1e-8;
    """)
    report('Une hausse de vitesse en route peut faire arriver avant le prélèvement de vivres prévu à l’heure suivante')


def training_pair(browser):
    browser.js("init('premiers-vents');paused=true;window.testHourProgress=0")
    mentor = hire_navigator(browser)
    apprentice = browser.js('return W.captain.id')
    browser.js("W.captain.skills.navigation=19;W.captain.experience.navigation=0;render()")
    return mentor, apprentice


def select_training_ui(browser, mentor, apprentice):
    browser.click('#playCrew')
    select(browser, '#captainRole', 'rest')
    select(browser, '#trainingMentor', mentor['id'])
    select(browser, '#trainingApprentice', apprentice)
    select(browser, '#trainingSkill', 'navigation')
    browser.check("return !$('trainingStart').disabled")


def training_and_autonomy(browser):
    mentor, apprentice = training_pair(browser)
    browser.check("""const [mentor, apprentice]=arguments;
      if(trainingDecision(mentor,apprentice,'navigation').allowed||shipCapability(NAV_CAPS.autoCourse).allowed)return false;
      setRole(apprentice,'rest');
      const actor=members().find(sailor=>sailor.id===mentor), saved=actor.skills.navigation;
      actor.skills.navigation=34;
      const insufficient=trainingDecision(mentor,apprentice,'navigation').allowed;
      actor.skills.navigation=35;W.captain.skills.navigation=25;
      const tooClose=trainingDecision(mentor,apprentice,'navigation').allowed;
      W.captain.skills.navigation=19;
      const minimum=trainingDecision(mentor,apprentice,'navigation').allowed;
      actor.skills.navigation=saved;
      return !insufficient&&!tooClose&&minimum&&!trainingDecision(mentor,mentor,'navigation').allowed
        && !trainingDecision(mentor,apprentice,'unknown').allowed&&trainingDecision(mentor,apprentice,'navigation').allowed;""", mentor['id'], apprentice)
    select_training_ui(browser, mentor, apprentice)
    browser.click('#trainingStart')
    browser.check("""const [mentor, apprentice]=arguments;
      return W.training?.mentorId===mentor&&W.training.apprenticeId===apprentice&&W.training.skill==='navigation'
        && W.training.hours===0&&!startTraining(mentor,apprentice,'navigation');""", mentor['id'], apprentice)
    close_dialog(browser, 'crewDialog')
    browser.check("""for(let i=0;i<3;i++)tick();
      return !trainingTick()&&W.training.hours===3&&W.captain.skills.navigation===19&&!W.captain.experience.navigation;""")
    browser.check("""tick();return W.training===null&&W.captain.skills.navigation===20&&W.captain.experience.navigation===10;""")
    browser.click('#playCrew')
    select(browser, '#captainRole', 'navigation')
    browser.click(f'.crew-card:has([data-sailor="{mentor["id"]}"]) button')
    browser.request(browser.session + '/alert/accept', {}, method='POST')
    browser.wait("return members().length===0&&shipCapability(NAV_CAPS.autoCourse).actor?.id===W.captain.id")
    close_dialog(browser, 'crewDialog')
    open_missions(browser)
    browser.click('[data-mission-action=accept]')
    browser.check("return !document.querySelector('[data-mission-action=course]').disabled")
    browser.click('[data-mission-action=course]')
    browser.check(f"""return !members().length&&{MISSION}.status==='in_progress'&&W.ship.target?.portId==={DESTINATION}.id
      && W.ship.target.plottedBy===W.captain.name&&W.captain.skills.navigation===20;""")
    report('Une leçon de quatre heures déverrouille le cap à 20, puis le capitaine lance un cap automatique seul après le départ du formateur')


def paused_and_cancelled_training(browser):
    mentor, apprentice = training_pair(browser)
    browser.check("""const [mentor, apprentice]=arguments;
      setRole(apprentice,'rest');if(!startTraining(mentor,apprentice,'navigation'))return false;
      tick();const lastWorked=W.training.lastWorkedAt;
      setRole(apprentice,'navigation');
      if(!setCourse({x:W.ship.x-100,y:W.ship.y}))return false;
      setRole(apprentice,'rest');
      while(W.ship.target)advanceNavigation(.25);
      for(let i=0;i<3;i++)tick();
      if(docked()||W.training.hours!==1||W.training.lastWorkedAt!==lastWorked)return false;
      if(!setCourse(island('p0')))return false;
      while(W.ship.target)advanceNavigation(.25);
      const teacher=members().find(sailor=>sailor.id===mentor);
      teacher.debt=3;W.ship.gold=0;
      for(let i=0;i<3;i++)tick();
      if(!servicePort()||W.training.hours!==1||W.training.lastWorkedAt!==lastWorked)return false;
      W.ship.gold=50;tick();
      if(teacher.debt||W.training.hours!==2||W.training.lastWorkedAt!==W.time)return false;
      land();tick();tick();
      if(scene!=='p0'||W.training.hours!==2)return false;
      goBack();if(scene)return false;
      if(!cancelTraining()||cancelTraining())return false;
      for(let i=0;i<8;i++)tick();
      return W.training===null&&W.captain.skills.navigation===19&&!W.captain.experience.navigation;""", mentor['id'], apprentice)
    report('La leçon s’interrompt en mer, à terre ou avec un mentor impayé puis reprend après règlement. L’annulation ne donne aucun gain')


def saved_training(browser, game, scratch):
    mentor, apprentice = training_pair(browser)
    browser.check("""const [mentor, apprentice]=arguments;
      setRole(apprentice,'rest');if(!startTraining(mentor,apprentice,'navigation'))return false;
      tick();tick();return W.training.hours===2;""", mentor['id'], apprentice)
    browser.cdp('Browser.setDownloadBehavior', behavior='allow', downloadPath=str(scratch))
    browser.click('#playMenu')
    browser.click('#playSave')
    browser.js("$('saveTools').open=true")
    browser.click('#exportSave')
    exported = scratch / 'archipel-sauvegarde.json'
    for _ in range(80):
        if exported.exists():
            break
        time.sleep(.025)
    saved = json.loads(exported.read_text())
    assert saved['captain']['role'] == 'rest' and saved['training']['hours'] == 2, saved['training']
    assert saved['training']['lastWorkedAt'] == saved['time'] and saved['training']['mentorId'] == mentor['id'], saved['training']
    browser.go(game)
    browser.check("""paused=true;
      return W.training.hours===2&&W.training.mentorId===arguments[0]&&W.captain.role==='rest'
        && members()[0].role==='rest'&&W.captain.skills.navigation===19;""", mentor['id'])

    browser.js("init('autre-partie');paused=true")
    browser.click('#playMenu')
    browser.js("$('saveTools').open=true")
    browser.open_file('#importSave', exported)
    browser.wait("return $('saveTransferStatus').textContent.includes('importée')")
    close_dialog(browser, 'gameMenuDialog')
    browser.check("""paused=true;
      if(W.training.hours!==2||W.training.mentorId!==arguments[0]||W.captain.role!=='rest')return false;
      tick();if(W.training.hours!==3||W.captain.skills.navigation!==19)return false;
      tick();for(let i=0;i<10;i++)tick();
      return W.training===null&&W.captain.skills.navigation===20&&W.captain.experience.navigation===10;""", mentor['id'])
    report('Sauvegarde locale puis export et import d’une leçon à mi-parcours, avec rôles conservés et gain unique')


def mobile(browser, screenshots):
    mentor, apprentice = training_pair(browser)
    browser.cdp('Emulation.setDeviceMetricsOverride', width=390, height=844, deviceScaleFactor=2, mobile=True)
    browser.cdp('Emulation.setTouchEmulationEnabled', enabled=True, maxTouchPoints=1)
    select_training_ui(browser, mentor, apprentice)
    x, y = browser.check("""const dialog=$('crewDialog'), bounds=dialog.getBoundingClientRect();
      $('trainingStart').scrollIntoView({block:'center'});
      const button=$('trainingStart').getBoundingClientRect();
      return innerWidth===390&&bounds.left>=0&&bounds.right<=innerWidth&&dialog.scrollWidth<=dialog.clientWidth+1
        && [button.left+button.width/2,button.top+button.height/2];""")
    browser.cdp('Input.dispatchTouchEvent', type='touchStart', touchPoints=[{'x': x, 'y': y}])
    browser.cdp('Input.dispatchTouchEvent', type='touchEnd', touchPoints=[])
    browser.wait("return W.training?.mentorId===arguments[0]&&$('trainingCancel').checkVisibility()", mentor['id'])
    browser.js("tick();$('trainingCancel').scrollIntoView({block:'center'})")
    if screenshots:
        SCREENSHOTS.mkdir(parents=True, exist_ok=True)
        browser.image(SCREENSHOTS / 'progression-mobile.png')
    browser.click('#trainingCancel')
    browser.check('return W.training===null && W.captain.skills.navigation===19')
    close_dialog(browser, 'crewDialog')
    browser.cdp('Emulation.clearDeviceMetricsOverride')
    browser.cdp('Emulation.setTouchEmulationEnabled', enabled=False)
    report('À 390 × 844, démarrage de la leçon au toucher et annulation depuis la fenêtre Équipage')


def main():
    parser = argparse.ArgumentParser(description='Vérifie l’apprentissage et la formation d’Archipel v0.9.2 dans Chromium.')
    parser.add_argument('--game', type=Path, default=ROOT / 'index.html')
    parser.add_argument('--screenshots', action='store_true', help='Recrée la capture de formation sur mobile.')
    options = parser.parse_args()
    game = options.game.resolve()
    with tempfile.TemporaryDirectory() as work, Chromium() as browser:
        scratch = Path(work)
        migrate_archipel_091(browser, game, scratch)
        fresh_captain(browser)
        distance_practice(browser)
        practical_work(browser)
        decreasing_progression(browser)
        captain_fishing_forecast(browser)
        navigation_level_near_ration_tick(browser)
        training_and_autonomy(browser)
        paused_and_cancelled_training(browser)
        saved_training(browser, game, scratch)
        mobile(browser, options.screenshots)
        errors = browser.severe_errors()
        assert not errors, errors
        browser.check("return !performance.getEntriesByType('resource').some(entry=>/^https?:/.test(entry.name))")
        report('Aucune erreur JavaScript ni ressource HTTP(S) chargée')


if __name__ == '__main__':
    main()
