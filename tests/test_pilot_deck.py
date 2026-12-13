"""Compare les sprites du pont avec les tracés historiques dans Chromium, hors ligne."""

import argparse
from pathlib import Path
import subprocess
import tempfile

from chromium_driver import Chromium
from test_expedition import ROOT, SCREENSHOTS, close_dialog
from test_pilot_assets import DEVICES, canvas_press, load


CONFIGURATIONS = {
    'reserve-and-bench': ('reserve', 'bench'),
    'bunks-and-reserve': ('bunks', 'reserve'),
}
MODULE_ASSET = {'reserve': 'food_reserve', 'bench': 'workbench', 'bunks': 'bunk_beds'}
SPRITES = {'chart_table', *MODULE_ASSET.values()}


def report(message):
    print(f'OK · {message}', flush=True)


def reference_game(scratch):
    baseline = scratch / 'archipel-0.13.html'
    baseline.write_bytes(subprocess.check_output(['git', 'show', 'v0.13:index.html'], cwd=ROOT))
    return baseline


def open_deck(browser, aft, fore):
    browser.check("""init('premiers-vents');paused=true;
      W.ship.gold=300;W.ship.inv.wood=20;
      changeFitting('aft',arguments[0]);changeFitting('fore',arguments[1]);
      return deckFitting('aft')===arguments[0]&&deckFitting('fore')===arguments[1]&&!W.ship.target;""", aft, fore)
    browser.click('#playShip')
    browser.wait("return deckVisible() && deckCanvas.getBoundingClientRect().width>200")


def deck_geometry(browser):
    return browser.check("""const seats=[...Object.values(stations),...Object.values(fittingSlots)];
      const blocked=seats.every(seat=>!isDeckWalkable(seat)&&isDeckWalkable(seat.access));
      if(!blocked)return false;
      return {walkable:deckTiles.filter(isDeckWalkable),stations,fittings:fittingSlots,
        paths:seats.map(seat=>deckRoute(deckStart,seat.access)),
        effects:{reserve:reserveUsed(),repair:repairCost(),crew:crewLimit(),load:load()}};""")


def draw_deck(browser):
    return browser.check("""const catalogue=typeof PILOT_DECK==='undefined'?{}:PILOT_DECK;
      const canvas=deckCanvas.getBoundingClientRect(), calls=[], draw=deckContext.drawImage;
      if(!deckVisible()||canvas.x<0||canvas.right>innerWidth||!ASSETS.captain.image.naturalWidth)return false;
      try {
        deckContext.drawImage=function(image,...args) {
          const alias=Object.keys(catalogue).find(key=>catalogue[key].image===image);
          if(alias)calls.push({key:alias,box:args.slice(-4),smoothing:this.imageSmoothingEnabled});
          draw.call(this,image,...args);
        };
        drawDeck();
      } finally {deckContext.drawImage=draw}
      return {calls,pixels:deckCanvas.toDataURL(),
        at:{chart:iso(stations.chart.x,stations.chart.y),
          aft:iso(fittingSlots.aft.x,fittingSlots.aft.y),fore:iso(fittingSlots.fore.x,fittingSlots.fore.y)}};""")


def check_draw_calls(frame, fittings):
    objects = {'chart_table': frame['at']['chart']}
    objects.update({MODULE_ASSET[module]: frame['at'][slot] for slot, module in zip(('aft', 'fore'), fittings)})
    assert len(frame['calls']) == len(objects), frame['calls']
    observed = {call['key'] for call in frame['calls']}
    assert observed == objects.keys(), (observed, objects)
    for call in frame['calls']:
        origin = objects[call['key']]
        assert call['box'] == [origin['x'] - 32, origin['y'] - 53, 64, 64], (origin, call)
        assert call['smoothing'] is False, call


def wait_for_deck_assets(browser, pilot):
    version = browser.js('return CONFIG.version')
    assert tuple(map(int, version.split('.'))) >= (0, 13, 1)
    browser.check("""return KEY==='archipel-mvp-v10'
      && document.title.endsWith('— '+CONFIG.version)&&!!Object.keys(PILOT_DECK).length;""")
    assert set(browser.js('return Object.keys(PILOT_DECK)')) == SPRITES
    browser.check("""return Object.values(PILOT_DECK).every(asset=>asset.width===64&&asset.height===64
      && asset.anchor.join()==='32,53'&&asset.src.startsWith('data:image/png;base64,'));""")
    if pilot:
        browser.wait("return Object.values(PILOT_DECK).every(asset=>asset.image?.complete&&asset.image.naturalWidth===64)")


def fallback_checks(browser, expected, pilot_frame):
    browser.js("PILOT_DECK.food_reserve.image.src='data:image/png;base64,IA=='")
    browser.wait("return PILOT_DECK.food_reserve.image.complete&&!PILOT_DECK.food_reserve.image.naturalWidth")
    one_missing = draw_deck(browser)
    assert 'food_reserve' not in {call['key'] for call in one_missing['calls']}
    assert {call['key'] for call in one_missing['calls']} == {'chart_table', 'bunk_beds'}
    assert one_missing['pixels'] != pilot_frame
    browser.js("for(const asset of Object.values(PILOT_DECK))asset.image.src='data:image/png;base64,IA=='")
    browser.wait("return Object.values(PILOT_DECK).every(asset=>asset.image.complete&&!asset.image.naturalWidth)")
    all_missing = draw_deck(browser)
    assert not all_missing['calls'] and all_missing['pixels'] == expected, 'Le pont de secours doit reproduire les pixels historiques.'
    browser.js('for(const asset of Object.values(PILOT_DECK))asset.image.src=asset.src')
    browser.wait('return Object.values(PILOT_DECK).every(asset=>asset.image.complete&&asset.image.naturalWidth===64)')
    assert draw_deck(browser)['pixels'] == pilot_frame


