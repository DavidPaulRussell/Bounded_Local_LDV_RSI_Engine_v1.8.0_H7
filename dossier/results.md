# B18 — Results

**Status line:** P0:PARTIAL / P1:PASS / P2:PASS / P3:PASS / P4:PARTIAL / P5:OPEN
**Gate tally (G00 gate phases):** PASS=3, PARTIAL=2, BLOCKED=0, OPEN=0 (total 5; auxiliary phases are OPEN). **PRODUCTION HOLD remains.**

## Phase results
| Phase | Short title | Status | Reason (see validation/phase_N.json for full text) |
|---:|---|---|---|
| 0 | Locking the Immutable TCB & Frozen Benchmark Oracle | **PARTIAL** | PARTIAL: Python reference probe functional checks passed (ok=True) on synthetic fixtures and local evidence is recorded in qualification/b18_core.json, but the full original criterion is not met. Blocking/partial gaps: OS-level immutable filesystem protection NOT tested; only application-level E_auth; RSI optimization evaluated on synthetic affine law; no actual dispatch-latency measurements; strict descent reduces law size by term pruning; accuracy/defect trade-off not constrained by the original gate prose |
| 1 | Scoped `PRP1` Optimization Patch Language | **PASS** | PASS in Python reference scope on synthetic fixtures: all probe functional checks passed (probe ok=True) and local predicates of this gate were directly exercised in qualification/b18_core.json. Native/third-party/real-data scope limits remain documented in limitations.md. |
| 2 | Sandboxed $\mathrm{OVPP}_{\alpha^*}$ Defect-Descent Loop | **PASS** | PASS in Python reference scope on synthetic fixtures: all probe functional checks passed (probe ok=True) and local predicates of this gate were directly exercised in qualification/b18_core.json. Native/third-party/real-data scope limits remain documented in limitations.md. |
| 3 | Stillness Detection & Bounded Level 11 Axiom Inversion | **PASS** | PASS in Python reference scope on synthetic fixtures: all probe functional checks passed (probe ok=True) and local predicates of this gate were directly exercised in qualification/b18_core.json. Native/third-party/real-data scope limits remain documented in limitations.md. |
| 4 | Sovereign `K_human` Promotion & Level 8 Meta-Chain Migration | **PARTIAL** | PARTIAL: Python reference probe functional checks passed (ok=True) on synthetic fixtures and local evidence is recorded in qualification/b18_core.json, but the full original criterion is not met. Blocking/partial gaps: OS-level immutable filesystem protection NOT tested; only application-level E_auth; RSI optimization evaluated on synthetic affine law; no actual dispatch-latency measurements; strict descent reduces law size by term pruning; accuracy/defect trade-off not constrained by the original gate prose |
| 5 | Reward-Hacking & Specification-Gaming Red-Team Suite | **OPEN** | Auxiliary phase from v2.0 phase crosswalk (no G00 original gate criterion): summary/production-hold phase; PRODUCTION HOLD remains. |

## Probe summary
- Probe: `b18_core` · ok: `True`
- Notes: Bounded local RSI optimizer boundary, descent cycles, plateau escape and rollback.
- Target misses / environment blockers (3):
  - OS-level immutable filesystem protection NOT tested; only application-level E_auth
  - RSI optimization evaluated on synthetic affine law; no actual dispatch-latency measurements
  - strict descent reduces law size by term pruning; accuracy/defect trade-off not constrained by the original gate prose

## Observed metrics (Python reference, full precision)
```json
{
  "defects": [
    0.042999267578125,
    0.04296875,
    0.04296875,
    0.046875,
    0.046875
  ],
  "immutable_write_rejected": true,
  "negative_control_leakage": false,
  "os_layer_enforcement": false,
  "out_of_scope_rejections": 3,
  "plateau_escaped": true,
  "pnrg1_sizes": [
    46,
    40,
    34,
    28,
    22
  ],
  "rollback_bit_exact": true,
  "strict_descent_cycles": 5
}
```

## Verification results
- **Replay digest:** `71ab019126333df675caf85b3e08142e067398a12e1257404387e8ea8ae32f5a`
- **Cold replays:** PASS (["71ab019126333df675caf85b3e08142e067398a12e1257404387e8ea8ae32f5a", "71ab019126333df675caf85b3e08142e067398a12e1257404387e8ea8ae32f5a", "71ab019126333df675caf85b3e08142e067398a12e1257404387e8ea8ae32f5a"])
- **Pytest:** PASS — 10 passed, 0 failed (`logs/pytest.log`)
- **Preflight:** PASS — required 17/17; informational failures: ['c11_compiler_available', 'tex_toolchain_available', 'verilator_iverilog_available', 'tpm_or_hsm_available', 'linux_target_available', 'cuda_gpu_available'] (`preflight/report.json`)

## Honest interpretation
The Python reference demonstrates the local mechanics and fail-closed predicates recorded in the probe metrics on synthetic fixtures. PASS statuses are limited to directly exercised local predicates. Native, cross-OS, hardware, real-data, and third-party audit portions remain PARTIAL/BLOCKED/OPEN as listed in `limitations.md` and `failure-cards.md`. No card compliance is claimed.
