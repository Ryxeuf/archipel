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
const result = eval(js + `;(()=>{
  if (!${enabled}) return typeof window.archipelPerf === 'undefined';
  const api = window.archipelPerf;
  if (!api) return null;
  let clock = performance.now();
  Object.defineProperty(performance,'now',{value:()=>clock, configurable:true});
  W.ship.target = {x:W.ship.x+500,y:W.ship.y,manual:true};
  api.reset();
  for (const delta of [16, 20, 40]) frame(clock+=delta);
  const initial = api.report();
  frame(clock+=5000);
  const resumed = api.report();
  for (let i=0; i<620; i++) frame(clock+=16);
  const full = api.report();
  api.reset();
  return {initial,resumed,full,empty:api.report()};
})()`);
if (!enabled) assert.equal(result,true);
else {
  assert.ok(result,'Missing opt-in render API');
  const {initial,resumed,full,empty} = result;
  assert.equal(initial.metrics.frame_ms.count,2);
  assert.equal(initial.metrics.frame_ms.mean,30);
  assert.equal(initial.metrics.frame_ms.p95,40);
  assert.equal(resumed.metrics.frame_ms.count,2);
  assert.equal(full.metrics.frame_ms.count,600);
  assert.equal(full.metrics.frame_ms.mean,16);
  assert.equal(full.metrics.draw_map_ms.count,600);
  assert.equal(full.metrics.draw_map_ms.max,0);
  for (const metric of Object.values(empty.metrics)) assert.equal(metric.count,0);
}
console.log('Render probe PASS',enabled);
