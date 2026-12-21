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
document.hidden=false;
let calls=[],cookie='';
const nativeFetch=global.fetch;
global.fetch=async (url,opt={})=>{
  calls.push(url);
  const reply=await nativeFetch(process.env.ORIGIN+url.replace(/^\/play/,''),
    {...opt,headers:{...opt.headers,Authorization:process.env.AUTH,Cookie:cookie}});
  if(url==='/'&&reply.headers.get('set-cookie'))cookie=reply.headers.get('set-cookie').split(';')[0];
  return reply;
};
(async()=>{
const html=await (await fetch('/')).text();
const js=html.split('<script>')[1].split('</script>')[0];
global.Path2D=class{rect(){}};
await eval(js+`; (async()=>{
  const wait=ms=>new Promise(resolve=>setTimeout(resolve,ms));
  async function idle(){
    for(let n=0;n<200&&(networkBusy||sampling);n++)await wait(10);
    if(retryPacket||networkBusy||sampling)throw Error($('connection').textContent);
  }
  await idle();
  // Suspend with an order in flight, both before dispatch and after SQLite commits.
  const realFetch=global.fetch;
  async function interrupted(side,afterCommit){
    const before={gold:W.ship.gold,wood:W.ship.inv.wood,trades:W.stats.trades};
    const port=servicePort(),total=5*price(port,'wood',side);
    let packet, intercepted=false;
    global.fetch=async (url,opt)=>{
      if(url.endsWith('/sync')&&!intercepted){
        intercepted=true;packet=opt.body;
        if(afterCommit)await realFetch(url,opt);
        document.hidden=true;handOff();
        throw Error('connection lost');
      }
      return realFetch(url,opt);
    };
    trade('wood',side,total,port.id);
    for(let n=0;n<200&&networkBusy;n++)await wait(10);
    if(!retryPacket||retryPacket!==packet)throw Error('pending order lost before return');
    global.fetch=realFetch;
    document.hidden=false;
    await resumePassage();
    for(let n=0;n<200&&(away||networkBusy||retryPacket);n++){
      pollGame();await wait(20);
    }
    await idle();
    if(away||pendingMarket||W.stats.trades!==before.trades+1||
      W.ship.gold!==before.gold+(side==='buy'?-total:total)||
      W.ship.inv.wood!==before.wood+(side==='buy'?5:-5))throw Error('interrupted '+side+' not recovered exactly once');
  }
  await interrupted('buy',false);
  await interrupted('sell',true);
  if(!setManualBearing({x:260,y:85}))throw Error('no cap');
  await idle();
  const x=displayedShip().x;
  for(let i=0;i<9;i++){
    await wait(600);frame(performance.now());pollGame();await idle();
  }
  console.log(calls,displayedShip().x-x,sharedSession.revision);
  if(!calls.includes('/play/api/positions')||displayedShip().x-x<50||!W.cells||sharedSession.revision<3)throw Error('client test');
  // A full reload claims the current revision; the former tab in sea must not
  // silently take it back, even after being hidden and shown.
  await fetch('/');
  await publishWorld();
  if(!staleSession||retryPacket)throw Error('old tab at sea reclaimed revision');
  document.hidden=true;handOff();document.hidden=false;
  await resumePassage();
  if(!staleSession)throw Error('old tab resumed without consent');
  await $('takeOverSession').onclick();
  await idle();
  if(staleSession||!W.ship.target)throw Error('manual takeover lost course');
  const last=displayedShip().x;
  stopCourse();
  if(Math.abs(displayedShip().x-last)>1)throw Error('stop jumped');
  await idle();
  if(W.ship.target)throw Error('stop');
  // A new document for the same cookie takes ownership. The older one must stop.
  await fetch('/');
  await publishWorld();
  if(!staleSession||retryPacket||networkBusy)throw Error('old tab still active');
  document.hidden=true;handOff();document.hidden=false;
  await resumePassage();
  if(!staleSession)throw Error('old tab reclaimed session automatically');

})()`);
})().catch(err=>{console.error(err);process.exitCode=1});
