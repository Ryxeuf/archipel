'use strict';
// Offline experiment only. Never feed geography 3 to the live server.
const assert = require('node:assert/strict');
const rules = require('node:fs').readFileSync(__dirname+'/sailing.js','utf8');
const generator = 'const FOUNDING_LAYOUTS='+require('node:fs').readFileSync(__dirname+'/geography.json','utf8')+';\n'+require('node:fs').readFileSync(__dirname+'/atlas.cjs','utf8');
const simulate = new Function('W','keys',rules+generator+`
  const v2 = coastalBlock;
  coastalBlock = (x,y) => {
    if (!W.experiment || (!x && !y)) return v2(x,y);
    // Retain entire 2x2 groups. 60% of one quarter is 15% in expectation.
    const rx = Math.floor(x/4), ry = Math.floor(y/4);
    return v2(x,y) && rng(W.seed+'|retain|'+rx+','+ry)()<0.6;
  };
  for (const [x,y] of keys) generate(x,y);
  return W;
`);
// Reuse the production generator with its existing geography selector.
const grid=[];
for(let i=-32;i<32;i++) for(let j=-32;j<32;j++) grid.push([i,j]);
for(const seed of ['premiers-vents','audit-alpha','audit-beta']){
  const make=()=>({seed,geography:2,chunks:{}});
  const old=simulate(make(),grid);
  const fresh=()=>({...make(),experiment:true});
  const next=simulate(fresh(),grid);
  assert.deepEqual(next,simulate(fresh(),[...grid].reverse()));
  assert.deepEqual(old.chunks['0,0'],next.chunks['0,0']);
  let retained=0;
  for(const [key,places] of Object.entries(next.chunks)){
    if(!places.length) continue;
    retained++;
    assert.deepEqual(places,old.chunks[key]);
  }
  assert.ok(retained>0 && retained<Object.values(old.chunks).filter(x=>x.length).length);
  // A partially explored save must stay pinned, including modified stock.
  const partial=simulate(make(),grid.filter(([x,y])=>Math.abs(x)<4 && Math.abs(y)<4));
  const port=partial.chunks['0,0'].find(i=>i.port);
  port.stock[Object.keys(port.stock)[0]]=3;
  const copy=JSON.parse(JSON.stringify(partial));
  simulate(copy,grid);
  for(const [key,places] of Object.entries(partial.chunks))assert.deepEqual(copy.chunks[key],places);
  for(const [key,places] of Object.entries(old.chunks))if(!(key in partial.chunks))assert.deepEqual(copy.chunks[key],places);
  console.log(seed,retained,'/',grid.length);
}
