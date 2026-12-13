"""First crossing from the offline file using touch input in a portrait viewport."""
from pathlib import Path

from chromium_driver import Chromium


GAME = Path(__file__).resolve().parents[1] / 'index.html'


def tap(browser, point):
    browser.cdp('Input.dispatchTouchEvent', type='touchStart', touchPoints=[point])
    browser.cdp('Input.dispatchTouchEvent', type='touchEnd', touchPoints=[])


def tap_button(browser):
    point = browser.check("""const el=$('coastalAction');
      el.scrollIntoView({block:'nearest'});
      const r=el.getBoundingClientRect();
      return !el.hidden && {x:r.x+r.width/2,y:r.y+r.height/2};""")
    tap(browser, point)


def tap_course(browser, coordinates):
    point = browser.check("""map.scrollIntoView({block:'center'});
      const r=map.getBoundingClientRect(), view=mapView();
      const p=arguments[0],x=view.X(p.x),y=view.Y(p.y);
      return x>0&&x<r.width&&y>0&&y<r.height&&{x:r.x+x,y:r.y+y};""", coordinates)
    tap(browser, point)


with Chromium() as browser:
    browser.cdp('Emulation.setDeviceMetricsOverride', width=390, height=844, deviceScaleFactor=2, mobile=True)
    browser.cdp('Emulation.setTouchEmulationEnabled', enabled=True)
    browser.cdp('Network.enable')
    browser.cdp('Network.emulateNetworkConditions', offline=True, latency=0, downloadThroughput=0, uploadThroughput=0)
    browser.go(GAME)
    browser.js('paused=true;render()')
    tap_button(browser)
    contract = browser.check("return W.contracts.active")
    destination = browser.check("return island(W.contracts.active.destination)")
    browser.check("return !W.seen[arguments[0]] && chartPoints().some(p=>p.id===arguments[0])", destination['id'])
    tap_course(browser, {'x':79,'y':54})
    browser.check("return W.ship.target?.manual")
    browser.js("advanceNavigation(.5);reveal();render()")
    tap_course(browser, destination)
    browser.check("return dist(W.ship.target,arguments[0])<1", destination)
    browser.js("for(let i=0;i<200 && W.ship.target;i++){advanceNavigation(.2);reveal()}render()")
    before = browser.check("return docked()?.id===arguments[0] && {cash:W.ship.gold,qty:W.ship.inv.food}", destination['id'])
    tap_button(browser)
    browser.check("return !W.contracts.active && W.ship.inv.food===arguments[0]-arguments[1] && W.ship.gold===arguments[2]+arguments[3]",
                  before['qty'],contract['qty'],before['cash'],contract['reward'])
    browser.go(GAME)
    browser.check("return docked()?.id===arguments[0] && W.cartography.surveyed[arguments[0]] && W.contracts.completed.p0 && W.ship.gold===arguments[1]",
                  destination['id'],before['cash']+contract['reward'])
    browser.check("return !performance.getEntriesByType('resource').some(r=>/^https?:/.test(r.name))")
    assert not browser.severe_errors()
    print('OK · Contrat, deux caps tactiles, livraison, paiement et réouverture hors ligne à 390 × 844.')
    browser.check("""for(const seed of ['premiers-vents','corail','sud']) {
      const positions=Array.from({length:256},(_,i)=>[i%16-8,Math.floor(i/16)-8]);
      function sample(order) {
        init(seed);
        for(const [x,y] of order)generate(x,y);
        return positions.map(([x,y])=>W.chunks[x+','+y]);
      }
      const forward=sample(positions), reverse=sample([...positions].reverse());
      if(forward.filter(chunk=>!chunk.length).length<180 || JSON.stringify(forward)!==JSON.stringify(reverse))return false;
      if(!maritimeMission(MARITIME_MISSION_ID))return false;
    }return true;""")
    print('OK · 256 secteurs, 3 graines, 2 ordres de génération, mission lointaine disponible.')