def station_point(browser, kind, key, lift=0):
    return browser.check("""const [kind,key,lift]=arguments;
      const tile=(kind==='station'?stations:fittingSlots)[key], at=iso(tile.x,tile.y), view=deckCamera();
      const box=deckCanvas.getBoundingClientRect();return [box.left+view.X(at.x),box.top+view.Y(at.y-lift)];""", kind, key, lift)


def deck_interactions(browser, mobile):
    before = browser.js('return {fittings:W.ship.fittings,inv:W.ship.inv,gold:W.ship.gold}')
    browser.js('paused=false;render()')
    canvas_press(browser, station_point(browser, 'station', 'chart'), mobile)
    browser.wait("return deckChartVisible()&&chartMode==='global'&&sameDeckTile(W.ship.deckPosition,stations.chart.access)")
    browser.click('#mapZoomIn')
    browser.check('return !!chartCamera')
    browser.click('#mapBackToDeck')
    browser.check("return deckVisible()&&sameDeckTile(W.ship.deckPosition,stations.chart.access)")
    for slot in ('aft', 'fore'):
        canvas_press(browser, station_point(browser, 'fitting', slot, 10), mobile)
        browser.wait("""const slot=arguments[0];return $('fittingsDialog').open&&yardSlot===slot
          &&sameDeckTile(W.ship.deckPosition,fittingSlots[slot].access)
          &&$('currentFittings').textContent.includes(fittings[deckFitting(slot)].label);""", slot)
        close_dialog(browser, 'fittingsDialog')
    browser.click('[data-station="workshop"]')
    browser.wait("return $('workshopDialog').open&&sameDeckTile(W.ship.deckPosition,stations.workshop.access)&&craftDecision('planks').allowed")
    close_dialog(browser, 'workshopDialog')
    browser.js('paused=true;render()')
    after = browser.js('return {fittings:W.ship.fittings,inv:W.ship.inv,gold:W.ship.gold}')
    assert before == after, (before, after)


def compare_decks(browser, game, baseline, screenshots):
    browser.cdp('Network.enable')
    browser.cdp('Network.emulateNetworkConditions', offline=True, latency=0, downloadThroughput=0, uploadThroughput=0)
    for device, width, height, dpr in DEVICES:
        mobile = device == 'mobile'
        browser.cdp('Emulation.setDeviceMetricsOverride', width=width, height=height, deviceScaleFactor=dpr, mobile=mobile)
        browser.cdp('Emulation.setTouchEmulationEnabled', enabled=mobile, maxTouchPoints=1)
        load(browser, baseline.as_uri(), False)
        reference = {}
        for name, fittings in CONFIGURATIONS.items():
            open_deck(browser, *fittings)
            reference[name] = (deck_geometry(browser), draw_deck(browser)['pixels'])
        pilots = {}
        for mode in ('legacy', 'pilot01', 'pilot02'):
            pilot = mode != 'legacy'
            url = game.as_uri() + (f'?art={mode}' if pilot else '')
            load(browser, url, pilot)
            wait_for_deck_assets(browser, pilot)
            for name, fittings in CONFIGURATIONS.items():
                open_deck(browser, *fittings)
                reference_geometry, reference_pixels = reference[name]
                assert deck_geometry(browser) == reference_geometry, (device, mode, name)
                frame = draw_deck(browser)
                if pilot:
                    assert frame['pixels'] != reference_pixels, (device, mode, name)
                    check_draw_calls(frame, fittings)
                    if mode == 'pilot01':
                        pilots[name] = frame['pixels']
                    else:
                        assert frame['pixels'] == pilots[name], (device, mode, name)
                else:
                    assert not frame['calls'] and frame['pixels'] == reference_pixels, (device, mode, name)
                if screenshots and name == 'reserve-and-bench' and (not pilot or mode == ('pilot02' if mobile else 'pilot01')):
                    SCREENSHOTS.mkdir(parents=True, exist_ok=True)
                    browser.image(SCREENSHOTS / f'pilot-deck-{device}-{mode}.png')
            if pilot:
                fallback_checks(browser, reference_pixels, frame['pixels'])
            deck_interactions(browser, mobile)
            browser.check("return !navigator.onLine&&!performance.getEntriesByType('resource').some(entry=>/^https?:/.test(entry.name))")
            assert not (errors := browser.severe_errors()), errors
        report(f'{device} · rendu historique identique, quatre images ancrées dans les deux pilotes, secours et interactions conservés hors ligne')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', type=Path, default=ROOT / 'index.html')
    parser.add_argument('--screenshots', action='store_true', help='Recrée quatre captures des ponts historiques et pilotes.')
    options = parser.parse_args()
    with tempfile.TemporaryDirectory() as work, Chromium() as browser:
        compare_decks(browser, options.game.resolve(), reference_game(Path(work)), options.screenshots)


if __name__ == '__main__':
    main()
