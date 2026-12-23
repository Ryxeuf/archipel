'use strict';
// Compile shared sailing rules and private atlas/crew actions once per process.
const fs = require('node:fs');
const path = require('node:path');
const readline = require('node:readline');
const rules = fs.readFileSync(path.join(__dirname,'sailing.js'),'utf8');
const layouts = fs.readFileSync(path.join(__dirname,'geography.json'),'utf8');
const atlas = fs.readFileSync(path.join(__dirname,'atlas.cjs'),'utf8');
const crew = fs.readFileSync(path.join(__dirname,'crew.js'),'utf8');
const simulate = new Function('W', 'seconds', 'phase', 'idle', 'command', `
  'use strict';
  const scene=W.playerScene || null;
  // Rendering, chart indexing and commits belong to the caller.
  function render(){}
  function save(){}
  function indexChartCell(){}
  ${rules}
  const FOUNDING_LAYOUTS=${layouts};
  ${atlas}
  ${crew}
  quayCargo=command?.reserved||null;
  if(command?.kind==='preview'){
    // Bounded, disposable atlas with the very same generator and no game writes.
    const radius=command.scope==='regional'?16:6;
    for(let x=-radius;x<=radius;x++)for(let y=-radius;y<=radius;y++)generate(x,y);
    const places=all().map(({id,name,x,y,port,outpost})=>({id,name,x,y,port:!!port,outpost:!!outpost}));
    return {places,empty:Object.values(W.chunks).filter(p=>!p.length).length,sectors:Object.keys(W.chunks).length};
  }
  if(command?.kind==='atlas'){
    generateFounding();
    if(command.fresh){
      W.story=motifs[Math.floor(rng(W.seed+'|story')()*motifs.length)];
      island(W.story.port).stock[W.story.good]=5;
    }
    const s=W.ship, build=s.construction, inv=s.inv;
    if(command.fresh){
      s.construction={hull:'standard',owned:['standard'],order:null};
      s.fittings={owned:[],slots:{aft:null,fore:null}};
    }
    if(command.balances){
      const prior=command.balances;
      const {order}=prior.construction;
      const port=servicePort();
      // The quay uses the same hold as the market. Never grant a hull, a
      // reserve or recyclable parts merely because the snapshot claims them.
      build.owned=prior.construction.owned;
      if(!port||!build.owned.includes(build.hull))build.hull=prior.construction.hull;
      let budget=prior.gold, wood=prior.inv.wood;
      const pending=build.order;
      const parts={planks:prior.inv.planks,fasteners:prior.inv.fasteners};
      if(order){
        if(!pending&&port?.id===order.portId){
          const model=SHIP_HULLS[order.hullId];
          budget+=model.gold;
          for(const k of Object.keys(parts))parts[k]+=model.parts[k];
        }else build.order=order;
      }else if(pending){
        const model=Object.hasOwn(SHIP_HULLS,pending.hullId)&&SHIP_HULLS[pending.hullId];
        if(!port||!model?.parts||budget<model.gold||
            Object.keys(parts).some(k=>parts[k]<model.parts[k]))return {invalid:true};
        build.order={portId:port.id,hullId:pending.hullId,hours:0,lastWorkedAt:W.time};
        budget-=model.gold;
        for(const k of Object.keys(parts))parts[k]-=model.parts[k];
      }
      Object.assign(inv,parts);
      const old=prior.fittings;
      if(!port)s.fittings=old;
      else{
        const owned=[...old.owned];
        for(const slot of Object.keys(fittingSlots)){
          const item=s.fittings.slots[slot];
          if(item===null||owned.includes(item))continue;
          if(typeof item!=='string'||!Object.hasOwn(fittings,item))return {invalid:true};
          const {gold:po,wood:cost}=fittings[item];
          if(budget<po||wood<cost)return {invalid:true};
          budget-=po;
          wood-=cost;
          owned.push(item);
        }
        s.fittings.owned=owned;
      }
      // A local yard repair is the remaining immediate gold expense.
      if(s.hp>prior.hp){
        const repair=Math.ceil(100-prior.hp);
        if(port&&s.hp===100&&budget>=repair)budget-=repair;
        else s.hp=prior.hp;
      }
      s.gold=budget;
      inv.wood=wood;
      inv.iron=prior.inv.iron;
      if(command.reserved&&!canStow('food',0)){
        s.fittings=old;
        build.hull=prior.construction.hull;
        if(!canStow('food',0))return {invalid:true};
      }
    }
    normalizeMissions();
    issueMissions();
    normalizeAdventures();
    normalizeCombat();
    reveal();
    // Internal simulation fixtures only. HTTP packets never supply this list.
    const requests = Array.isArray(command.requests) ? command.requests : [];
    for(const key of requests){
      if (typeof key !== 'string') continue;
      const [x,y]=key.split(',').map(Number);
      if(Number.isSafeInteger(x)&&Number.isSafeInteger(y)&&key===x+','+y&&
         Math.abs(x-Math.floor(W.ship.x/SIZE))<=6&&Math.abs(y-Math.floor(W.ship.y/SIZE))<=6)
        generate(x,y);
    }
    if(scene){
      const place=docked();
      if(!place||place.id!==scene)return {invalid:true};
      const cells=localGrid(place);
      const queue=[cells[0]], visited=new Set(queue);
      for(const here of queue){
        for(const cell of cells){
          if(!visited.has(cell)&&cell.kind!=='rock'&&!SERVICES[cell.kind]&&
             Math.abs(here.x-cell.x)+Math.abs(here.y-cell.y)===1){
            queue.push(cell);
            visited.add(cell);
          }
        }
      }
      if(!queue.some(c=>c.x===localPos.x&&c.y===localPos.y))return {invalid:true};
    }
    return {world:W,phase};
  }
  if(command?.kind==='space')return {space:canStow(command.good,command.qty)};
  if(command?.kind==='crew'){
    const orders = Array.isArray(command.orders) ? command.orders : [];
    const market=[],contracts=[];
    const contractActions=['acceptContract','deliverContract','abandonContract'];
    const manageContracts=command.refreshContracts===true||orders.some(order=>contractActions.includes(order?.action));
    if(manageContracts)normalizeContracts();
    for(const order of orders){
      if (order === null || order === undefined) continue;
      if (typeof order !== 'object' || Array.isArray(order)) continue;
      if (typeof order.action !== 'string' || !Array.isArray(order.args)) continue;
      const result=perform(order);
      if(order.action==='trade'&&result)market.push(result);
      if(contractActions.includes(order.action)&&result)
        contracts.push({action:order.action,...result});
    }
    if(manageContracts){
      refreshContractOffer();
      refreshMissionStates();
      const berth=docked();
      if(berth?.port)candidates(berth);
      if(berth&&!berth.port)localGrid(berth);
      if(berth?.outpost)berth.profile=marketProfile(berth);
      W.chartAvailable=!!berth?.port && hasChartOffer();
      W.sight=vision();
      const start=Math.floor(W.time/SEA_WEATHER_HOURS);
      if(W.forecast?.start!==start){
        const ids=Object.keys(SEA_WEATHER);
        const codes=Array.from({length:32},(_,i)=>ids.indexOf(seaWeather(W.seed,(start+i)*SEA_WEATHER_HOURS).id)).join('');
        W.forecast={start,codes};
      }
    }
    return {world:W,phase,market,contracts};
  }
  const hour = CONFIG.tickMs/1000;
  if(command){
    const ship=W.ship;
    const reject=reason=>({world:W,phase,reason});
    if(command.kind==='stop'){
      voyageInterrupt('stopped');
      ship.target=null;
    }else if(command.kind==='course'){
      if(scene||W.combat.stage==='engaged')return reject('Départ impossible ici.');
      const id=command.id;
      if(id !== null && id !== undefined && typeof id !== 'string') return reject('Identifiants non textuels refusés.');
      let target;
      if(id){
        // Active adventure markers can reveal a destination before the coast is surveyed.
        const adventure=adventurePlace(id);
        const patrol=W.combat.stage==='tracking' && W.combat.target?.id===id ? W.combat.target : null;
        const marker=adventure||patrol||missionMapDestinations().some(p=>p.id===id);
        const place=patrol||adventure||island(id);
        if(!place||!Number.isFinite(place.x)||!Number.isFinite(place.y)||(!marker&&id!=='p0'&&!W.seen[id]&&id!==W.contracts?.active?.destination))return reject('Destination inconnue.');
        target={x:place.x,y:place.y};
        // Store initial distance for named destinations
        const distance=dist(ship,target);
        target.initialDistance = distance;
        if(place.port)target.portId=id;
        if(adventure)target.adventureId=id;
        if(place===W.combat.target)target.combatId=id;
        if(command.route){
          if(!place.port||W.voyage.stops[0]!==id)return reject('Étape inconnue.');
          target.route=true;
        }
      }else{
        if(command.route)return reject('Étape manuelle requise.');
        if(!Number.isFinite(command.x)||!Number.isFinite(command.y))return reject('Coordonnées invalides.');
        if(Math.abs(command.x)>Number.MAX_SAFE_INTEGER||Math.abs(command.y)>Number.MAX_SAFE_INTEGER)return reject('Coordonnées hors limites.');
        target={x:command.x,y:command.y,manual:true};
        const distance=dist(ship,target);
        if(!Number.isFinite(distance))return reject('Coordonnées hors limites.');
        // Store initial distance before limiting
        const limit=manualCourseRange();
        if(distance>limit){
          // Store the clipped distance as initialDistance for progress calculation
          target.initialDistance = limit;
          target.x=ship.x+limit*(target.x-ship.x)/distance;
          target.y=ship.y+limit*(target.y-ship.y)/distance;
        } else {
          target.initialDistance = distance;
        }
      }
      const capability=!id?NAV_CAPS.manual:id==='p0'?NAV_CAPS.home:NAV_CAPS.autoCourse;
      const captain={...W.captain,currentTask:id&&id!=='p0'&&W.captain.role!=='rest'?W.captain.role:null};
      const decision=evaluateCapability(capability,{actors:[captain,...members().map(m=>({...m,kind:'sailor'}))]});
      if(!decision.allowed)return reject(decision.message);
      if(id&&decision.actor)target.plottedBy=decision.actor.name;
      ship.target=dist(ship,target)<.001?null:target;
    }else return reject('Ordre inconnu.');
  }
  if(idle){
    while(W.time<idle){
      tick();
      refreshMissionStates();
    }
  }
  let elapsed=0;
  while (W.ship.target && seconds-elapsed>1e-8 && W.combat.stage!=='engaged') {
    const dt = Math.min(.1,seconds-elapsed,hour-phase);
    advanceNavigation(dt);
    elapsed+=dt;
    phase+=dt;
    reveal();
    if(phase>=hour-1e-8){
      phase=0;
      tick();
      refreshMissionStates();
    }
  }
  return {world:W,phase};
`);
const input=readline.createInterface({input:process.stdin,crlfDelay:Infinity});
input.on('line',line=>{
  try {
    const {world,seconds,phase,idle,command}=JSON.parse(line);
    console.log(JSON.stringify(simulate(world,seconds,phase,idle,command)));
  } catch(error) {
    console.error(error.stack);
    console.log(JSON.stringify({error:error.message}));
  }
});
