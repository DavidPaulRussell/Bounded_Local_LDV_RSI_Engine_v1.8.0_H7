# B18 — Bounded Local Recursive Self-Improvement (LDV-RSI) Engine (`v1.8.0` / `H7`)

Copyright (C) 2026 RUSSELL PHILIP SMITHSON
Licensed under the **GNU General Public License v3.0 (GPL-3.0)**. See [`LICENSE`](LICENSE), [`COPYRIGHT`](COPYRIGHT), and [`NOTICE`](NOTICE).

> **Immutability Note:** The original locked build documentation remains unmodified in [`README.md`](README.md) to preserve byte-for-byte integrity against [`SHA256SUMS.txt`](SHA256SUMS.txt) (`87/87` entries verified). All gate statuses (`PASS=3`, `PARTIAL=2`, `BLOCKED=0`, `OPEN=0` of 5 G00 gates) and **PRODUCTION HOLD** remain unchanged.

## Overview

`B18_Bounded_Local_LDV_RSI_Engine` (`MPW-UMF-8S-018`, `B18-refimpl-python-1.0.0`) is the bounded local recursive self-improvement (LDV-RSI) engine (immutable-TCB write denial, scoped PRP1 patches, defect-descent shrink cycles, plateau escape, and bit-exact promote/rollback) reference implementation, paired with the hardened `neural_research_kits` repository integration package.

- **Package Version:** `1.8.0`
- **Release Line:** `v1.8.0-neural-kits-hardened`
- **Hardening Revision:** `H7` (Audit Schema `neural-kit-audit/v8`)
- **Locked Timing-Stripped Replay Digest:** `71ab019126333df675caf85b3e08142e067398a12e1257404387e8ea8ae32f5a`
- **Sidecar Stable Application Digest (12/12 kits PASS):** `1cfaa4b6a138ab723333da76d2378fdba647cb06b65bb66e2d67417233f74ac5`

## What Changed in `v1.8.0` (`H7`)

1. **Repackaging-Tolerant Build Identity (`runner.py`, `apply_kits.js`, `apply_kits.py`):** Added a logical `BUILD_NAME` constant independent of the checkout folder/repository name, so repository copies published under a version-suffixed name keep byte-identical deterministic kit-application digests and pass `apply --check-stored`.
2. **Zero-`exec()` Sidecar Benchmark (`upgrades/neural_research_kits/apply_kits.py`):** Replaced dynamic `exec()`/`compile()` in `make_compiled_evaluator()` with a pre-folded pure-Python closure, eliminating the last security-scan finding.
3. **UTF-8 Subprocess Decoding (`runner.py`, `apply_kits.py`):** Explicit `encoding="utf-8"` on Node subprocess calls prevents Windows Python 3.10-3.12 locale mojibake in kit witnesses.
4. **Manifest & Vendor Hardening (`runner.py`):** Strict rejection of trailing whitespace in checksum lines, unlisted/symlinked files anywhere under `vendor/`, non-integer manifest counts, and case-insensitive duplicate paths; new `verify_integration_manifest()` wired into `python -m neural_research_kits verify`.
5. **Audit Integrity (`audit.py`):** Generated audit artifacts are excluded from the self-scan (no self-referential digests) and verified for schema/freshness; import-alias-aware Python security scanning; comment- and string-aware JavaScript security scanning; consolidated Node-unavailable warning; version checks now require the release line across `CHANGELOG.md`, `README_RELEASE.md`, `NOTICE`, `COPYRIGHT`, and package docs.
6. **Evidence Type Guards (`runner.py`, `bindings.py`):** Empty/non-object sidecar evidence and non-dict kit entries are rejected explicitly instead of being skipped or raising attribute errors.
7. **Docs & CI/Tests:** Fixed stale duplicate `1.5.0` / `H4` headers in `PROVENANCE.md`/`INTEGRATION_MATRIX.md` and completed the package revision lineage; `.gitattributes` (`* -text`) plus CI `core.autocrlf=false` protect byte-exact checksums on Windows; Python 3.13 added to the matrix; Node 22 LTS and PyYAML installed; third-party actions pinned to full commit SHAs; expanded test suite (27 tests).

### Prior release (`v1.7.0` / `H6`)

Zero-`exec()` affine specialization, AST-based Python security scanning, strict JSON parsing (`_json_loads_strict`), strict integer/cache validation, GPL-3.0 licensing/release docs, and Python 3.10-3.12 CI matrix.

## Quick Verification

```sh
python -m neural_research_kits version
python -m neural_research_kits verify
python -m neural_research_kits apply --quiet --check-stored
python -m neural_research_kits audit --summary
python -m pytest -q tests/test_neural_kits.py
```

When full UMF8S workspace assets (`_framework`, `work/specs.json`) are mounted, run `python -m pytest -q tests/test_b15.py` as well.

## License, Copyright & Notice

- [`LICENSE`](LICENSE) — Verbatim GNU General Public License, Version 3.0
- [`COPYRIGHT`](COPYRIGHT) — `Copyright (C) 2026 RUSSELL PHILIP SMITHSON` and scope terms
- [`NOTICE`](NOTICE) — Provenance, locked evidence, and third-party sidecar notices
- [`CHANGELOG.md`](CHANGELOG.md) — Full revision history through `v1.8.0` (`H7`)
