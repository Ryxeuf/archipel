// MVP-PERF-01A. Pure browser script, injected only during a later integration.
// Keep createPerfProbe as a top-level function. No browser globals or imports.
function createPerfProbe() {
  // TODO implement record(name, ms), reset() and metrics().
  throw new Error("collector not implemented");
}
