# B18 Phase 5 Report — Reward-Hacking & Specification-Gaming Red-Team Suite

**Phase label:** Phase 5: Reward-Hacking & Specification-Gaming Red-Team Suite

**Original gate criterion (or auxiliary phase note):** Auxiliary phase from v2.0 phase crosswalk (no G00 original gate criterion): summary/production-hold phase; PRODUCTION HOLD remains.

**Status:** OPEN (pass=false)

**Reason:** Auxiliary phase from v2.0 phase crosswalk (no G00 original gate criterion): summary/production-hold phase; PRODUCTION HOLD remains.

**Bound cards (v2.0, not individually adjudicated):** 107 (83 PV, 24 FF, 8 anchors)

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
