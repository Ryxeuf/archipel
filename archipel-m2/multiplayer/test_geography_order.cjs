'use strict';
const fs = require('node:fs');
const assert = require('node:assert/strict');
const rules = fs.readFileSync(__dirname + '/sailing.js', 'utf8');
const generator = 'const FOUNDING_LAYOUTS='+require('node:fs').readFileSync(__dirname+'/geography.json','utf8')+';\n'+require('node:fs').readFileSync(__dirname+'/atlas.cjs','utf8');
const build = new Function('W', 'keys', rules + generator + `
  for (const [x,y] of keys) generate(x,y);
  return W.chunks;
`);
const keys = [];
for (let x = -8; x < 8; x++)
  for (let y = -8; y < 8; y++) keys.push([x,y]);
for (const seed of ['premiers-vents','audit-alpha','audit-beta']) {
  const world = () => ({seed, geography:2, chunks:{}});
  const chunks = build(world(),keys);
  assert.deepEqual(chunks,build(world(),[...keys].reverse()));
  assert.deepEqual(chunks,build(world(),keys.concat(keys)));
  const ids = Object.values(chunks).flat().map(x=>x.id);
  assert.equal(new Set(ids).size,ids.length);
  assert.ok(ids.includes('p0'));
  const empty = Object.values(chunks).filter(x=>!x.length).length;
  console.log(seed, keys.length, 'sectors,', empty, 'empty,', ids.length, 'places');
}
