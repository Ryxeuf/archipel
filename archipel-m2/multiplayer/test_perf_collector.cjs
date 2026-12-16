'use strict';
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const path = require('node:path');
const src = fs.readFileSync(path.join(__dirname, 'perf-probe.js'), 'utf8');
const create = vm.runInNewContext(src + '\ncreatePerfProbe', {}, {timeout: 1500});
const names = ['apply_snapshot_ms','draw_map_ms','frame_ms','positions_ms','sync_ms'];
const a = create(), b = create();
const empty = {count:0,min:null,mean:null,p95:null,max:null};
const metrics = probe => JSON.parse(JSON.stringify(probe.metrics()));
assert.deepEqual(Object.keys(metrics(a)).sort(), names);
for (const name of names) {
  assert.deepEqual(metrics(a)[name], empty);
  for (const x of [-1, Infinity, NaN, '4', null, false]) a.record(name, x);
  assert.deepEqual(metrics(a)[name], empty);
  for (let i=0; i<20; i++) a.record(name, (i*7)%20);
  assert.deepEqual(metrics(a)[name], {count:20,min:0,mean:9.5,p95:18,max:19});
}
a.record('__proto__', 2);
a.record('unknown', 1);
assert.deepEqual(Object.keys(metrics(a)).sort(), names);
for (let i=1; i<=1207; i++) a.record('frame_ms', i);
const report = a.metrics();
assert.deepEqual(metrics(a).frame_ms, {count:600,min:608,mean:907.5,p95:1177,max:1207});
report.frame_ms.mean = 0;
assert.equal(metrics(a).frame_ms.mean, 907.5);
assert.equal(metrics(a).sync_ms.count,20);
assert.deepEqual(metrics(b).frame_ms,empty);
a.reset();
for (const name of names) assert.deepEqual(metrics(a)[name], empty);
a.record('sync_ms',0.25);
assert.equal(metrics(a).sync_ms.p95,0.25);
// Repeated samples count separately. Eviction follows arrival time, never magnitude.
const repeated = create();
repeated.record('frame_ms',9999);
for (let i=0; i<600; i++) repeated.record('frame_ms',16);
assert.deepEqual(metrics(repeated).frame_ms,{count:600,min:16,mean:16,p95:16,max:16});
console.log('collector PASS');
