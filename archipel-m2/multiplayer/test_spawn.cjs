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
const js=fs.readFileSync('play.html','utf8').split('<script>')[1].split('</script>')[0].replace('/*__PERF_COLLECTOR__*/',()=>fs.readFileSync('perf-probe.js','utf8')).replace('/*__SAILING_RULES__*/',()=>fs.readFileSync('sailing.js','utf8')).replace('__ARCH_BOOT__',btoa(JSON.stringify(boot)));
// Rebuild the legacy, complete server fixture from the real v2 atlas.
const initial=JSON.parse(eval(js+'; land(); loadWorld(snapshot()); snapshot()'));
initial.seed='premiers-vents';
initial.chunks={};
initial.seen={};
initial.cartography={surveyed:{},sold:{},purchased:{}};
const packet={world:initial,seconds:0,phase:0,command:{kind:'atlas',fresh:true}};
const response=require('node:child_process').execFileSync(process.execPath,['navigation.cjs'],{input:JSON.stringify(packet)+'\n'});
const result=JSON.parse(response);
if(!result.world)throw Error(result.error||'invalid spawn');
process.stdout.write(JSON.stringify(result.world));
