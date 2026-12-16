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
const result=eval(js+`;(()=>{
  if(!${enabled})return {disabled:typeof window.archipelPerf==='undefined'};
  if(!window.archipelPerf)return {missing:true};
  const api=window.archipelPerf;
  api.reset();
  let clock=performance.now();
  Object.defineProperty(performance,'now',{value:()=>clock,configurable:true});
  W.ship.target={x:W.ship.x+500,y:W.ship.y,manual:true};
  for(let i=0;i<800;i++){
    clock+=16;
    frame(clock);
  }
  const sent=JSON.parse(snapshot()),world=structuredClone(sent);
  applyServerWorld(sent,{world,hour:W.time,settlement:{}});
  return api.report();
})()`);
if(!enabled){assert.deepEqual(result,{disabled:true});console.log('Perf disabled PASS');}
else{
  assert.ok(result && !result.missing,'Missing opt-in performance API');
  assert.equal(result.version,1);
  assert.equal(result.capacity,600);
  assert.ok(result.metrics && typeof result.metrics==='object');
  for(const key of ['frame_ms','draw_map_ms','apply_snapshot_ms','positions_ms','sync_ms']){
    const m=result.metrics[key];
    assert.ok(m,key);
    assert.ok(Number.isInteger(m.count)&&m.count>=0&&m.count<=600,key);
    if(m.count){
      for(const field of ['min','mean','p95','max'])assert.ok(Number.isFinite(m[field])&&m[field]>=0,key+' '+field);
      assert.ok(m.min<=m.mean&&m.mean<=m.max&&m.min<=m.p95&&m.p95<=m.max,key);
    }else for(const field of ['min','mean','p95','max'])assert.equal(m[field],null,key);
  }
  assert.equal(result.metrics.frame_ms.count,600);
  assert.equal(result.metrics.draw_map_ms.count,600);
  assert.ok(result.metrics.apply_snapshot_ms.count>=1);
  assert.equal(result.metrics.positions_ms.count,0);
  assert.equal(result.metrics.sync_ms.count,0);
  assert.deepEqual(Object.keys(result).sort(),['capacity','context','metrics','version']);
  assert.deepEqual(Object.keys(result.metrics).sort(),['apply_snapshot_ms','draw_map_ms','frame_ms','positions_ms','sync_ms']);
  assert.deepEqual(Object.keys(result.context).sort(),['canvas_height','canvas_width','cells','points','sectors']);
  for(const n of Object.values(result.context))assert.ok(Number.isInteger(n)&&n>=0);
  console.log('Perf enabled bounded report PASS');
}
