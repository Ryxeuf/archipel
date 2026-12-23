const fs=require('fs');
global.window=global;global.innerWidth=420;global.innerHeight=800;
function noop(){}
global.addEventListener=global.setInterval=global.requestAnimationFrame=noop;
global.location={search:'',href:'https://example.org/play'};
global.ResizeObserver=class{observe(){}};
global.Image=class{};global.localStorage={getItem:()=>null,setItem:noop};
const nodes={};
const mock=()=>new Proxy({clientWidth:400,clientHeight:460,children:[],dataset:{},style:{setProperty:noop,removeProperty:noop},classList:{add:noop,remove:noop,toggle:noop,contains:()=>false},createLinearGradient:mock,createRadialGradient:mock,getContext:mock,querySelector:mock,querySelectorAll:()=>[],getBoundingClientRect:()=>({width:400,height:460}),measureText:()=>({width:40}),open:false,hidden:false,value:'',options:[]},{get:(o,k)=>k in o?o[k]:noop});
global.document=mock();document.body=mock();document.documentElement=mock();document.createElement=mock;document.getElementById=k=>nodes[k]??=mock();document.fullscreenElement=null;
global.fetch=async()=>{throw Error()};
let boot={id:1,revision:0,state:null,hour:0};
const js=fs.readFileSync(process.argv[2]||'play.html','utf8').split('<script>')[1].split('</script>')[0].replace('/*__PERF_COLLECTOR__*/',()=>fs.readFileSync('perf-probe.js','utf8')).replace('/*__SAILING_RULES__*/',()=>fs.readFileSync('sailing.js','utf8')).replace('__ARCH_BOOT__',btoa(JSON.stringify(boot)));
global.Path2D=class{rect(){}};
const result=eval(js+`;(()=>{
    const initial=W.ship.x;
    W.ship.target={x:initial+500,y:W.ship.y,manual:true};
    const speed=navigationSpeed();
    let last=initial,stalls=0,maxStep=0;
    let clock=0;
    Object.defineProperty(performance,'now',{value:()=>clock,configurable:true});
    for(let i=0;i<600;i++){
      clock=i*1000/60;
      if([0,53,144,377,452,522,599].includes(i)){
        const sent=JSON.parse(snapshot()),world=structuredClone(sent);
        const lag=i===377?420:i===452?90:0;
        world.ship.x=initial+speed*(clock-lag)/1000;
        applyServerWorld(sent,{world,hour:W.time,settlement:{}});
      }
      drawMap(true);
      const x=displayedShip().x;
      if(i&&x-last<0.0001)stalls++;
      maxStep=Math.max(maxStep,Math.abs(x-last));
      last=x;
    }
    const before=W.ship.x;
    clock+=8000;
    const capped=displayedShip().x<=before+speed*6+0.001;
    W.ship.target=null;
    return {stalls,maxStep,capped,stop:displayedShip().x===before,width:map.width}
  })()`);
console.log(result);
if(!process.argv[2]&&(result.stalls||!result.capped||!result.stop))process.exitCode=1;

