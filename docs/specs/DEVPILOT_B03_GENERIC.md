# B03 generic registry acceptance — 15 December 2026

Existing issue #2 is migrated from the historical pinned M2 profile to local-registry. Same gameplay objective and acceptance criteria; no new game implementation in this preparation. Historical ticket preserved below. Existing earlier candidate and review evidence are not invalidated retroactively, but the new base and policy require fresh authorization and validation; do not publish an old candidate against the new base.

Trusted scripts: `archipel-m2/multiplayer/test_course_guard.py` (targeted, expected to fail on unchanged base by extreme-coordinate assertion) and `test_m2_regressions.py` (global, expected to pass). The guard ports the existing DevPilot M2 regression oracle: extreme values rejected without changing target, decimals and exact boundaries accepted with normal clamp. Global runner invokes four historical tests from their expected directory. Local registry projects only the required M2 files plus the trace. Both scripts are protected, not editable. GitHub PR CI independently invokes the same scripts with read-only token permissions. Branch protection and CI actual execution not yet verified.

AGENTS.md exception: DevPilot proposals use branches/PRs; maintainers prepare trusted scripts directly on main. No automatic push or merge until safeguards verified. No gameplay or version/tag change in this preparation.

## Historical issue payload (before migration)

```json
{
  "ticket": {
    "schema_version": 1,
    "id": "ARCHIPEL-B03-001",
    "objective": "In archipel-m2/multiplayer/navigation.cjs, reject manual course coordinates whose absolute magnitude exceeds Number.MAX_SAFE_INTEGER before computing distance or changing the ship target. Existing finite-coordinate and 240-unit clamping behavior must remain. Add a short dated trace in docs/PROJECT_STATUS.md. Do not modify tests or other files. Decimal coordinates within the magnitude bound MUST remain valid: Number.isSafeInteger is NOT appropriate because it rejects decimals. Use absolute magnitude comparisons, not integer tests.",
    "context_paths": [
      "archipel-m2/multiplayer/navigation.cjs",
      "archipel-m2/multiplayer/test_motion.cjs",
      "docs/PROJECT_STATUS.md"
    ],
    "allowed_paths": [
      "archipel-m2/multiplayer/navigation.cjs",
      "docs/PROJECT_STATUS.md"
    ],
    "acceptance_criteria": [
      "Manual coordinates outside safe integer magnitude are refused without changing target.",
      "Normal navigation unchanged.",
      "Document decision and tests without claiming tests ran.",
      "Valid fractional coordinates on either axis remain accepted; exactly ±Number.MAX_SAFE_INTEGER remains accepted and normal clamping applies."
    ],
    "targeted_checks": [
      "m2-course-guard",
      "m2-motion"
    ],
    "global_checks": [
      "m2-atlas",
      "m2-positions",
      "m2-http"
    ],
    "max_attempts": 2
  },
  "priority": 50,
  "depends_on": []
}
```

## Acceptance sequence

1. Confirm baseline global suite passes and targeted guard fails for the expected assertion.
2. Authorize issue #2 using explicit local policy and current full SHA.
3. Execute one real OpenCode/Ollama run from queue.
4. Review diff, policy digest, evidence, and source checkout integrity. No publication before manual review.
5. Prepare branch, verify base and protections, manually push and open draft PR only after explicit approval.
6. Observe CI and confirm required check and branch protection; automatic publication and repair remain separate work.
