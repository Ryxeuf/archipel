"""Check the standalone graphics trial with Chromium and ChromeDriver."""
import argparse
import json
from pathlib import Path
from statistics import median

from chromium_driver import Chromium

ROOT = Path(__file__).resolve().parents[1]
DEVICES = [("desktop", 1440, 1000, 1), ("mobile", 390, 844, 2)]
SERVICES = [("market", "marketDialog"), ("tavern", "recruitDialog"),
            ("yard", "yardDialog"), ("cartographer", "chartDialog")]


def load(browser, url, pilot):
    browser.request(browser.session + "/url", {"url": url})
    browser.wait("""return Object.values(ASSETS).every(a=>a.image.naturalWidth) &&
        (!arguments[0] || Object.values(PILOT_ASSETS).every(a=>a.image.naturalWidth)) &&
        performance.getEntriesByType('navigation')[0]?.loadEventEnd > 0""", pilot)
    browser.check("""return location.protocol==='file:' && !navigator.onLine &&
        (typeof pilotEnabled!=='undefined' && pilotEnabled)===arguments[0]""", pilot)
    return browser.js("return performance.getEntriesByType('navigation')[0].loadEventEnd")


def shore(browser, site):
    browser.check("""init('premiers-vents');paused=true;
        const site = island(arguments[0]);
        Object.assign(W.ship,{x:site.x,y:site.y});reveal();land();
        return scene===site.id && docked()?.id===site.id && localGrid(site).length===49;
        """, site)
    browser.check("""const bounds=local.getBoundingClientRect();
        return bounds.width>200 && bounds.left>=0 && bounds.right<=innerWidth &&
        localLabels.length===(scene==='p0'?4:0)""")


def canvas_press(browser, point, mobile):
    x, y = map(round, point)
    if mobile:
        browser.cdp("Input.dispatchTouchEvent", type="touchStart", touchPoints=[dict(x=x, y=y)])
        browser.cdp("Input.dispatchTouchEvent", type="touchEnd", touchPoints=[])
    else:
        for event in ("mousePressed", "mouseReleased"):
            browser.cdp("Input.dispatchMouseEvent", type=event, x=x, y=y, button="left", clickCount=1)


def service_checks(browser, mobile):
    browser.js("paused=false;render()")
    for key, dialog in SERVICES:
        point = browser.check("""const key=arguments[0], box=local.getBoundingClientRect();
            const label=localLabels.find(l=>l.kind===key);
            if(key!=='yard')return [box.left+(label.left+label.right)/2,box.top+(label.top+label.bottom)/2];
            // Select a visible wall pixel, above the foundation and below the label.
            const {x,y}=iso(SERVICES[key].x,SERVICES[key].y), view=localCamera();
            return insideServiceSprite(key,SERVICES[key],x,y-30)
                && [box.left+view.X(x),box.top+view.Y(y-30)];
            """, key)
        canvas_press(browser, point, mobile)
        browser.wait("return $(arguments[0]).open", dialog)
        browser.check("""const entry=SERVICES[arguments[0]].entry;
            return localPos.x===entry.x && localPos.y===entry.y""", key)
        browser.click(f'[data-close="{dialog}"]')
    browser.check("""const entry=SERVICES.cartographer.entry;
        walkTo(SERVICES.cartographer.x,SERVICES.cartographer.y);
        walkTo(6,3);
        return !path.length && localPos.x===entry.x && localPos.y===entry.y""")


def resource_checks(browser, mobile):
    shore(browser, "i0")
    browser.js("paused=false;render()")
    for kind in ("food", "tree", "clue"):
        cell = browser.check("""const cells=localGrid(island(scene));
            return cells.find(c=>c.kind===arguments[0] && c.qty>0)""", kind)
        point = browser.js("""const {x,y}=iso(arguments[0].x,arguments[0].y);
            const box=local.getBoundingClientRect(), view=localCamera();
            return [box.left+view.X(x),box.top+view.Y(y)];""", cell)
        canvas_press(browser, point, mobile)
        browser.wait("""const {x,y}=arguments[0];
            return !path.length && localPos.x===x && localPos.y===y""", cell)
        start = browser.js("return {...W.ship.inv}")
        for remaining in reversed(range(cell["qty"])):
            browser.click('#context button')
            browser.check("""const {x,y}=arguments[0];
                return localGrid(island(scene)).find(c=>c.x===x && c.y===y).qty===arguments[1]""",
                          cell, remaining)
        browser.check("return $('context').querySelector('button').disabled")
        if kind == "clue":
            browser.check("return W.quest===1")
        else:
            good = "wood" if kind == "tree" else "food"
            browser.check("return W.ship.inv[arguments[0]]===arguments[1]", good, start[good]+cell["qty"])
    browser.js("paused=true;save(false)")


def fallback_checks(browser):
    probe = """lx.save();lx.setTransform(1,0,0,1,0,0);lx.clearRect(0,0,96,96);
        sprite('tree',48,64);const pixels=Array.from(lx.getImageData(0,0,96,96).data);
        lx.restore();drawLocal();return pixels;"""
    pilot = browser.js(probe)
    browser.js("PILOT_ASSETS.tree.image.src='data:image/png;base64,IA=='")
    browser.wait("return PILOT_ASSETS.tree.image.complete && !PILOT_ASSETS.tree.image.naturalWidth")
    fallback = browser.js(probe)
    assert fallback != pilot
    browser.js("PILOT_ASSETS.tree.image.src=ASSETS.tree.src")
    browser.wait("return PILOT_ASSETS.tree.image.naturalWidth")
    assert fallback == browser.js(probe), "Le rendu de secours doit être identique au sprite historique."
    browser.js("PILOT_ASSETS.tree.image.src=PILOT_ASSETS.tree.src")
    browser.wait("return PILOT_ASSETS.tree.image.naturalWidth")


