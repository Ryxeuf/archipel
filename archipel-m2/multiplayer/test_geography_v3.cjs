'use strict';
const fs=require('node:fs'),assert=require('node:assert/strict');
const rules=fs.readFileSync(__dirname+'/sailing.js','utf8');
const generator='const FOUNDING_LAYOUTS='+fs.readFileSync(__dirname+'/geography.json','utf8')+';\n'+fs.readFileSync(__dirname+'/atlas.cjs','utf8');
const build=new Function('W','keys',rules+generator+`
  for(const [x,y] of keys)generate(x,y);
  const mission=selectMissionOutpost(MARITIME_MISSION_OFFERS[0]);
  return {chunks:W.chunks,mission};
`);
const keys=[];
for(let x=-16;x<=16;x++)for(let y=-16;y<=16;y++)keys.push([x,y]);
for(const seed of ['premiers-vents','archipel-1','archipel-2','sparse-sea','other-sea']){
  let previousCount=0;
  for(const density of [1,2,3]){
    for(const spacing of [80,100,125]){
      const world=()=>({seed,geography:3,density,spacing,chunks:{}});
      const result=build(world(),keys);
      assert.deepEqual(result,build(world(),[...keys].reverse()));
      assert.deepEqual(result,build(world(),keys.concat(keys)));
      const places=Object.values(result.chunks).flat();
      assert.equal(new Set(places.map(p=>p.id)).size,places.length);
      for(const [key,group] of Object.entries(result.chunks))for(const p of group)
        assert.equal(Math.floor(p.x/240)+','+Math.floor(p.y/240),key,'correct sector ownership');
      const ports=places.filter(p=>p.port&&!p.outpost);
      assert.equal(ports.length,3);
      assert.equal(ports.find(p=>p.id==='p0').x,52);
      const distances=ports.flatMap((p,i)=>ports.slice(i+1).map(q=>Math.hypot(p.x-q.x,p.y-q.y)));
      assert.ok(Math.min(...distances)>=550 && Math.max(...distances)<=1440);
      assert.ok(Object.values(result.chunks).filter(p=>!p.length).length/keys.length>.80);
      // A guaranteed destination is materializable in the historical mission band.
      const m=result.mission;
      assert.ok(m && Math.hypot(m.x-52,m.y-85)>=3000 && Math.hypot(m.x-52,m.y-85)<=3550);
      assert.ok(result.chunks[m.cx+','+m.cy].some(p=>p.id===m.id&&p.port));
      // No overlap between markers anywhere in the bounded sample.
      for(let i=0;i<places.length;i++)for(let j=i+1;j<places.length;j++)
        assert.ok(Math.hypot(places[i].x-places[j].x,places[i].y-places[j].y)>=90, 'minimum separation');
      if(spacing===100){
        assert.ok(places.length>previousCount,'density increases number of places');
        previousCount=places.length;
      }
    }
  }
}
console.log('V3 deterministic atlas: 45 settings, sector ownership, density, mission and navigable port distances PASS');
