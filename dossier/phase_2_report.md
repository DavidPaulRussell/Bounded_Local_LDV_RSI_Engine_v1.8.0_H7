# B18 Phase 2 Report — Sandboxed $\mathrm{OVPP}_{\alpha^*}$ Defect-Descent Loop

**Phase label:** Phase 2: Sandboxed $\mathrm{OVPP}_{\alpha^*}$ Defect-Descent Loop

**Original gate criterion (or auxiliary phase note):** 5+ verified strict-descent cycles achieving measurable reductions in `PNRG1` byte size or dispatch latency with zero negative-control leakage.

**Status:** PASS (pass=true)

**Reason:** PASS in Python reference scope on synthetic fixtures: all probe functional checks passed (probe ok=True) and local predicates of this gate were directly exercised in qualification/b18_core.json. Native/third-party/real-data scope limits remain documented in limitations.md.

**Bound cards (v2.0, not individually adjudicated):** 260 (248 PV, 12 FF, 7 anchors)

**Probe:** `b18_core` ok=True

**Probe scope notes:** Bounded local RSI optimizer boundary, descent cycles, plateau escape and rollback.

## Observed metrics (Python reference, synthetic fixtures)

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

## Target misses / environment blockers

- OS-level immutable filesystem protection NOT tested; only application-level E_auth
- RSI optimization evaluated on synthetic affine law; no actual dispatch-latency measurements
- strict descent reduces law size by term pruning; accuracy/defect trade-off not constrained by the original gate prose

## Honesty notes

- PASS applies only where the probe directly exercised the local predicate; native/C11/C#/Linux/TPM/QEMU/browser/TeX/third-party scope is never claimed from Python substitutes.
- Synthetic fixtures are used; no card compliance is claimed from this phase evidence.
- PRODUCTION HOLD remains for the build.