def deck_checks(browser):
    browser.js("init('premiers-vents');paused=true;addTestSailor();render()")
    browser.click('#playShip')
    browser.wait("return deckVisible() && sailorSheets.every(img=>img.naturalWidth===256)")
    browser.check("""const sailor=members()[0], view=deckCamera(), c=deckContext;
        const frame=phase=>{
            c.save();c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,200,200);
            drawDeckCharacter({x:4,y:2,phase,direction:0},sailor,view);
            const pixels=JSON.stringify(Array.from(c.getImageData(0,0,200,200).data));
            c.restore();return pixels;
        };
        const different=frame(0)!==frame(.75);drawDeck();return different;""")
    browser.js("paused=false;setRole(members()[0].id,'navigation');render()")
    browser.wait("return Boolean(deckActors.get(members()[0].id)?.step)")
    browser.click('[data-station="chart"]')
    browser.wait("return chartMode==='global' && deckChartVisible()")
    browser.click('#mapBackToDeck')
    browser.check("return deckVisible() && sameDeckTile(W.ship.deckPosition,stations.chart.access)")


def measure_scene(browser):
    return browser.js("""const samples=[];
        for(let i=0;i<80;i++) {
            const start=performance.now();
            drawLocal();lx.getImageData(0,0,1,1);
            if(i>=20)samples.push(performance.now()-start);
        }
        samples.sort((a,b)=>a-b);
        return {medianDrawReadMs:(samples[29]+samples[30])/2,p95DrawReadMs:samples[56]};""")


def compare(browser, game, before, screenshots):
    browser.cdp("Network.enable")
    browser.cdp("Network.setCacheDisabled", cacheDisabled=True)
    browser.cdp("Network.emulateNetworkConditions", offline=True, latency=0,
                downloadThroughput=0, uploadThroughput=0)
    for device, width, height, dpr in DEVICES:
        mobile = device == "mobile"
        browser.cdp("Emulation.setDeviceMetricsOverride", width=width, height=height,
                    deviceScaleFactor=dpr, mobile=mobile)
        browser.cdp("Emulation.setTouchEmulationEnabled", enabled=mobile, maxTouchPoints=1)
        before_url, pilot_url = before.as_uri(), game.as_uri() + "?art=pilot01"
        snapshots = {}
        cases = [("legacy", before_url, False), ("pilot01", pilot_url, True)]
        loads = {mode: [] for mode, _, _ in cases}
        for attempt in range(8):
            order = cases if attempt % 2 == 0 else reversed(cases)
            for mode, url, pilot in order:
                elapsed = load(browser, url, pilot)
                browser.js("""localStorage.clear();
                    window.addEventListener('beforeunload',event=>event.stopImmediatePropagation(),
                                            {capture:true,once:true})""")
                if attempt:
                    loads[mode].append(elapsed)
        for mode, url, pilot in cases:
            load(browser, url, pilot)
            for site in ["p0", "i0"]:
                shore(browser, site)
                result = dict(loadMedianMs=median(loads[mode]), **measure_scene(browser))
                print(device, mode, site, json.dumps(result), flush=True)
                canvas = browser.js("return local.toDataURL()")
                if pilot:
                    assert canvas != snapshots[site], f"Scene rendering did not change: {site}"
                else:
                    snapshots[site] = canvas
                if screenshots:
                    browser.image(screenshots / f"pilot-{device}-{site}-{mode}.png")
            browser.check("return !performance.getEntriesByType('resource').some(r=>/^https?:/.test(r.name))")
            assert not (errors := browser.severe_errors()), errors
        load(browser, game.as_uri(), False)
        for site, original in snapshots.items():
            shore(browser, site)
            measure_scene(browser)
            assert browser.js("return local.toDataURL()") == original, site
        load(browser, pilot_url, True)
        shore(browser, "p0")
        service_checks(browser, mobile)
        resource_checks(browser, mobile)
        load(browser, pilot_url, True)
        browser.check("""const cells=localGrid(island('i0'));
            return scene==='i0' && localPos.x===5 && localPos.y===4 && W.quest===1 &&
            cells.find(c=>c.kind==='clue').qty===0 && cells.some(c=>c.kind==='tree'&&!c.qty);""")
        deck_checks(browser)
        assert not (errors := browser.severe_errors()), errors
        shore(browser, "p0")
        fallback_checks(browser)
        print(f"{device} OK · fallback, services, collisions, resources, save, deck and offline rendering", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", type=Path, default=ROOT / "index.html")
    parser.add_argument("--before", type=Path, help="Use the pre-pilot HTML as the performance baseline.")
    parser.add_argument("--screenshots", action="store_true", help="Refresh the eight comparison screenshots.")
    args = parser.parse_args()
    with Chromium() as chromium:
        game = args.game.resolve()
        compare(chromium, game, args.before.resolve() if args.before else game,
                ROOT / "docs/screenshots" if args.screenshots else None)
