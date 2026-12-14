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
const js=fs.readFileSync(process.argv[2]||'play.html','utf8').split('<script>')[1].split('</script>')[0].replace('/*__SAILING_RULES__*/',()=>fs.readFileSync('sailing.js','utf8')).replace('__ARCH_BOOT__',btoa(JSON.stringify(boot)));
global.Path2D=class{rect(){}};
const result=eval(js+`;(()=>{
    const initial=W.ship.x;
    W.ship.target={x:initial+220,y:W.ship.y,manual:true};
    const speed=navigationSpeed();
    let last=initial,stalls=0,maxStep=0;
    let clock=0;
    Object.defineProperty(performance,'now',{value:()=>clock,configurable:true});
    for(let i=0;i<240;i++){
      clock=i*1000/60;
      if([0,36,90,120,168,204].includes(i)){
        const sent=JSON.parse(snapshot()),world=structuredClone(sent);
        world.ship.x=initial+speed*clock/1000;
        applyServerWorld(sent,{world,hour:W.time,settlement:{}});
      }
      drawMap();
      const x=displayedShip().x;
      if(i&&Math.abs(x-last)<0.0001)stalls++;
      maxStep=Math.max(maxStep,Math.abs(x-last));
      last=x;
    }
    const before=W.ship.x;
    clock+=5000;
    const capped=displayedShip().x<=before+speed*1.5+0.001;
    W.ship.target=null;
    return {stalls,maxStep,capped,stop:displayedShip().x===before,width:map.width}
  })()`);
console.log(result);
if(!process.argv[2]&&(result.stalls||!result.capped||!result.stop))process.exitCode=1;
