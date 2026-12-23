const fs=require('fs');
global.window=global;global.innerWidth=420;global.innerHeight=800;
function noop(){}
global.addEventListener=global.setInterval=global.requestAnimationFrame=noop;
global.location={search:process.argv.includes('--enabled')?'?perf=1':'',href:'https://example.org/play'};
global.ResizeObserver=class{observe(){}};
global.Image=class{};global.localStorage={getItem:()=>null,setItem:noop};
const nodes={};
const mock=()=>new Proxy({clientWidth:400,clientHeight:460,children:[],dataset:{},style:{setProperty:noop,removeProperty:noop},classList:{add:noop,remove:noop,toggle:noop,contains:()=>false},createLinearGradient:mock,createRadialGradient:mock,getContext:mock,querySelector:mock,querySelectorAll:()=>[],getBoundingClientRect:()=>({width:400,height:460}),measureText:()=>({width:40}),open:false,hidden:false,value:'',options:[]},{get:(o,k)=>k in o?o[k]:noop});
global.document=mock();document.body=mock();document.documentElement=mock();document.createElement=mock;document.getElementById=k=>nodes[k]??=mock();document.fullscreenElement=null;
global.fetch=async()=>{throw Error()};
let boot={id:1,revision:0,state:null,hour:0};
const js=fs.readFileSync('play.html','utf8').split('<script>')[1].split('</script>')[0].replace('/*__PERF_COLLECTOR__*/',()=>fs.readFileSync('perf-probe.js','utf8')).replace('/*__SAILING_RULES__*/',()=>fs.readFileSync('sailing.js','utf8')).replace('__ARCH_BOOT__',btoa(JSON.stringify(boot)));
global.Path2D=class{rect(){}};
const assert=require('node:assert/strict');
const enabled=process.argv.includes('--enabled');
document.hidden=false;
eval(js+`; (async()=>{
  await new Promise(resolve=>setImmediate(resolve));
  const probe=window.archipelPerf;
  assert.equal(!!probe,enabled,'probe activation');
  if (probe) probe.reset();
  let time=100,mode='ok';
  const calls=[];
  Object.defineProperty(performance,'now',{value:()=>time,configurable:true});
  global.fetch=async (url,options)=>{
    calls.push(url);
    time+=5;
    return {ok:mode!=='http',status:mode==='http'?503:200,json:async()=>{
      time+=7;
      if(mode==='parse')throw Error('invalid JSON');
      if(url==='/play/api/positions')
        return {revision:sharedSession.revision,age:0,x:W.ship.x,y:W.ship.y,peers:[]};
      const world=JSON.parse(options.body).world;
      world.cells={};
      return {world,revision:sharedSession.revision+1,hour:W.time,settlement:{},peers:[],messages:[]};
    }};
  };
  retryPacket=null;
  await publishWorld();
  W.ship.target={x:W.ship.x+300,y:W.ship.y,manual:true};
  await samplePassage();
  for(mode of ['http','parse']){
    await publishWorld();
    await samplePassage();
  }
  assert.deepEqual(calls,Array(3).fill(['/play/api/sync','/play/api/positions']).flat());
  if (probe) {
    const report=probe.report();
    for(const key of ['positions_ms','sync_ms']) {
      assert.equal(report.metrics[key].count,1,key);
      assert.equal(report.metrics[key].mean,12,key);
    }
    assert.equal(report.metrics.apply_snapshot_ms.count,1);
    assert.equal(report.metrics.apply_snapshot_ms.mean,0);
    probe.reset();
    for(const metric of Object.values(probe.report().metrics))assert.equal(metric.count,0);
  }
  // A read started before an order must never overwrite that order's newer view.
  let finish;
  global.fetch=()=>new Promise(resolve=>{finish=resolve});
  const pending=samplePassage();
  const revision=sharedSession.revision;
  const oldX=W.ship.x;
  global.fetch=async (url,options)=>{
    const world=JSON.parse(options.body).world;
    world.ship.x=oldX+10;
    return {ok:true,json:async()=>({world,revision:revision+1,hour:W.time,
      settlement:{book:[]},peers:[{id:2,x:oldX+20,y:85}],messages:[]})};
  };
  await publishWorld();
  const accepted=animation;
  finish({ok:true,json:async()=>({revision,age:0,x:oldX,y:85,peers:[]})});
  await pending;
  assert.equal(animation,accepted);
  assert.equal(sharedSession.revision,revision+1);
  assert.equal(W.ship.x,oldX+10);
  assert.equal(nearbyCaptains[0].id,2);
  assert.equal(networkBusy||sampling,false);
  // A stale full receipt must not replace the current revision, even on a retry.
  await publishWorld();
  assert.ok(retryPacket);
  assert.equal(nearbyCaptains[0].id,2);
  assert.equal(sharedSession.revision,revision+1);
  assert.equal(animation,accepted);
  const packet=retryPacket;
  global.fetch=async (url,options)=>{
    assert.equal(options.body,packet);
    const world=JSON.parse(packet).world;
    return {ok:true,json:async()=>({world,revision:revision+2,hour:W.time,
      settlement:{book:[]},peers:[],messages:[]})};
  };
  await publishWorld();
  assert.equal(retryPacket,null);
  assert.equal(sharedSession.revision,revision+2);
  assert.equal(nearbyCaptains.length,0);
  // A lost response can return an old but valid receipt on retry. Do not
  // jump back to its checkpoint while waiting for the next live sample.
  W.ship.target={x:W.ship.x+210,y:W.ship.y,manual:true};
  trackPassage(W.ship,time);
  global.fetch=async()=>{throw Error('response lost')};
  await publishWorld();
  time+=3000;
  const progressed=displayedShip().x;
  global.fetch=async(url,options)=>{
    const world=JSON.parse(options.body).world;
    return {ok:true,json:async()=>({world,revision:revision+3,hour:W.time,
      settlement:{book:[]},peers:[],messages:[]})};
  };
  await publishWorld();
  assert.ok(progressed>W.ship.x+30);
  assert.equal(displayedShip().x,progressed,'old receipt rewound the ship');
  let commits=0;
  requestCommit=()=>commits++;
  W.ship.target={x:W.ship.x+300,y:W.ship.y,manual:true};
  const signal={revision:sharedSession.revision,age:0,x:W.ship.x,y:W.ship.y,peers:[],discoveries:W.stats.discoveries};
  global.fetch=async()=>({ok:true,json:async()=>signal});
  await samplePassage();
  assert.equal(commits,0);
  signal.discoveries++;
  await samplePassage();
  assert.equal(commits,1,'confirmed discovery must bypass periodic full sync');
  assert.equal(W.stats.discoveries,signal.discoveries-1,'sample cannot grant a discovery');
  console.log('Network timings, stale receipts and out-of-order positions PASS',enabled);
})()`).catch(error=>{console.error(error);process.exitCode=1});
