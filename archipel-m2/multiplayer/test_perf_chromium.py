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
        if width<600:
            # Keep the displayed market fixed while another transaction changes stock.
            def wait_for(script):
                for _ in range(100):
                    if js(script):
                        return
                    time.sleep(.1)
                raise AssertionError(script)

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
        start=js("return displayedShip().x")
        assert js("return !!setManualBearing({x:260,y:85})")
        time.sleep(4)
        delta=js("return displayedShip().x")-start
        assert delta>0,"ship did not move"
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
