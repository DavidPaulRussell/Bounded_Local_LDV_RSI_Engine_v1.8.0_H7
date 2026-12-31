# B18 — Bounded_Local_LDV_RSI_Engine

**Title:** Bounded Local Recursive Self-Improvement (`LDV-RSI`) Engine
**Doc ID:** `MPW-UMF-8S-018` · **Spec:** `18_Bounded_Local_LDV_RSI_Engine_Master_Prompt_Workflow.md` · **Spec SHA-256:** `0756faf210197c9146f8102552e0b4ddfc18ac5fca48b72597d41473d61169c7`
**Execution ID:** `B18-refimpl-python-1.0.0` · **Mode:** Python reference implementation on synthetic fixtures (Windows x64, Python 3.15.2)
**Status:** EXECUTED (Python reference scope, honest gate labeling); **PRODUCTION HOLD remains**.

## What this build is
Bounded local LDV RSI engine: immutable-TCB write denial, out-of-scope mutation rejection, 5 strict-descent PNRG1 shrink cycles, plateau escape and bit-exact promote/rollback.

## Phase / gate summary
| Phase | Short title | Gate criterion present | Status | Bound cards |
|---:|---|:---:|---|---:|
| 0 | Locking the Immutable TCB & Frozen Benchmark Oracle | yes | **PARTIAL** | 156 |
| 1 | Scoped `PRP1` Optimization Patch Language | yes | **PASS** | 153 |
| 2 | Sandboxed $\mathrm{OVPP}_{\alpha^*}$ Defect-Descent Loop | yes | **PASS** | 260 |
| 3 | Stillness Detection & Bounded Level 11 Axiom Inversion | yes | **PASS** | 131 |
| 4 | Sovereign `K_human` Promotion & Level 8 Meta-Chain Migration | yes | **PARTIAL** | 245 |
| 5 | Reward-Hacking & Specification-Gaming Red-Team Suite | no (auxiliary) | **OPEN** | 107 |

Gate summary (G00 gate phases only): PASS=3, PARTIAL=2, BLOCKED=0, OPEN=0 of 5.
Auxiliary crosswalk phases without G00 criteria are OPEN and do not alter the gate tally.

## Reproduce / verify
- Run pipeline: `python src/run_b18.py` (cwd = build folder)
- Cold replay: `python src/replay_b18.py --out verification/replay/run1/digest.json`
- Preflight: `python src/preflight_b18.py`
- Tests: `python -m pytest tests/test_b18.py -q`
- Reports: `python src/write_reports_b18.py`

## Key evidence
- Timing-stripped replay digest: `71ab019126333df675caf85b3e08142e067398a12e1257404387e8ea8ae32f5a` (3 cold replays: PASS)
- Tests: PASS (10 passed, log `logs/pytest.log`)
- Preflight: PASS (17/17 required; informational failures: ['c11_compiler_available', 'tex_toolchain_available', 'verilator_iverilog_available', 'tpm_or_hsm_available', 'linux_target_available', 'cuda_gpu_available'])
- Dossier: `dossier/` (flattened key evidence) · Checksums: `SHA256SUMS.txt`
- Source register: `registry/source-register.md` · Honest accounting: `task-evidence.md` (**0 of 1052 bound cards claimed satisfied**)
- Failure cards: `failure-cards.md` · Limitations: `limitations.md`

## Honesty boundary
Python reference only; native C11/C#/ARM64/Linux/TPM/QEMU/FPGA/browser/TeX/third-party audits are NOT executed unless explicitly shown as local evidence. Timing-stripped digest replays are reproducible; wall-clock figures are single-host indicative. Finished Future archive verdicts are context only and were not used as evidence. PRODUCTION HOLD is not lifted.
