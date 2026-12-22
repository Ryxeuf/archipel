"""Maintainer-only smoke test on temporary localhost M2 and fresh Chromium profiles."""
import argparse
import json
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import threading
import time
from urllib.request import build_opener, ProxyHandler, Request

import server
from dev import PlayHandler


market_test_lock=threading.Lock()


class QuietHandler(PlayHandler):
    def log_message(self,*args):
        pass


def smoke(world,port,width,height,enabled,benchmark):
    base=f"http://127.0.0.1:{port}"
    opener=build_opener(ProxyHandler({}))
    def request(path,data=None,method="POST"):
        raw=json.dumps(data).encode() if data is not None else None
        req=Request(base+path,data=raw,method=method,headers={"Content-Type":"application/json"})
        with opener.open(req,timeout=25) as response:
            return json.load(response)["value"]
    binary = shutil.which("google-chrome") or shutil.which("chromium")
    if not binary:
        raise RuntimeError("Install Chrome or Chromium and a matching ChromeDriver")
    chrome={"binary":binary,"args":["--headless=new","--disable-background-networking",
            "--no-first-run","--no-proxy-server","--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1"]}
    caps={"browserName":"chrome","goog:chromeOptions":chrome}
    session=request("/session",{"capabilities":{"alwaysMatch":caps}})
    sid="/session/"+session["sessionId"]
    def js(script):
        return request(sid+"/execute/sync",dict(script=script,args=[]))
    def cdp(cmd,params):
        request(sid+"/goog/cdp/execute",dict(cmd=cmd,params=params))
    try:
        cdp("Emulation.setDeviceMetricsOverride",dict(width=width,height=height,
            deviceScaleFactor=1,mobile=width<600))
        cdp("Network.enable",{})
        cdp("Network.setExtraHTTPHeaders",dict(headers=dict(Authorization=world.authorization.decode())))
        url=f"http://127.0.0.1:{world.server_port}/play"+("?perf=1" if enabled else "")
        request(sid+"/url",dict(url=url))
        for _ in range(60):
            if js("return typeof setManualBearing === 'function' && !networkBusy && !sampling"):
                break
            time.sleep(.15)
        else:
            raise RuntimeError("game initialization failed")
        if js("return typeof window.archipelPerf !== 'undefined'") != enabled:
            raise AssertionError("unexpected diagnostic activation")
        if enabled:
            js("window.archipelPerf.reset()")
        assert js("return !!document.getElementById('perf-panel')")==enabled
        if benchmark:
            js("""
                const water=drawChartWater;
                window.waterTime=0;
                drawChartWater=function(...args){
                    const start=performance.now();
                    water(...args);
                    window.waterTime+=performance.now()-start;
                };
            """)
            for enriched in (False,True):
                for mode in ('centered','global'):
                    if enriched:
                        js("""
                            for(let x=-64;x<64;x++)for(let y=-64;y<64;y++)W.cells[x+','+y]=1;
                            rebuildChart();
                        """)
                    js("resetDeck('"+('chart' if mode=='global' else 'closed')+"');render();syncChartMode();")
                    assert js("return chartMode")==mode
                    js("window.archipelPerf.reset();window.waterTime=0")
                    started=time.monotonic()
                    samples=[]
                    for segment in range(8):
                        direction=1 if segment%2==0 else -1
                        assert js("const s=displayedShip();return !!setManualBearing({x:s.x+("+str(direction*215)+"),y:s.y})")
                        time.sleep(max(0,started+7.5*(segment+1)-time.monotonic()))
                        samples.append(js("return {...window.archipelPerf.report(),water_ms:window.waterTime}"))
                        assert samples[-1]['metrics']['frame_ms']['count']>0
                        assert js("return chartMode")==mode
                        js("window.archipelPerf.reset();window.waterTime=0")
                    print(json.dumps(dict(width=width,height=height,mode=mode,enriched=enriched,
                          seconds=round(time.monotonic()-started,2),samples=samples)),flush=True)
            return
        def wait_for(script, attempts=100):
            for _ in range(attempts):
                if js(script):
                    return
                time.sleep(.1)
            raise AssertionError(script)

        assert js("""
            return !('seed' in W) && typeof generate==='undefined' &&
                all().length===1 && island('p0') && W.missions.length===1 &&
                !W.missions[0].destination && !W.adventure.wreck &&
                !('chunks' in JSON.parse(snapshot(true))) && !JSON.parse(snapshot()).seed;
        """)
        with market_test_lock:
            if width<600:
                # Keep the displayed market fixed while another transaction changes stock.
                def set_stock(good,quantity):
                    with server.connect(world.database) as db:
                        db.execute("BEGIN IMMEDIATE")
                        db.execute("UPDATE supplies SET quantity=? WHERE name=?",
                                   (quantity,'port:p0:'+good))
                        db.execute("UPDATE ocean SET updated=?",(time.time(),))
                        db.commit()

                set_stock('wood',30)
                set_stock('food',95)
                wait_for("return !networkBusy && servicePort()?.stock.wood===30 && servicePort()?.stock.food===95")
                wait_for("""
                    if(networkBusy)return false;
                    networkBusy=true;
                    openService('marketDialog');
                    window.marketTestMarker=true;
                    return true;
                """)
                set_stock('wood',25)
                js("""
                    networkBusy=false;
                    const button=document.querySelector('[data-trade="woodbuy"]');
                    button.click();
                    button.click();
                """)
                wait_for("return !networkBusy && !pendingMarket && marketQuote?.total===60")
                assert js("""
                    return window.marketTestMarker && $('marketDialog').open &&
                        W.ship.gold===120 && W.ship.inv.wood===4 &&
                        servicePort().stock.wood===25 &&
                        !$('marketConfirmation').hidden &&
                        $('marketConfirm').textContent.includes('60 PO') &&
                        $('marketDialog').getBoundingClientRect().right<=innerWidth;
                """)
                js("$('marketConfirm').click();")
                wait_for("return !networkBusy && !pendingMarket && W.ship.gold===60")
                assert js("""
                    return W.ship.inv.wood===9 && servicePort().stock.wood===20 &&
                        $('marketConfirmation').hidden && W.stats.trades===1;
                """)
                wait_for("if(networkBusy)return false;networkBusy=true;return true;")
                set_stock('food',0)
                js("networkBusy=false;document.querySelector('[data-trade=foodbuy]').click();")
                wait_for("return !networkBusy && !pendingMarket && servicePort().stock.food===0")
                assert js("""
                    return window.marketTestMarker && $('marketDialog').open &&
                        $('marketFeedback').textContent.includes('Stock insuffisant') &&
                        W.ship.gold===60 && W.ship.inv.food===18 && W.stats.trades===1 &&
                        document.querySelector('[data-trade=foodbuy]').disabled;
                """)
                js("$('marketDialog').close();")
                print("Mobile market confirmation and stock conflict PASS",flush=True)
            # Simulate the visibility event while a request is interrupted, including
            # a response discarded only after the actual HTTP transaction commits.
            for after_commit in (False,True):
                wait_for("return !networkBusy && !retryPacket")
                wait_for("""
                    if(networkBusy||retryPacket)return false;
                    window.resumeMarker=true;
                    window.savedFetch=window.fetch;
                    window.before={gold:W.ship.gold,wood:W.ship.inv.wood,trades:W.stats.trades};
                    const port=servicePort();
                    const side=W.ship.inv.wood>=5?'sell':'buy';
                    window.expectedMarket={gold:W.ship.gold+(side==='buy'?-1:1)*5*price(port,'wood',side),
                        wood:W.ship.inv.wood+(side==='buy'?5:-5),trades:W.stats.trades+1};
                    openService('marketDialog');
                    window.fetch=async (url,options)=>{
                        if(url.endsWith('/sync')){
                            window.fetch=window.savedFetch;
                            if(AFTER)await window.savedFetch(url,options);
                            Object.defineProperty(document,'hidden',{configurable:true,value:true});
                            document.dispatchEvent(new Event('visibilitychange'));
                            throw Error('test network interruption');
                        }
                        return window.savedFetch(url,options);
                    };
                    trade('wood',side,5*price(port,'wood',side),port.id);
                    return true;
                """.replace('AFTER','true' if after_commit else 'false'))
                wait_for("return away && !networkBusy && !!retryPacket")
                js("delete document.hidden;document.dispatchEvent(new Event('visibilitychange'));")
                wait_for("return !away && !networkBusy && !retryPacket && !pendingMarket")
                assert js("""
                    return window.resumeMarker && $('marketDialog').open &&
                        W.ship.gold===window.expectedMarket.gold &&
                        W.ship.inv.wood===window.expectedMarket.wood &&
                        W.stats.trades===window.expectedMarket.trades;
                """)
                js("$('marketDialog').close();")
            print("Browser interruption before and after market commit PASS",flush=True)
            # First transport contract, using the player menus and actual confirmed orders.
            with server.connect(world.database) as db:
                db.execute("UPDATE supplies SET quantity=95 WHERE name='port:p0:food'")
            wait_for("return !networkBusy && !!W.contracts.offer && servicePort()?.stock.food>=5")
            js("$('playMissions').click();")
            assert js("""
                return $('missionsDialog').open && !$('transportContract').hidden &&
                    $('transportContract').textContent.includes('Récompense : 50 PO') &&
                    $('missionsDialog').getBoundingClientRect().right<=innerWidth;
            """)
            js("""
                const button=[...$('transportContract').querySelectorAll('button')]
                    .find(b=>b.textContent==='Accepter le contrat');
                button.click();
                button.click();
            """)
            wait_for("return !networkBusy && !pendingContract && !!W.contracts.active")
            assert js("""
                return $('transportContract').textContent.includes('Contrat accepté') &&
                    chartPoints().some(p=>p.id===W.contracts.active.destination&&p.mission) &&
                    portChoices().some(p=>p.id===W.contracts.active.destination);
            """)
            js("$('missionsDialog').close();$('playJournal').click();")
            assert js("return $('journalTransport').textContent.includes('Récompense : 50 PO')")
            js("$('journalDialog').close();")
            # Sell down to an incomplete lot, then discover and buy the missing cargo.
            js("openService('marketDialog');")
            def food_trade(side):
                before=js("return W.ship.inv.food")
                js("document.querySelector('[data-trade=food"+side+"]').click();")
                for _ in range(4):
                    wait_for("return !networkBusy && !pendingMarket")
                    if not js("return !!marketQuote"):
                        break
                    js("$('marketConfirm').click();")
                wait_for("return W.ship.inv.food==="+str(before+(5 if side=='buy' else -5)))
            while js("return W.ship.inv.food>=5"):
                food_trade('sell')
            assert js("return $('marketContract').textContent.includes('manquant(s)')")
            food_trade('buy')
            js("$('marketDialog').close();$('playMissions').click();")
            assert js("return $('transportContract').textContent.includes('Cargaison prête')")
            destination=js("return W.contracts.active.destination")
            js("""
                const button=[...$('transportContract').querySelectorAll('button')]
                    .find(b=>b.textContent.startsWith('Cap '));
                button.click();
            """)
            wait_for("return !networkBusy && !!W.ship.target")
            wait_for("return !networkBusy && servicePort()?.id==="+json.dumps(destination), attempts=250)
            js("$('playMissions').click();")
            before=js("return {gold:W.ship.gold,food:W.ship.inv.food}")
            js("""
                const button=[...$('transportContract').querySelectorAll('button')]
                    .find(b=>b.textContent==='Livrer la cargaison');
                button.click();
                button.click();
            """)
            wait_for("return !networkBusy && !pendingContract && !W.contracts.active")
            assert js("""
                return W.ship.gold===GOLD && W.ship.inv.food===FOOD &&
                    W.contracts.completed.p0===true &&
                    $('transportContract').textContent.includes('Contrat livré : +50 PO');
            """.replace('GOLD',str(before['gold']+50)).replace('FOOD',str(before['food']-5)))
            js("$('missionsDialog').close();")
            print("First contract, market, navigation and delivery "+str(width)+"px PASS",flush=True)
        # A fixed viewport must keep the same bounds when the navigation readouts,
        # warnings and contextual actions appear, disappear or wrap.
        chart_geometry = """
            const map=$('map').getBoundingClientRect();
            const hud=$('playHud').getBoundingClientRect();
            const dock=$('gameDock').getBoundingClientRect();
            return [map.x,map.y,map.width,map.height,hud.height,dock.y];
        """
        geometry=js(chart_geometry)
        assert geometry[2]>0 and geometry[3]>=148, geometry
        layout=js("""
            const map=$('map'), footer=map.closest('#maritime').querySelector('.map-footer');
            const bounds=()=>JSON.stringify([map.getBoundingClientRect().toJSON(),
                $('playHud').getBoundingClientRect().height,$('gameDock').getBoundingClientRect().y]);
            const before=bounds(), context=$('context'), ship=W.ship;
            const target=ship.target, hp=ship.hp, scroll=footer.scrollTop;
            const status=$('mapStatus'), encounter=$('mapAdventure'), weather=$('mapWeather'), stop=$('mapStop');
            const items=[status,encounter,weather,stop];
            const saved=items.map(e=>[e.hidden,e.textContent]);
            const action=document.createElement('button');
            action.textContent='Services du port';
            try {
                ship.target={x:ship.x+12345,y:ship.y};
                ship.hp=25;
                renderGameHud();
                status.textContent='Cap manuel · 999 s · Trajet 100 % · Cap enregistré · M2.2.4c · 60 FPS · 9999 ms';
                encounter.hidden=false;
                encounter.textContent='Rencontre en mer';
                stop.hidden=false;
                weather.hidden=false;
                weather.textContent=('Météo · Vents contraires · prochain relevé J123456 · 00 h ').repeat(12);
                context.append(action);
                const hud=$('playHud').getBoundingClientRect();
                footer.scrollTop=footer.scrollHeight;
                return {before,after:bounds(),contextInFooter:context.parentElement===footer,
                    scrollTop:footer.scrollTop,scrollHeight:footer.scrollHeight,clientHeight:footer.clientHeight,
                    hudRight:hud.right,viewport:innerWidth,distance:$('playHud').textContent.includes('Distance')};
            } finally {
                action.remove();
                footer.scrollTop=scroll;
                items.forEach((e,i)=>{e.hidden=saved[i][0];e.textContent=saved[i][1]});
                ship.target=target;
                ship.hp=hp;
                renderGameHud();
            }
        """)
        assert layout["before"]==layout["after"] and layout["contextInFooter"] and layout["scrollTop"]>0 and layout["scrollHeight"]>layout["clientHeight"] and layout["hudRight"]<=layout["viewport"] and layout["distance"], layout
        assert js(chart_geometry)==geometry
        start=js("return displayedShip().x")
        assert js("return !!setManualBearing({x:260,y:85})")
        time.sleep(4)
        delta=js("return displayedShip().x")-start
        assert delta>0,"ship did not move"
        assert js(chart_geometry)==geometry, "chart resized during the voyage"
        print("Stable navigation layout "+str(width)+"px PASS",flush=True)
        result=dict(width=width,height=height,enabled=enabled,displacement=round(delta,2),
                    browser=session["capabilities"]["browserVersion"])
        if enabled:
            report=js("return window.archipelPerf.report()")
            assert set(report)=={"metrics","context","capacity","version"}
            for key in ("frame_ms","draw_map_ms"):
                assert 0<report["metrics"][key]["count"]<=600
            assert js("""
                const p=document.getElementById('perf-panel');
                p.open=true;
                return p.querySelector('summary').textContent.includes('FPS');
            """)
            time.sleep(1.2)
            result['metrics']=report['metrics']
            result['context']=report['context']
            assert js("""
                const p=document.getElementById('perf-panel');
                return p.querySelector('pre').textContent.includes('Application')
                    && p.getBoundingClientRect().right<=innerWidth;
            """)
            assert js("""
                const p=document.getElementById('perf-panel');
                const original=HTMLAnchorElement.prototype.click, fetch0=window.fetch;
                let requests=0;
                window.fetch=(...args)=>{requests++;return fetch0(...args)};
                HTMLAnchorElement.prototype.click=function(){
                    window.exportName=this.download;
                    window.exportData=fetch0(this.href).then(r=>r.json());
                };
                try {
                    window.expected=window.archipelPerf.report();
                    p.querySelectorAll('button')[1].click();
                    p.querySelector('button').click();
                    return requests===0 && window.exportName==='archipel-perf.json'
                      && Object.values(window.archipelPerf.report().metrics).every(m=>m.count===0);
                } finally {
                    HTMLAnchorElement.prototype.click=original;
                    window.fetch=fetch0;
                }
            """)
            assert js("return window.exportData.then(x=>JSON.stringify(x)===JSON.stringify(window.expected))")
            assert set(report['context'])=={'canvas_width','canvas_height','cells','points','sectors'}
        # Refresh during a real passage, retaining the captain and plotted course.
        wait_for("if(networkBusy||retryPacket)return false;const s=displayedShip();return !!setManualBearing({x:s.x+215,y:s.y})")
        wait_for("return !networkBusy && !retryPacket && !!W.ship.target")
        before=js("return {id:sharedSession.id,target:W.ship.target,x:W.ship.x,gold:W.ship.gold,wood:W.ship.inv.wood}")
        request(sid+"/refresh",{})
        wait_for("return typeof W!=='undefined' && !networkBusy && !retryPacket && !!W.ship.target")
        after=js("return {id:sharedSession.id,target:W.ship.target,x:W.ship.x,gold:W.ship.gold,wood:W.ship.inv.wood}")
        assert after["id"]==before["id"] and after["target"]==before["target"]
        assert after["x"]>=before["x"] and after["gold"]==before["gold"] and after["wood"]==before["wood"]
        before_stop=js(chart_geometry)
        js("$('mapStop').click();")
        wait_for("return !networkBusy && !retryPacket && !W.ship.target")
        assert js(chart_geometry)==before_stop, "chart resized when stopping the voyage"
        # Exercise the actual browser commands and the filtered reload, on both screens.
        js("$('mapHome').click()")
        wait_for("return !networkBusy && servicePort()?.id==='p0'", attempts=300)
        js("$('openAdventures').click();$('adventureStart').click()")
        wait_for("return !networkBusy && adventureDestination()?.adventure==='wreck'")
        js("""
            $('adventuresClose').click();
            $('playMissions').click();
            $('missionCards').querySelector('[data-mission-action=accept]').click();
        """)
        wait_for("return !networkBusy && !!activeMaritimeMissions()[0]?.destination")
        check = """
            const d=activeMaritimeMissions()[0].destination;
            return !W.seen[d.id] && !W.cartography.surveyed[d.id] && !island(d.id).stock &&
                chartPoints().some(p=>p.id===d.id&&p.mission) &&
                chartPoints().some(p=>p.adventure==='wreck') &&
                !W.adventure.treasure && !('seed' in JSON.parse(snapshot()));
        """
        assert js(check)
        request(sid+"/refresh",{})
        wait_for("return typeof W!=='undefined' && !networkBusy && !retryPacket && !!W.missions.length")
        assert js(check)
        print("Personal chart, home, mission and adventure "+str(width)+"px PASS",flush=True)
        print(json.dumps(result),flush=True)
    finally:
        request(sid,method="DELETE")


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--enabled",action="store_true")
    parser.add_argument("--benchmark",action="store_true")
    args=parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        world=server.make_server(("127.0.0.1",0),str(Path(tmp)/"world.sqlite"))
        world.RequestHandlerClass=QuietHandler
        thread=threading.Thread(target=world.serve_forever,daemon=True)
        thread.start()
        try:
            with socket.socket() as sock:
                sock.bind(("127.0.0.1",0))
                port=sock.getsockname()[1]
            with subprocess.Popen(["chromedriver","--port="+str(port)],stdout=subprocess.DEVNULL,
                                  stderr=subprocess.DEVNULL) as driver:
                try:
                    for _ in range(60):
                        if driver.poll() is not None:
                            raise RuntimeError("ChromeDriver exited")
                        try:
                            with socket.create_connection(("127.0.0.1",port),timeout=.2):
                                break
                        except OSError:
                            time.sleep(.1)
                    else:
                        raise TimeoutError("ChromeDriver startup")
                    from concurrent.futures import ThreadPoolExecutor
                    with ThreadPoolExecutor(max_workers=2) as pool:
                        clients=[pool.submit(smoke,world,port,w,h,args.enabled or args.benchmark,args.benchmark)
                                 for w,h in ((1280,800),(390,844))]
                        for client in clients:
                            client.result()
                finally:
                    driver.terminate()
        finally:
            world.shutdown()
            thread.join()
            world.server_close()


if __name__=="__main__":
    main()
