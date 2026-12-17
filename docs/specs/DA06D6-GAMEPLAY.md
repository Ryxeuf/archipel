# DA06D.6 — Gameplay qualification

Audit of navigation.cjs and crew.js on 734d5fd. Three small server-side behavioral fixes, no UI redesign or version bump. Tests execute actual Node simulation using test_spawn.cjs; baseline rejection must be independently qualified before worker dispatch. Existing CI must stay green. New reception checks intentionally fail on baseline and are not added to unconditional CI until implementation.

1. COURSE-ID: explicit non-null non-string destination identifiers (including false, zero, arrays, objects) must reject without mutation even with valid coordinates. Missing/null id remains manual. Valid manual course unchanged. Priority 90.
2. ROUTE-MANUAL: route=true requires a named port route step; reject manual coordinates without mutation. Normal manual course unchanged. Priority 100, depends on COURSE-ID.
3. TRADE-COMBAT: block port trade while combat stage engaged, preserving world; ordinary port trade unchanged. Priority 80 independent. This is a proposed gameplay rule consistent with existing repair/course combat restrictions, not a previously established trade rule.

Expected order COURSE-ID, ROUTE-MANUAL, TRADE-COMBAT if all imported before selection. Scope navigation.cjs for first two, crew.js for third. No changes to tests by worker. Record actual base, run, independent acceptance, exact diff, CI, merge, issue closure and final idle. No local execution claimed.
