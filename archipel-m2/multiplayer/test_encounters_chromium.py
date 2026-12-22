"""Coordinated /play acceptance run, invoked by test_perf_chromium.py --encounters."""
import time


def encounter(js, cdp, width, barrier):
    a, b = width==1280, width==390
    def wait(expr, seconds=20):
        end=time.monotonic()+seconds
        while time.monotonic()<end:
            if js("return "+expr):
                return
            time.sleep(.09)
        state=js("return [scene,W.ship.x,W.ship.y,nearbyCaptains,$('saleFeedback').textContent,$('radioStatus').textContent]")
        raise AssertionError((width,expr,state))
    def meet():
        barrier.wait(timeout=55)
    def balance():
        return js("return [W.ship.gold,W.ship.inv.wood,W.ship.inv.food,load(),capacity()]")
    def location():
        return js("const r=map.getBoundingClientRect();return [r.x,r.y,r.width,r.height]")
    def click(key):
        js("$('"+key+"').click()")
    def land():
        wait("!networkBusy&&!W.ship.target&&servicePort()?.id==='p0'&&$('context').querySelector('.primary')")
        js("$('context').querySelector('.primary').click();requestCommit()")
        wait("scene==='p0'&&!networkBusy&&!$('quay').hidden")
    def list_wood():
        js("$('lotGood').value='wood';$('lotQty').value=2;$('lotPrice').value=17;$('lotForm').requestSubmit()")
        assert js("return !$('dealCheck').hidden&&$('dealSummary').textContent.includes('17 PO')")
        click('approveDeal')
        wait("$('lotForm').hidden&&!networkBusy")
    def offer():
        wait("$('book').textContent.includes('Acheter')&&$('book').textContent.includes('2 bois')")
        js("$('book').firstChild.click()")

    js("""
        window.encounterErrors=[];
        addEventListener('error',e=>encounterErrors.push(e.message));
        const schedule=window.setInterval;
        window.moreIntervals=0;
        window.setInterval=(...args)=>{moreIntervals++;return schedule(...args)};
    """)
    assert js("return uiMode==='play'&&!scene&&servicePort()?.id==='p0'")
    cdp("Performance.enable",{})
    def listeners():
        cdp("HeapProfiler.collectGarbage",{})
        return next(v['value'] for v in cdp("Performance.getMetrics",{})['metrics'] if v['name']=='JSEventListeners')
    captain=js("return sharedSession.id")
    meet()
    if not a and not b:
        assert js("return setManualBearing({x:52,y:-55})")
        wait("!W.ship.target&&W.ship.y<0&&!nearbyCaptains.length")
    else:
        wait("nearbyCaptains.length===1&&captainHits.length===1&&nearbyCaptains[0].x===52&&nearbyCaptains[0].y===85")
    meet()
    if a or b:
        wait("nearbyCaptains.length===1&&captainHits.length===1")
        other=js("return nearbyCaptains[0].id")
        bounds=location()
        point=js("""const r=map.getBoundingClientRect(),p=captainHits[0];
                    return {x:r.left+p.x,y:r.top+p.y-35}""")
        if b:
            cdp("Emulation.setTouchEmulationEnabled",dict(enabled=True))
            cdp("Input.dispatchTouchEvent",dict(type="touchStart",touchPoints=[point]))
            cdp("Input.dispatchTouchEvent",dict(type="touchEnd",touchPoints=[]))
        else:
            for event in ('mousePressed','mouseReleased'):
                cdp('Input.dispatchMouseEvent',dict(type=event,button='left',clickCount=1,**point))
        wait("!$('airwaves').hidden&&contact==="+str(other))
        assert not js("return W.ship.target")
        before=listeners()
        js("for(let i=0;i<30;i++){$('closeRadio').click();$('playRadio').click()}")
        assert listeners()<=before+2 and location()==bounds
        if b:
            click('closeRadio')
    meet()
    if a:
        js("""$('broadcast').value='<img src=x onerror=alert(1)>';$('transmit').requestSubmit()""")
        wait("$('broadcasts').textContent.includes('Bien reçu')")
    elif b:
        wait("$('playRadio').classList.contains('unread')")
        click('playRadio')
        assert js("return $('broadcasts').textContent.includes('<img')&&!$('broadcasts').querySelector('img')")
        js("$('contacts').firstChild.click();$('contacts').lastChild.click()")
        assert js("return !$('broadcasts').textContent")
        js("$('contacts').lastChild.click();$('broadcast').value='Bien reçu';$('transmit').requestSubmit()")
    meet()
    if a or b:
        assert js("return setManualBearing({x:96,y:85})")
        wait("displayedShip().x>65&&nearbyCaptains.length===1&&!$('airwaves').hidden")
        assert location()==bounds
        click('closeRadio')
        wait("W.ship.x>90&&!W.ship.target")
        assert js("return setManualBearing("+("{x:180,y:85}" if a else "{x:-40,y:85}")+")")
        wait("!W.ship.target&&!nearbyCaptains.length&&!captainHits.length")
        assert js("return !!W.seen.p1")==a
    else:
        assert not js("return broadcasts.length||nearbyCaptains.length")
    meet()
    if a or b:
        click('mapHome')
        land()
        wait("nearbyCaptains.some(p=>p.scene==='p0')")
        click('playRadio')
        assert js("const r=$('airwaves');return r.scrollWidth<=r.clientWidth&&r.getBoundingClientRect().right<=innerWidth")
        if a:
            list_wood()
            wait("W.ship.gold===137&&!networkBusy")
        else:
            offer()
            click('rejectDeal')
            assert balance()==[120,4,18,22,65]
            offer()
            # Commit the POST, then drop the response before the game can read it.
            js("""
              const original=fetch;
              window.fetch=async (url,opt)=>{
                if(opt?.body&&JSON.parse(opt.body).exchange?.action==='buy'){
                  window.fetch=original;
                  const res=await original(url,opt);
                  if(res.ok)window.lostReceipt=true;
                  throw Error('lost receipt');
                }
                return original(url,opt);
              };
            """)
            click('approveDeal')
            wait("window.lostReceipt&&W.ship.gold===103&&!retryPacket&&!networkBusy")
        assert balance()==([137,2,18,20,65] if a else [103,6,18,24,65])
        click('closeRadio')
        click('return')
        assert js("return setManualBearing({x:80,y:85})")
        wait("!W.ship.target&&W.ship.x===80&&!networkBusy")
        saved=js("return [sharedSession.id,W.seen,W.ship.x,W.ship.y,W.ship.gold,W.ship.inv]")
        cdp("Network.emulateNetworkConditions",dict(offline=True,latency=0,downloadThroughput=-1,uploadThroughput=-1))
        wait("!!retryPacket&&!networkBusy")
        cdp("Network.emulateNetworkConditions",dict(offline=False,latency=0,downloadThroughput=-1,uploadThroughput=-1))
        wait("!retryPacket&&!networkBusy")
        assert js("return moreIntervals===0&&!encounterErrors.length")
        cdp('Page.reload',{})
        time.sleep(.6)
        wait("typeof sharedSession!=='undefined'&&!networkBusy&&W.ship.x===80")
        assert saved==js("return [sharedSession.id,W.seen,W.ship.x,W.ship.y,W.ship.gold,W.ship.inv]")
        print("Duo navigation, radio, trade, interruption and resume",width,"PASS",flush=True)
    meet()
    click('mapHome')
    land()
    wait("nearbyCaptains.filter(p=>p.scene==='p0').length===2")
    click('playRadio')
    if a:
        list_wood()
    else:
        offer()
    meet()
    if not a:
        click('approveDeal')
    wait("!networkBusy&&!retryPacket&&!$('book').children.length&&$('dealCheck').hidden")
    if a:
        wait("W.ship.gold===154")
    meet()
    return captain,balance()
