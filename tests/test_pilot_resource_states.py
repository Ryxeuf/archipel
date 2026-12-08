"""Verify exhausted sprites with real resource interactions in the game."""
import argparse
from pathlib import Path

from chromium_driver import Chromium
from test_pilot_assets import DEVICES, load, measure_scene, resource_checks

ROOT = Path(__file__).resolve().parents[1]
DEPLETED = ("stump", "clue_empty")


def drawn_states(browser, historical):
    browser.check("""const images=new Set();
        const original=lx.drawImage;
        try {
            lx.drawImage=function(image,...args){images.add(image);original.call(this,image,...args)};
            drawLocal();
        } finally {lx.drawImage=original}
        const [keys,historical]=arguments;
        const chosen=historical?ASSETS:PILOT_ASSETS;
        return keys.every(key=>images.has(chosen[key].image));""", DEPLETED, historical)


def compare(browser, before, screenshots):
    browser.cdp("Network.enable")
    browser.cdp("Network.emulateNetworkConditions", offline=True, latency=0,
                downloadThroughput=0, uploadThroughput=0)
    url = (ROOT / "index.html").as_uri() + "?art=pilot02"
    for device, width, height, dpr in DEVICES:
        mobile = device == "mobile"
        browser.cdp("Emulation.setDeviceMetricsOverride", width=width, height=height,
                    deviceScaleFactor=dpr, mobile=mobile)
        browser.cdp("Emulation.setTouchEmulationEnabled", enabled=mobile, maxTouchPoints=1)
        load(browser, url, True)
        browser.check("return arguments[0].every(key=>key in PILOT_ASSETS)", DEPLETED)
        browser.wait("return Object.values(PILOT_TERRAIN).every(a=>a.image.naturalWidth)")
        resource_checks(browser, mobile)
        browser.js("paused=false;walkTo(5,2)")
        browser.wait("return !path.length && localPos.x===5 && localPos.y===2")
        browser.js("paused=true;render();save(false)")
        drawn_states(browser, False)
        print(device, "depleted", measure_scene(browser), flush=True)
        browser.check("return !performance.getEntriesByType('resource').some(r=>/^https?:/.test(r.name))")
        assert not (errors := browser.severe_errors()), errors

        if before:
            world = browser.js("return snapshot()")
            if screenshots:
                browser.image(ROOT / f"docs/screenshots/depleted-{device}-after.png")
            load(browser, before.as_uri() + "?art=pilot02", True)
            browser.wait("return Object.values(PILOT_TERRAIN).every(a=>a.image.naturalWidth)")
            browser.js("loadWorld(arguments[0]);paused=true;render()", world)
            drawn_states(browser, True)
            print(device, "historical", measure_scene(browser), flush=True)
            if screenshots:
                browser.image(ROOT / f"docs/screenshots/depleted-{device}-before.png")
            load(browser, url, True)
            browser.js("loadWorld(arguments[0]);paused=true;render()", world)
        browser.js("""for(const key of arguments[0]) {
            PILOT_ASSETS[key].image.src='data:image/png;base64,IA==';
        }""", DEPLETED)
        browser.wait("""return arguments[0].every(key=>{
            const image=PILOT_ASSETS[key].image;
            return image.complete && !image.naturalWidth;
        })""", DEPLETED)
        drawn_states(browser, True)
        print(f"{device} OK · récolte, coffre, sprites épuisés, secours et hors ligne", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before", type=Path, help="Pre-update HTML for screenshot comparisons.")
    parser.add_argument("--screenshots", action="store_true", help="Save the before/after screenshots.")
    args = parser.parse_args()
    if args.screenshots and not args.before:
        parser.error("--screenshots requires --before")
    with Chromium() as chromium:
        compare(chromium, args.before.resolve() if args.before else None, args.screenshots)