// Exercise the actual frame loop and Canvas coordinates at a fixed clock.
if(!process.argv[2]){
  const assert=require('node:assert/strict');
  const scheduled=[];
  let timers=0,listeners=0;
  global.requestAnimationFrame=callback=>scheduled.push(callback);
  global.setInterval=()=>++timers;
  global.addEventListener=document.addEventListener=()=>++listeners;
  eval(js+`;(()=>{
    let now=1000;
    Object.defineProperty(performance,'now',{value:()=>now,configurable:true});
    // Screen y grows south. A westerly bearing mirrors only the horizontal axis.
    for(const [x,y,frame,mirror] of [
      [0,-1,'north',false],[1,-1,'northeast',false],[1,0,'east',false],[1,1,'southeast',false],
      [0,1,'south',false],[-1,1,'southeast',true],[-1,0,'east',true],[-1,-1,'northeast',true]
    ]) {
      const course=shipBearing({x:52,y:85,target:{x:52+x,y:85+y}});
      assert.equal(course.frame,frame);
      assert.equal(course.mirror,mirror);
    }
    assert.equal(shipBearing({x:52,y:85,target:{x:52,y:85}}),null);
    assert.equal(shipBearing({x:52,y:85,target:null}),null);
    // Compare the actual sprite, mirror and wake before arrival and after stop.
    const drawCalls=[],transforms=[];
    let wakes=0;
    const methods={drawImage:ctx.drawImage,scale:ctx.scale,stroke:ctx.stroke};
    headings.naturalWidth=512;
    harborSprites.sloop={};
    ctx.drawImage=(...args)=>drawCalls.push(args);
    ctx.scale=(...args)=>transforms.push(args);
    ctx.stroke=()=>wakes++;
    function captureShip(target){
      drawCalls.length=transforms.length=wakes=0;
      drawPlayer(200,150,{x:52,y:85,target},1.4);
      return {images:[...drawCalls],mirrors:[...transforms],wakes};
    }
    const west=captureShip({x:10,y:100});
    assert.equal(west.wakes,1);
    for(const target of [null,{x:52,y:85},null]) {
      const idle=captureShip(target);
      assert.deepEqual(idle.images,west.images,'stop or arrival retains the sprite');
      assert.deepEqual(idle.mirrors,west.mirrors,'stop retains the western mirror');
      assert.equal(idle.wakes,0,'no wake while stationary');
    }
    const north=captureShip({x:52,y:1});
    assert.notDeepEqual(north.images,west.images,'a new destination changes the sprite');
    assert.deepEqual(captureShip(null).images,north.images);
    Object.assign(ctx,methods);
    delete headings.naturalWidth;
    delete harborSprites.sloop;
    const portSizes=[];
    harborSprites.harbor={};
    const originalImage=ctx.drawImage;
    ctx.drawImage=(image,x,y,w,h)=>portSizes.push([x,y,w,h]);
    for(const height of [420,202]) {
      map.clientHeight=height;
      const view=mapView([], {x:52,y:85});
      const boxes=[{x:52,y:85},{x:153,y:49},{x:180,y:170}];
      for(const point of boxes)drawIsland({port:true},view.X(point.x),view.Y(point.y),1,view.scale);
      const [a,b,c]=harborHits;
      assert.ok(a.left+a.width+20<b.left && b.top+b.height+20<c.top);
      harborHits.length=0;
    }
    assert.equal(portSizes.length,6);
    assert.deepEqual(portSizes.slice(0,3).map(r=>r.slice(2)),portSizes.slice(3).map(r=>r.slice(2)));
    map.clientHeight=460;
    ctx.drawImage=originalImage;
    delete harborSprites.harbor;
    const startX=W.ship.x,y=W.ship.y;
    W.ship.target={x:startX+500,y,portId:'p0'};
    trackPassage(W.ship,now);
    const speed=navigationSpeed();
    for(let i=1;i<=12;i++){
      now+=500;
      const before=displayedShip();
      const position=startX+speed*(i*.5-(i%2?.2:0));
      const sent=JSON.parse(snapshot()),world=structuredClone(sent);
      world.ship.x=position;
      applyServerWorld(sent,{world,hour:W.time,settlement:{}});
      assert.equal(W.ship.x,position);
      assert.equal(displayedShip().x,before.x);
      assert.ok(displayedShip(now+500).x>before.x);
    }
    const before=displayedShip();
    const update=structuredClone(W);
    update.ship.x=before.x+speed*8;
    applyServerWorld(JSON.parse(snapshot()),{world:update,hour:W.time,settlement:{}});
    assert.equal(displayedShip().x,W.ship.x,'major authoritative correction');
    W.ship.target={x:W.ship.x+10,y,portId:'p0'};
    trackPassage(W.ship,now);
    now+=10000;
    assert.equal(displayedShip().x,W.ship.target.x,'never sail past a port');
    const arrival=structuredClone(W);
    arrival.ship.x=W.ship.target.x;
    arrival.ship.target=null;
    applyServerWorld(JSON.parse(snapshot()),{world:arrival,hour:W.time,settlement:{}});
    assert.equal(displayedShip(),W.ship);
    const x=W.ship.x;
    const original=drawBoat;
    let boats={};
    drawBoat=(px,py,color,...args)=>{
      boats[color]=mapView().worldX(px);
      original(px,py,color,...args);
    };
    const counts=[timers,listeners];
    const step=ms=>{
      boats={};
      now+=ms;
      assert.equal(scheduled.length,1);
      scheduled.shift()(now);
      assert.equal(scheduled.length,1);
      return boats['#64e5ff'];
    };
    const observe=(offset,id=2)=>{receiveCaptains([{id,x:x+offset,y}],now);drawMap()};
    observe(0);
    now+=1000;
    observe(20);
    const mid=step(500);
    assert.ok(mid>x && mid<x+20,'peer must move even while observer is stopped');
    assert.equal(nearbyCaptains[0].x,x+20);
    observe(20); // repeated checkpoint cannot restart interpolation
    const end=step(700);
    assert.equal(end,x+20);
    now+=430;
    observe(0);
    const turn=step(200);
    assert.ok(turn>x && turn<end);
    observe(30);
    assert.ok(Math.abs(step(1)-turn)<.1,'turn from displayed position');
    assert.equal(step(5000),x+30);
    boats={};
    receiveCaptains([],now);
    drawMap();
    assert.equal(boats['#64e5ff'],undefined);
    observe(15);
    drawMap();
    assert.equal(boats['#64e5ff'],x+15);
    observe(vision()+1);
    boats={};
    drawMap();
    assert.equal(boats['#64e5ff'],undefined,'visibility uses actual received coordinates');
    // The observer sails back into sight of the same (unchanged) sample.
    W.ship.x+=10;
    drawMap();
    const reentered=boats['#64e5ff'];
    assert.equal(reentered,x+vision()+1);
    observe(20);
    assert.ok(Math.abs(boats['#64e5ff']-reentered)<.01,'re-entry loses the visible anchor');
    // During a network outage the observer can move past the last stale
    // checkpoint for a single frame, just before a fresh position arrives.
    receiveCaptains([],now);
    W.ship.x=x;
    observe(vision()-.2);
    W.ship.x=x-.5;
    boats={};
    drawMap();
    assert.equal(boats['#64e5ff'],undefined);
    now+=17;
    observe(5);
    assert.ok(boats['#64e5ff']>x+60 && boats['#64e5ff']<=W.ship.x+vision());
    W.ship.x=x;
    const fleet=offset=>{
      const world=structuredClone(W);
      world.npcs=[{id:2,x:x+offset,y,name:'Marchand'}];
      applyServerWorld(JSON.parse(snapshot()),{world,hour:W.time,settlement:{}});
    };
    fleet(0);
    now+=4000;
    fleet(5);
    drawMap();
    step(2000);
    assert.ok(boats['#d2ded2']>x && boats['#d2ded2']<x+5);
    assert.equal(W.npcs[0].x,x+5);
    for(let i=0;i<3600;i++){
      observe(i%30,100+i);
      step(1000);
      assert.ok(captainTracks.size<=1);
    }
    assert.deepEqual([timers,listeners],counts);
    console.log('Reconciliation, remote traffic, visibility and bounded frame loop PASS');
  })()`);
}
