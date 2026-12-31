# B18 — Rollback Register

| ID | Mechanism | Evidence | Result |
|---|---|---|---|
| RB-B18-01 | Evidence regeneration rollback: deleting generated evidence and rerunning `src/run_*.py` reproduces baseline digest (timing-stripped) | `validation/replay_baseline.json`, `validation/replay.json` | 3 cold replays identical |
| RB-B18-02 | Probe-level rollback/restore checks (where applicable in probe): Bounded local RSI optimizer boundary, descent cycles, plateau escape and rollback. | `qualification/b18_core.json` | Recorded in metrics |
| RB-B18-03 | Production rollback | Not applicable: no production deployment; PRODUCTION HOLD remains | OPEN |

No source vault, deliverable package, or external system is modified by this execution; all writes are confined to `execution/B18_Bounded_Local_LDV_RSI_Engine/`.
