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


class PlayHandler(server.Handler):
    # Reproduce the local /play path prefix. Authentication stays with M2.
    def do_GET(self):
        if self.path.startswith("/play"):
            self.path = self.path[5:] or "/"
            if self.path.startswith("?"):
                self.path="/"+self.path
        super().do_GET()

    def do_POST(self):
        if self.path == "/play/api/sync":
            self.path = "/api/sync"
        super().do_POST()

    def log_message(self,*args):
        pass


def smoke(world,port,width,height,enabled):
    base=f"http://127.0.0.1:{port}"
    opener=build_opener(ProxyHandler({}))
    def request(path,data=None,method="POST"):
        raw=json.dumps(data).encode() if data is not None else None
        req=Request(base+path,data=raw,method=method,headers={"Content-Type":"application/json"})
        with opener.open(req,timeout=25) as response:
            return json.load(response)["value"]
    chrome={"binary":shutil.which("chromium"),"args":["--headless=new","--disable-background-networking",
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
            js("window.archipelPerf.reset()")
            assert js("return Object.values(window.archipelPerf.report().metrics).every(m=>m.count===0)")
        print(json.dumps(result),flush=True)
    finally:
        request(sid,method="DELETE")


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--enabled",action="store_true")
    args=parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        world=server.make_server(("127.0.0.1",0),str(Path(tmp)/"world.sqlite"))
        world.RequestHandlerClass=PlayHandler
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
                    for width,height in ((1280,800),(390,844)):
                        smoke(world,port,width,height,args.enabled)
                finally:
                    driver.terminate()
        finally:
            world.shutdown()
            thread.join()
            world.server_close()


if __name__=="__main__":
    main()
