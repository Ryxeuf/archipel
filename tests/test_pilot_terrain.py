"""Compare the Pilot 01 and Pilot 02 terrain trials in the standalone HTML."""
import argparse
from pathlib import Path

from chromium_driver import Chromium
from test_pilot_assets import DEVICES, load, measure_scene, resource_checks, service_checks, shore

ROOT = Path(__file__).resolve().parents[1]


def compare(browser, screenshots, before_shore):
    browser.cdp("Network.enable")
    browser.cdp("Network.emulateNetworkConditions", offline=True, latency=0,
                downloadThroughput=0, uploadThroughput=0)
    for device, width, height, dpr in DEVICES:
        mobile = device == "mobile"
        browser.cdp("Emulation.setDeviceMetricsOverride", width=width, height=height,
                    deviceScaleFactor=dpr, mobile=mobile)
        browser.cdp("Emulation.setTouchEmulationEnabled", enabled=mobile, maxTouchPoints=1)
        old_shore = {}
        if before_shore:
            load(browser, before_shore.as_uri() + "?art=pilot02", True)
            browser.wait("return Object.values(PILOT_TERRAIN).every(a=>a.image.naturalWidth===64)")
            for site in ("p0", "i0"):
                shore(browser, site)
                print(device, "before-shore", site, measure_scene(browser), flush=True)
                old_shore[site] = browser.js("return local.toDataURL()")
                if screenshots and site == "i0":
                    browser.image(ROOT / f"docs/screenshots/shore-{device}-before.png")
        reference = {}
        for mode in ("pilot01", "pilot02"):
            url = (ROOT / "index.html").as_uri() + "?art=" + mode
            load(browser, url, True)
            if mode == "pilot02":
                browser.wait("return Object.values(PILOT_TERRAIN).every(a=>a.image.naturalWidth===64)")
            for site in ("p0", "i0"):
                shore(browser, site)
                pixels = browser.js("return local.toDataURL()")
                grid = browser.js("return JSON.stringify(localGrid(island(scene)))")
                if mode == "pilot01":
                    reference[site] = pixels, grid
                else:
                    assert pixels != reference[site][0], site
                    assert grid == reference[site][1], site
                print(device, mode, site, measure_scene(browser), flush=True)
                if before_shore and mode == "pilot02":
                    rendered = browser.js("return local.toDataURL()")
                    assert (rendered == old_shore[site]) == (site == "p0"), site
                    if screenshots and site == "i0":
                        browser.image(ROOT / f"docs/screenshots/shore-{device}-after.png")
                elif screenshots and not before_shore:
                    browser.image(ROOT / f"docs/screenshots/terrain-{device}-{site}-{mode}.png")
        shore(browser, "i0")
        browser.check("""const pngs=[];
            const original=lx.drawImage;
            try {
                lx.drawImage=function(image,...args){pngs.push(image.src);original.call(this,image,...args)};
                drawLocal();
            } finally {lx.drawImage=original}
            const expected={'0,0':'shore-sand','1,0':'shore-grass-sand-06',
                            '0,1':'shore-grass-sand-0c','1,1':'grass-sand-0e'};
            const cells=[...localGrid(island(scene))].sort((a,b)=>(a.x+a.y)-(b.x+b.y)||a.x-b.x);
            return cells.every((cell,i)=>pngs[i]===PILOT_TERRAIN[expected[cell.x+','+cell.y]||'grass'].src);""")
        browser.js("PILOT_TERRAIN['shore-grass-sand-06'].image.src='data:image/png;base64,IA=='")
        browser.wait("""const image=PILOT_TERRAIN['shore-grass-sand-06'].image;
            return image.complete && !image.naturalWidth""")
        browser.check("""const images=[];
            const original=lx.drawImage;
            try {
                lx.drawImage=function(image,...args){images.push(image);original.call(this,image,...args)};
                drawLocal();
            } finally {lx.drawImage=original}
            return images[0]===ASSETS.sand.image && images[2]===ASSETS.grass.image;""")
        browser.js("const a=PILOT_TERRAIN['shore-grass-sand-06'];a.image.src=a.src")
        browser.wait("return PILOT_TERRAIN['shore-grass-sand-06'].image.naturalWidth")
        shore(browser, "p0")
        service_checks(browser, mobile)
        resource_checks(browser, mobile)
        browser.check("return !performance.getEntriesByType('resource').some(r=>/^https?:/.test(r.name))")
        assert not (errors := browser.severe_errors()), errors
        print(f"{device} OK · raccords, secours, grille, services, récolte et mode hors ligne", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before-shore", type=Path, help="Compare with the pre-shore Pilot 02 HTML.")
    parser.add_argument("--screenshots", action="store_true", help="Refresh the terrain comparisons.")
    args = parser.parse_args()
    with Chromium() as chromium:
        compare(chromium, args.screenshots, args.before_shore.resolve() if args.before_shore else None)
