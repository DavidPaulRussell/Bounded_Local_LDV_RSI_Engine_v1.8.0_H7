# B18 — Next Iteration Plan

## Current state
- Python reference executed on synthetic fixtures; phases: P0:PARTIAL / P1:PASS / P2:PASS / P3:PASS / P4:PARTIAL / P5:OPEN; 0 of 1052 cards claimed; PRODUCTION HOLD remains.
- Replay digest `71ab019126333df675caf85b3e08142e067398a12e1257404387e8ea8ae32f5a` reproduced PASS across 3 cold replays.

## Priority actions to close gaps
1. **Native runtime path:** implement and compile the C11 (and C# where specified) boundary/protocol components on Windows + Linux with static typing and canonical ABI structs; rerun the probe predicates natively and add ASan/UBSan fuzzing.
2. **Hardware / cross-OS:** run the same replay digests on Linux and ARM64 where the spec requires; add QEMU/ring0, TPM/HSM, FPGA/Verilator, or GPU only when the specific build requires them.
3. **Real data & scale:** replace the scaled synthetic fixture with the specified real workload/scale (e.g. real repos/ledgers/streams/sensor logs/OCR PDFs), preserving deterministic replay and exact invariants.
4. **Address every failure card:** close each target miss in `failure-cards.md` with direct evidence; do not convert blockers into claims without measurement.
5. **Third-party audit & operator approval:** schedule independent verification, complete SQG/QG scorecards, and only then request explicit operator approve to lift PRODUCTION HOLD.

## Planned next build in portfolio order
`B19` — B19_ED5B_LittleBit_PNRG1_Transduction_Compiler
