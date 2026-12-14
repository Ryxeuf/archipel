'use strict';
// Compile the same rules injected into the game, once per simulation process.
const fs = require('node:fs');
const path = require('node:path');
const readline = require('node:readline');
const rules = fs.readFileSync(path.join(__dirname,'sailing.js'),'utf8');
const simulate = new Function('W', 'seconds', 'phase', `
  'use strict';
  const scene=null;
  // Rendering, chart indexing and commits belong to the caller.
  function render(){}
  function save(){}
  function indexChartCell(){}
  ${rules}
  const hour = CONFIG.tickMs/1000;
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
    const {world,seconds,phase}=JSON.parse(line);
    console.log(JSON.stringify(simulate(world,seconds,phase)));
  } catch(error) {
    console.error(error.stack);
    console.log(JSON.stringify({error:error.message}));
  }
});
