// MVP-PERF-01A. Pure browser script, injected only during a later integration.
// Keep createPerfProbe as a top-level function. No browser globals or imports.
function createPerfProbe() {
  const names = ['apply_snapshot_ms','draw_map_ms','frame_ms','positions_ms','sync_ms'];
  const buffers = new Map(names.map(name => [name, []]));
  
  return {
    record(name, ms) {
      if (!buffers.has(name)) return;
      const buf = buffers.get(name);
      if (typeof ms !== 'number' || ms < 0 || !isFinite(ms)) return;
      buf.push(ms);
      if (buf.length > 600) buf.shift();
    },
    
    metrics() {
      const result = {};
      for (const [name, buf] of buffers.entries()) {
        if (buf.length === 0) {
          result[name] = {count:0,min:null,mean:null,p95:null,max:null};
        } else {
          const sorted = [...buf].sort((a,b) => a - b);
          const len = sorted.length;
          const p95Index = Math.min(Math.ceil(len * 0.95) - 1, len - 1);
          result[name] = {
            count: len,
            min: sorted[0],
            mean: sorted.reduce((a,b) => a + b, 0) / len,
            p95: sorted[p95Index],
            max: sorted[len - 1]
          };
        }
      }
      return result;
    },
    
    reset() {
      for (const buf of buffers.values()) buf.length = 0;
    }
  };
}
