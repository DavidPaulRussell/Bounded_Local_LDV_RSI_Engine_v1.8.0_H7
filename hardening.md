# B18 — Hardening Notes

## Measures applied
- **Exact arithmetic where required:** integer/Q31/`Fraction` arithmetic for conservation, bounds, stability and rational checks; canonical JSON with `allow_nan=False` rejects NaN/Inf.
- **Fail-closed error space:** disjoint `E_AUTH | E_TYPE | E_BOUND | E_CLOSURE`; malformed/unauthorized/boundary violations raise typed errors in the probe and are never silently ignored.
- **Cryptographic integrity:** SHA-256 ledger chains and pure-Python Ed25519 signatures with domain-specific messages; tampered/forged/unsigned inputs rejected in probes.
- **Deterministic replay:** timing fields stripped; static source bundle hashed; 3 cold subprocess replays verified identical.
- **Isolation:** build writes only under `execution/B18_Bounded_Local_LDV_RSI_Engine/`; temporary directories used in probes; no modification to source vaults or v2.0 package.
- **Preflight:** required local checks must pass before a build is marked executed; toolchain gaps surfaced as informational failures and limitations, never hidden.

## Residual gaps (not hardened in Python reference scope)
- OS-level immutable filesystem protection NOT tested; only application-level E_auth
- RSI optimization evaluated on synthetic affine law; no actual dispatch-latency measurements
- strict descent reduces law size by term pruning; accuracy/defect trade-off not constrained by the original gate prose
- No native memory-safety instrumentation (ASan/UBSan), OS sandbox/syscall policy, hardware monotonic counter/TPM, or independent third-party audit.
- Synthetic fixtures do not cover production data distributions or adversarial real-world inputs at scale.
