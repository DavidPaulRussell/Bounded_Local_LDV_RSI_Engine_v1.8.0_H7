# Hardened Location Audit - B18_Bounded_Local_LDV_RSI_Engine

- Package version: **1.8.0** / release line **`v1.8.0-neural-kits-hardened`** / hardening revision **H7**
- Audit schema: **`neural-kit-audit/v8`**
- Audit result: **PASS**
- Blocking issues: **0**; warnings: **23**
- Files audited: **178** (1,613,469 bytes; 178 file records; **77,178** text lines)
- Generated audit artifacts excluded from self-scan: HARDENED_LOCATION_AUDIT.md, hardened_location_audit.json
- Manifest file accounting: **178/178** files covered by checksum manifests or declared manifest roots; unaccounted **0**
- Per-file SHA-256 digests recorded: **178** (hash algorithm: `sha256`)
- Encoding detail: UTF-16 text logs line-audited: 0; binary/other skipped: 0
- Line metrics: trailing-whitespace lines 0, non-ASCII lines 301, zero-width-character lines 0, max line length 674
- Text parse totals: JSON 58, JSONL 2 (51 records), Python 13 (13 byte-compiled), JavaScript 26/26, YAML 1/1 (unique-key loader), Markdown 64, CSV 0, SHA manifests 4
- Security scan (AST Python + comment-aware JS + secrets): **0** finding(s)

## Integrity checks

| Check | Result |
|---|---|
| Vendor manifest (59 files / 12 kits) | PASS |
| Sidecar evidence and manifests | PASS |
| Original build SHA256SUMS.txt | PASS |
| Repository integration SHA256SUMS_REPO_INTEGRATION.txt | PASS |
| Cross-document version consistency | PASS |
| Stored audit artifacts (schema/freshness) | PASS |
| Full file accounting (all files covered) | PASS |
| File-level/per-line audit + per-file SHA-256 | PASS |

### SHA-256 manifests verified

| Manifest | Entries | Files checked | Ephemeral skipped | Result | Problems |
|---|---:|---:|---:|---|---|
| `SHA256SUMS.txt` | 87 | 87 | 0 | PASS |  |
| `SHA256SUMS_NEURAL_UPGRADE.txt` | 70 | 70 | 0 | PASS |  |
| `SHA256SUMS_REPO_INTEGRATION.txt` | 18 | 18 | 0 | PASS |  |
| `upgrades/neural_research_kits/SHA256SUMS_UPGRADE.txt` | 68 | 68 | 0 | PASS |  |

## Line-by-line totals by kind

| Kind | Files | Bytes | Lines | Trail ws lines | Non-ASCII lines | Zero-width lines | Max line | Files with issues | Files with warnings |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `gitattributes` | 1 | 102 | 2 | 0 | 0 | 0 | 93 | 0 | 0 |
| `gitignore` | 1 | 207 | 14 | 0 | 0 | 0 | 63 | 0 | 0 |
| `js` | 26 | 142,767 | 3,225 | 0 | 15 | 0 | 240 | 0 | 0 |
| `json` | 58 | 965,119 | 65,640 | 0 | 81 | 0 | 535 | 0 | 0 |
| `jsonl` | 2 | 18,981 | 51 | 0 | 0 | 0 | 536 | 0 | 0 |
| `log` | 5 | 4,794 | 34 | 0 | 0 | 0 | 338 | 0 | 2 |
| `md` | 64 | 248,433 | 3,283 | 0 | 205 | 0 | 674 | 0 | 0 |
| `py` | 13 | 167,187 | 3,882 | 0 | 0 | 0 | 318 | 0 | 0 |
| `txt` | 7 | 63,138 | 972 | 0 | 0 | 0 | 143 | 0 | 0 |
| `yml` | 1 | 2,741 | 75 | 0 | 0 | 0 | 164 | 0 | 0 |

## Line-by-line file audit

Every non-generated file present at audit time is listed with its size, line count, line-ending style, encoding,
line metrics (tabs, trailing whitespace, max line length), per-line NUL/control-character checks,
parser/syntax result, flags, full SHA-256 digest and manifest accounting coverage. The generated audit
artifacts themselves are excluded to avoid self-referential digests.

| File | Kind | Bytes | Lines | Endings | Enc | Tabs | Trail ws | Max len | Status | Covered by | SHA-256 | Flags |
|---|---|---:|---:|---|---|---:|---:|---:|---|---|---|---|
| `.gitattributes` | gitattributes | 102 | 2 | lf | utf-8 | 0 | 0 | 93 | ok | integration | ed372ba07377972c6f83f2a3d8ac0efe17a468da2eff2b6392dbb72f113b8b12 |  |
| `.github/workflows/ci.yml` | yml | 2,741 | 75 | lf | utf-8 | 0 | 0 | 164 | ok | integration | 8c8c5599ff1dc34416072c32425af24486afa565266ebdb2d59791720cdfbb47 |  |
| `.gitignore` | gitignore | 207 | 14 | lf | utf-8 | 0 | 0 | 63 | ok | integration | 03b4c04ccd4ac1a40a06b1046c677fe391df1b4d2207539d9475b474b9837b0c |  |
| `CHANGELOG.md` | md | 11,851 | 234 | lf | utf-8 | 0 | 0 | 125 | ok | integration | 3723c0af3d8274ee28fd735e1ae90b746bf9ff58ab5472d74dc16acb99750a04 |  |
| `COPYRIGHT` | txt | 1,401 | 29 | lf | utf-8 | 0 | 0 | 77 | ok | integration | 2bde7220f1649ebd167bfd050808db08e04feb279350d86293d5792c0237ae5b |  |
| `LICENSE` | txt | 35,149 | 674 | lf | utf-8 | 0 | 0 | 78 | ok | integration | 3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986 |  |
| `NEURAL_UPGRADE.md` | md | 3,021 | 44 | lf | utf-8 | 0 | 0 | 128 | ok | sidecar-root | db9573415b019317ea587dee76c91a00d35c0dee37bfc06ac92b50ddebf973f2 |  |
| `NOTICE` | txt | 1,230 | 26 | lf | utf-8 | 0 | 0 | 84 | ok | integration | dfbf80a956176e87d2fefd25c80b030a1ce4455aeb21dee9e03f0c35530ce726 |  |
| `README.md` | md | 2,935 | 40 | lf | utf-8 | 0 | 0 | 361 | ok | original | 826a2acc4d2d2186ded691c108098a424a2e24d5eb69a3eef8e6b3159dab80b9 |  |
| `README_RELEASE.md` | md | 4,555 | 49 | lf | utf-8 | 0 | 0 | 428 | ok | integration | 2910bb3a89da9c45248ca2a83507ad7d5895bff4f2f19645b46b1d2e6ac37361 |  |
| `SHA256SUMS.txt` | txt | 7,662 | 87 | lf | utf-8 | 0 | 0 | 102 | ok | manifest-root | e2cafd188809d94079fab26cd0f445c67e5f3eb4028afcdfdd97d8656fc3a207 |  |
| `SHA256SUMS_NEURAL_UPGRADE.txt` | txt | 9,159 | 70 | lf | utf-8 | 0 | 0 | 143 | ok | manifest-root | 2c7713635bcd5b0a5f9bc2059b90a7e2e7f90e473c97361f063eb253ef10e78f |  |
| `SHA256SUMS_REPO_INTEGRATION.txt` | txt | 1,621 | 18 | lf | utf-8 | 0 | 0 | 108 | ok | manifest-root | d44bd5fe77bcb36b3296023003cc21af68f1f0328f2c70149283051ab1d9e2fa |  |
| `artifacts_digest.json` | json | 6,827 | 223 | lf | utf-8 | 0 | 0 | 88 | ok | original | 42173e5b68c73362f0237b4c006ffd3cbc220a9371a08a9ad417a7a287531bdf |  |
| `build-receipt.json` | json | 2,798 | 99 | lf | utf-8 | 0 | 0 | 125 | ok | original | e0cfda0b17000ff64ed13fe7c00f0f7b9e0397aacdb0c05dbaae645471665ca9 |  |
| `component-run.json` | json | 2,196 | 84 | lf | utf-8 | 0 | 0 | 123 | ok | original | a17b8de9242c1fd953e0370dc328088ff5b3681d7944c2b05d3748da720b2381 |  |
| `config.json` | json | 2,303 | 83 | lf | utf-8 | 0 | 0 | 275 | ok | original | 83ad0231b9c0fbfc39253a996cc3add15c2b6e2dfb75b3aca6e17b8ee44d0600 |  |
| `contract/boundary.schema.json` | json | 1,295 | 59 | lf | utf-8 | 0 | 0 | 182 | ok | original | cc9063b9a907b21ddcbc496f759c12197a757e830daed103495bf4e15cbcfdae |  |
| `contract/errors.json` | json | 643 | 18 | lf | utf-8 | 0 | 0 | 104 | ok | original | 911d1622849503f2daa3d2fecf551255a5a9597b63b76c07c6d731b3cfeb7dad |  |
| `decisions.md` | md | 1,929 | 12 | lf | utf-8 | 0 | 0 | 261 | ok | original | 08428b0d2cd4f7fad597e88f2a2bf3a218f0969404b4b6f676d468e2d4d15c1a |  |
| `dossier/README.md` | md | 2,935 | 40 | lf | utf-8 | 0 | 0 | 361 | ok | original | 826a2acc4d2d2186ded691c108098a424a2e24d5eb69a3eef8e6b3159dab80b9 |  |
| `dossier/b18_core.json` | json | 945 | 34 | lf | utf-8 | 0 | 0 | 123 | ok | original | 16da78f8e349660a797ff4b7e0e1a2a60f589498f273d497372435b71f6536f3 |  |
| `dossier/component-run.json` | json | 2,196 | 84 | lf | utf-8 | 0 | 0 | 123 | ok | original | f8da76be8aa2bd7fe92d8fb222b9db4a4e559587c92d361cae7a2897ceae6bcf |  |
| `dossier/config.json` | json | 2,303 | 83 | lf | utf-8 | 0 | 0 | 275 | ok | original | 83ad0231b9c0fbfc39253a996cc3add15c2b6e2dfb75b3aca6e17b8ee44d0600 |  |
| `dossier/decisions.md` | md | 1,929 | 12 | lf | utf-8 | 0 | 0 | 261 | ok | original | 08428b0d2cd4f7fad597e88f2a2bf3a218f0969404b4b6f676d468e2d4d15c1a |  |
| `dossier/failure-cards.md` | md | 1,963 | 31 | lf | utf-8 | 0 | 0 | 153 | ok | original | 78462bbec7e8822cd2748284cba710f6566cddf1a3f63921592d845dfbaa4fbe |  |
| `dossier/ff_triage.md` | md | 2,731 | 41 | lf | utf-8 | 0 | 0 | 218 | ok | original | 873a68ba0a93610f63fb18b0c01d659f36c784ed90c9ad63e594cb125926c748 |  |
| `dossier/handoff.md` | md | 1,336 | 18 | lf | utf-8 | 0 | 0 | 304 | ok | original | 418b0772ab12412bce6b66556676faf47fe9590830acd5587486d31eb4b9ba52 |  |
| `dossier/hardening.md` | md | 1,673 | 16 | lf | utf-8 | 0 | 0 | 187 | ok | original | f5c7c68a674441793463fa6c4536c93caa21eb54207533a3e7bd55f4d8f0f6c8 |  |
| `dossier/limitations.md` | md | 1,867 | 22 | lf | utf-8 | 0 | 0 | 204 | ok | original | a07e0a093bb74c3f0bf494462e605b4354172a349a6c6c8abf1b9eef930ca5f3 |  |
| `dossier/mechanism-design.md` | md | 2,009 | 46 | lf | utf-8 | 0 | 0 | 298 | ok | original | d8091c40a18ae673ebe57e9b156edc88110fcdbc9cfa0fe2e004c3c1abd40d28 |  |
| `dossier/next-iteration-plan.md` | md | 1,464 | 15 | lf | utf-8 | 0 | 0 | 240 | ok | original | c33aae03f8f3221ada03349f7310541816f00881d7e14ad5666733ec34f39486 |  |
| `dossier/phase_0.json` | json | 3,200 | 74 | lf | utf-8 | 0 | 0 | 535 | ok | original | 44033cd7f9aa4c3cb252aba785f162c2a4f6ac20cbf21899428cb7992111622f |  |
| `dossier/phase_0_report.md` | md | 2,227 | 55 | lf | utf-8 | 0 | 0 | 525 | ok | original | 88e8d4de8078d4b55561b6841e8270397268f814d49d2a19b6a37fe930091e2f |  |
| `dossier/phase_1.json` | json | 2,837 | 68 | lf | utf-8 | 0 | 0 | 295 | ok | original | 1c83e07aa76ae0104d0f6a6a0b3aa2ca4cadd3f3f8dc74d298f50b32cb28b7ba |  |
| `dossier/phase_1_report.md` | md | 2,034 | 55 | lf | utf-8 | 0 | 0 | 285 | ok | original | 9a3f481d779aef73fe213e0fe7fbf414cf8b89b53b313c57ee273df7ac145225 |  |
| `dossier/phase_2.json` | json | 2,776 | 68 | lf | utf-8 | 0 | 0 | 295 | ok | original | d8ed9a7c444f49b176a186977df5d5a4b25eef05bbb00c87de4a8ff5ddc6e5f9 |  |
| `dossier/phase_2_report.md` | md | 2,037 | 55 | lf | utf-8 | 0 | 0 | 285 | ok | original | 128fba2f2bb6f00e1b56072ba1a05b1a65ebd681da34d5dddf7598f19bade4c7 |  |
| `dossier/phase_3.json` | json | 2,646 | 68 | lf | utf-8 | 0 | 0 | 295 | ok | original | 595d412b40eb536b5b4d1d3d82444c61de8296a51d969fc8a47fda498dd2d942 |  |
| `dossier/phase_3_report.md` | md | 1,991 | 55 | lf | utf-8 | 0 | 0 | 285 | ok | original | d2daaa7ba5b26d147ae218bef5fca58783faa1e918f2be40a471ddd69a71adef |  |
| `dossier/phase_4.json` | json | 3,081 | 68 | lf | utf-8 | 0 | 0 | 535 | ok | original | fd73eef539a163a1747c725dcaceea131183152119f544ecd35026c67301d907 |  |
| `dossier/phase_4_report.md` | md | 2,226 | 55 | lf | utf-8 | 0 | 0 | 525 | ok | original | 3bd7ff5f08f1d3cacec5a7bb5fcd9765fe6a27e67039552d2b815288a863dae4 |  |
| `dossier/phase_5.json` | json | 2,480 | 70 | lf | utf-8 | 0 | 0 | 156 | ok | original | f527bc87ccb4ec8876156e26bf3288855bc7d2ebf86f2871bc1d27f2c7185d8b |  |
| `dossier/phase_5_report.md` | md | 1,876 | 55 | lf | utf-8 | 0 | 0 | 186 | ok | original | a069c22f39bdc006f558a058abf305e1120c575d02d19e25542f4e87e3dd2c73 |  |
| `dossier/replay.json` | json | 817 | 30 | lf | utf-8 | 0 | 0 | 113 | ok | original | 5180358fc6bfa49de69528f8a16bce78a474ce687ad8a8677de10a7f6e665d27 |  |
| `dossier/replay_baseline.json` | json | 4,153 | 98 | lf | utf-8 | 0 | 0 | 194 | ok | original | 8025de79ad935ab321063062e1abcda513761cdb5b8a5ee31bdf6747d6b54314 |  |
| `dossier/report.json` | json | 5,122 | 188 | lf | utf-8 | 0 | 0 | 318 | ok | original | 5f44b2b6ee3a6a2fdd5ce28d79d25d8c34d5733b46426f915b15294d5ce4093f |  |
| `dossier/results.md` | md | 4,816 | 58 | lf | utf-8 | 0 | 0 | 598 | ok | original | edb93934eb81acf95fa7ef1b7fa6933a3b8e8dc90dbf7835bcb990da471b6e57 |  |
| `dossier/resume.md` | md | 791 | 17 | lf | utf-8 | 0 | 0 | 179 | ok | original | 09e7eb02cf8676c3f63604dc6fc70e570ca938780ba95866a141202e10784620 |  |
| `dossier/rollback-register.md` | md | 817 | 9 | lf | utf-8 | 0 | 0 | 238 | ok | original | c5f7b6cf571ee7c50ec24233590c08b6d01364492e0db6e99f5ea7ccd541fc0d |  |
| `dossier/spec-scope.md` | md | 3,701 | 43 | lf | utf-8 | 0 | 0 | 330 | ok | original | ba3bccb0a712c5a4646493e46d11d68c4039da70a5718b2450b453b88774ae7d |  |
| `dossier/task-evidence.md` | md | 18,695 | 119 | lf | utf-8 | 0 | 0 | 322 | ok | original | 673eaddf21f0cb9f72d8c8ae9a55589db2b9ed7db3416e3c3d8a475c5f50485f |  |
| `dossier/threat-model.md` | md | 1,960 | 14 | lf | utf-8 | 0 | 0 | 264 | ok | original | 94a5700b83a7107c39d1f01d5f96e140a9713f2090c6f67bddf70651f0715451 |  |
| `failure-cards.md` | md | 1,963 | 31 | lf | utf-8 | 0 | 0 | 153 | ok | original | 78462bbec7e8822cd2748284cba710f6566cddf1a3f63921592d845dfbaa4fbe |  |
| `ff_triage.md` | md | 2,731 | 41 | lf | utf-8 | 0 | 0 | 218 | ok | original | 873a68ba0a93610f63fb18b0c01d659f36c784ed90c9ad63e594cb125926c748 |  |
| `fixtures/expected.jsonl` | jsonl | 6,448 | 20 | lf | utf-8 | 0 | 0 | 322 | ok | original | af38b2ae983c4e129da1a49f3b83fcd60ae9c892e2c694a6fd403ec5ead8e0d3 |  |
| `handoff.md` | md | 1,336 | 18 | lf | utf-8 | 0 | 0 | 304 | ok | original | 418b0772ab12412bce6b66556676faf47fe9590830acd5587486d31eb4b9ba52 |  |
| `hardening.md` | md | 1,673 | 16 | lf | utf-8 | 0 | 0 | 187 | ok | original | f5c7c68a674441793463fa6c4536c93caa21eb54207533a3e7bd55f4d8f0f6c8 |  |
| `limitations.md` | md | 1,867 | 22 | lf | utf-8 | 0 | 0 | 204 | ok | original | a07e0a093bb74c3f0bf494462e605b4354172a349a6c6c8abf1b9eef930ca5f3 |  |
| `logs/preflight.log` | log | 1,025 | 8 | crlf | utf-8 | 0 | 0 | 310 | ok | original | 5cad4239dafd2450cb3dc7e05afefb1f855ac9da4501f5ab91d46b2d31fc8b2b |  |
| `logs/pytest.log` | log | 302 | 3 | crlf | utf-8 | 0 | 0 | 199 | ok | original | f889ce596f72e6a9882fa3a12cc86490c48e9c68d4a0070ee1d9ef22ca1f8bd9 |  |
| `logs/replay.log` | log | 1,677 | 10 | mixed | utf-8 | 0 | 0 | 256 | warning | original | c55a79164d3de3b286b49cf2fa87340609f847a2d832d364d9ec6ad5a7e68daf | mixed line endings (CRLF/LF/CR) |
| `logs/reports.log` | log | 791 | 7 | mixed | utf-8 | 0 | 0 | 199 | warning | original | 3503ff4be9d76f107e051c649777c5c5f02b2eaa3723c09ebbc9bab37e230e71 | mixed line endings (CRLF/LF/CR) |
| `logs/run.log` | log | 999 | 6 | crlf | utf-8 | 0 | 0 | 338 | ok | original | 21355f296c9ff3f4fd2c15f4bf5278d3e77cd62276622681ca2de3adc6784072 |  |
| `mechanism-design.md` | md | 2,009 | 46 | lf | utf-8 | 0 | 0 | 298 | ok | original | d8091c40a18ae673ebe57e9b156edc88110fcdbc9cfa0fe2e004c3c1abd40d28 |  |
| `neural_research_kits/INTEGRATION_MATRIX.md` | md | 5,127 | 33 | lf | utf-8 | 0 | 0 | 331 | ok | integration | 3f67f5b06776ae85627ba98ff65237053286efc0980c40f7da5fcf8a5cfb5e0e |  |
| `neural_research_kits/PROVENANCE.md` | md | 9,803 | 154 | lf | utf-8 | 0 | 0 | 172 | ok | integration | f7b1cc6b8469c42dd17afa4f9a8e2accd77bc4e5e15ad8e9ae7cc18fa444fc74 |  |
| `neural_research_kits/README.md` | md | 7,607 | 153 | lf | utf-8 | 0 | 0 | 147 | ok | integration | 543a9058a53c254ab550486a1cc921facf7c9c6bc06a1d0fa539424f4cfb6c5a |  |
| `neural_research_kits/__init__.py` | py | 1,910 | 61 | lf | utf-8 | 0 | 0 | 102 | ok | integration | b96d3876d3e997745ff4a900e6d877c2b80c461ff9d35f2352a4fb3e2b372e7f |  |
| `neural_research_kits/__main__.py` | py | 6,065 | 149 | lf | utf-8 | 0 | 0 | 109 | ok | integration | da3f3f1dd5a0907ce04581599b5f19cb854df453d621442e10c0bb6e9124d2ed |  |
| `neural_research_kits/affine.py` | py | 11,611 | 325 | lf | utf-8 | 0 | 0 | 98 | ok | integration | 94346ec3f396606d27a146ba599c9dc26cc91d58ecaf1106a1a23b3618735c92 |  |
| `neural_research_kits/audit.py` | py | 48,704 | 1041 | lf | utf-8 | 0 | 0 | 318 | ok | integration | bc47c35d0998cd26b44080a73c80c99d84b08f16a52a28a8f08419e3310219c0 |  |
| `neural_research_kits/bindings.py` | py | 8,604 | 202 | lf | utf-8 | 0 | 0 | 116 | ok | integration | bf02d174c408854eec6caa36e75f9e00080dcb327801f9bc5f3e945aaf85c162 |  |
| `neural_research_kits/runner.py` | py | 25,678 | 576 | lf | utf-8 | 0 | 0 | 107 | ok | integration | 9a6fd0c0b024ce57e66370a436365b43278fb33cf6f3092f4c83581d0a2c2313 |  |
| `next-iteration-plan.md` | md | 1,464 | 15 | lf | utf-8 | 0 | 0 | 240 | ok | original | c33aae03f8f3221ada03349f7310541816f00881d7e14ad5666733ec34f39486 |  |
| `preflight/report.json` | json | 5,122 | 188 | lf | utf-8 | 0 | 0 | 318 | ok | original | 5f44b2b6ee3a6a2fdd5ce28d79d25d8c34d5733b46426f915b15294d5ce4093f |  |
| `qualification/b18_core.json` | json | 945 | 34 | lf | utf-8 | 0 | 0 | 123 | ok | original | 16da78f8e349660a797ff4b7e0e1a2a60f589498f273d497372435b71f6536f3 |  |
| `registry/anchors.json` | json | 31,547 | 1064 | lf | utf-8 | 0 | 0 | 138 | ok | original | a109acc8b506cec14b7f5b976b9d0f1e8902c43d78e2e48d4a5521f32f5f7a06 |  |
| `registry/source-register.md` | md | 7,029 | 44 | lf | utf-8 | 0 | 0 | 269 | ok | original | 7dcdf0c7b2b9669d45cbfe9f965043130dae1d2d902ef82ab475eaef227efca9 |  |
| `registry/sources.jsonl` | jsonl | 12,533 | 31 | lf | utf-8 | 0 | 0 | 536 | ok | original | d4f2d8c55584d1199e881ce08bf8473e61b82f8c44a6d19d5e96d667a473d013 |  |
| `results.md` | md | 4,816 | 58 | lf | utf-8 | 0 | 0 | 598 | ok | original | edb93934eb81acf95fa7ef1b7fa6933a3b8e8dc90dbf7835bcb990da471b6e57 |  |
| `resume.md` | md | 791 | 17 | lf | utf-8 | 0 | 0 | 179 | ok | original | 09e7eb02cf8676c3f63604dc6fc70e570ca938780ba95866a141202e10784620 |  |
| `rollback-register.md` | md | 817 | 9 | lf | utf-8 | 0 | 0 | 238 | ok | original | c5f7b6cf571ee7c50ec24233590c08b6d01364492e0db6e99f5ea7ccd541fc0d |  |
| `spec-scope.md` | md | 3,701 | 43 | lf | utf-8 | 0 | 0 | 330 | ok | original | ba3bccb0a712c5a4646493e46d11d68c4039da70a5718b2450b453b88774ae7d |  |
| `src/preflight_b18.py` | py | 385 | 10 | lf | utf-8 | 0 | 0 | 91 | ok | original | 911533910e69e1acfdbc96942f5a3cf497cd3fcc3fadf9796a7eac60f5bd4dbb |  |
| `src/replay_b18.py` | py | 557 | 13 | lf | utf-8 | 0 | 0 | 91 | ok | original | c19bc75ee459134f5a958d48e14d8089676d01dde470ccdb4857272e8b226bf4 |  |
| `src/run_b18.py` | py | 399 | 10 | lf | utf-8 | 0 | 0 | 102 | ok | original | c7096380e9995c38050d77ed97ce321770d66e0e2ece5c4110c4c7a1a8e1b0ee |  |
| `src/write_reports_b18.py` | py | 380 | 10 | lf | utf-8 | 0 | 0 | 90 | ok | original | de1beb0aaa173a0cf9fba135344be64a4a93a6ea262edc99057019e4a604d2c1 |  |
| `task-evidence.md` | md | 18,695 | 119 | lf | utf-8 | 0 | 0 | 322 | ok | original | 673eaddf21f0cb9f72d8c8ae9a55589db2b9ed7db3416e3c3d8a475c5f50485f |  |
| `tests/test_b18.py` | py | 5,232 | 130 | lf | utf-8 | 0 | 0 | 149 | ok | original | d96cf6e3c5fa584c171db9ac74579115aedc6a1af963c558cf47c691538afe90 |  |
| `tests/test_neural_kits.py` | py | 28,913 | 718 | lf | utf-8 | 0 | 0 | 115 | ok | integration | 8243d113d1c4492bbf1a26eb2f6804ac9ef66a0da6dfab8c3e1b61cf71d3f96c |  |
| `threat-model.md` | md | 1,960 | 14 | lf | utf-8 | 0 | 0 | 264 | ok | original | 94a5700b83a7107c39d1f01d5f96e140a9713f2090c6f67bddf70651f0715451 |  |
| `upgrades/neural_research_kits/ABILITY_REPORT.md` | md | 6,276 | 60 | lf | utf-8 | 0 | 0 | 322 | ok | sidecar-root, sidecar-inner | 1d3daac9fe09ef2328d3fb3fe2e6f9d850f356c93ef77ea43bf231f6f1ceed19 |  |
| `upgrades/neural_research_kits/PERFORMANCE_REPORT.md` | md | 1,212 | 21 | lf | utf-8 | 0 | 0 | 97 | ok | sidecar-root, sidecar-inner | b71367ef2dedb168f3616a5deb0fff5205b2133edbd67cf3024058cb52d7d6dc |  |
| `upgrades/neural_research_kits/README.md` | md | 3,001 | 57 | lf | utf-8 | 0 | 0 | 94 | ok | sidecar-root, sidecar-inner | 83ab55b3ba9d8f6bc7bbd1ec0843fac9b2becde5dffb7a583641b7787ba370c3 |  |
| `upgrades/neural_research_kits/SHA256SUMS_UPGRADE.txt` | txt | 6,916 | 68 | lf | utf-8 | 0 | 0 | 113 | ok | sidecar-root | 611a56b82f69dbcd7d08c9ec8e667f41d1a98132186c0cccb77518f275db8c1a |  |
| `upgrades/neural_research_kits/apply_kits.js` | js | 22,855 | 607 | lf | utf-8 | 0 | 0 | 114 | ok | sidecar-root, sidecar-inner | 64acdcdb4852bb4c3d6681fe1a9cc9e8c30495cbfb5aff728d4a2bdc164dc6d4 |  |
| `upgrades/neural_research_kits/apply_kits.py` | py | 28,749 | 637 | lf | utf-8 | 0 | 0 | 198 | ok | sidecar-root, sidecar-inner | 7f9c2f5c442090ac0343ebe65d4fbb1df59c77bf2fd7f5eee9894a7f8b8883fc |  |
| `upgrades/neural_research_kits/kit_application.json` | json | 12,206 | 528 | lf | utf-8 | 0 | 0 | 100 | ok | sidecar-root, sidecar-inner | d89dc428a46c7b3c68ccd96c3b9ee98a27b1799d15d24f1045fc1e97ed084007 |  |
| `upgrades/neural_research_kits/performance_report.json` | json | 1,191 | 42 | lf | utf-8 | 0 | 0 | 95 | ok | sidecar-root, sidecar-inner | b435784c87f360d9afe0426aff4be7b298a195b6fa9a15b065db550472b76301 |  |
| `upgrades/neural_research_kits/upgrade_results.json` | json | 11,898 | 513 | lf | utf-8 | 0 | 0 | 114 | ok | sidecar-root, sidecar-inner | a592ef2fd27ddf52fb74f2dc6ed520a69427b4281df1b221c95523ec7098b34a |  |
| `upgrades/neural_research_kits/vendor/K01_Formula_Neural/README.md` | md | 4,184 | 46 | lf | utf-8 | 0 | 0 | 583 | ok | sidecar-root, sidecar-inner | a2a94305a87620d59bf2671728af88b08c31fd07b818100f896d54c691d361eb |  |
| `upgrades/neural_research_kits/vendor/K01_Formula_Neural/network.js` | js | 12,495 | 279 | crlf | utf-8 | 0 | 0 | 197 | ok | sidecar-root, sidecar-inner | 7ba5d9120d5df516d82913daaef0bc467e89160d2f8a58c8252526331b033b97 |  |
| `upgrades/neural_research_kits/vendor/K02_Sentence_Network/README.md` | md | 3,878 | 45 | lf | utf-8 | 0 | 0 | 435 | ok | sidecar-root, sidecar-inner | 9893dad4b80a8752efd581a04ac7a1b3903d639fc76169821680183babc80395 |  |
| `upgrades/neural_research_kits/vendor/K02_Sentence_Network/fabric.js` | js | 10,672 | 207 | crlf | utf-8 | 0 | 0 | 240 | ok | sidecar-root, sidecar-inner | f4571ddc79fa6507a6ab65946872573568583b0dce2a0e35e87d1ebad97fbd10 |  |
| `upgrades/neural_research_kits/vendor/K03_Event_Memory/README.md` | md | 6,604 | 74 | lf | utf-8 | 0 | 0 | 584 | ok | sidecar-root, sidecar-inner | 1df988af1ea0d3d772d631ceef511588a539fe506d731a0f89988afd6e60941e |  |
| `upgrades/neural_research_kits/vendor/K03_Event_Memory/circuits.json` | json | 27,051 | 1976 | lf | utf-8 | 0 | 0 | 25 | ok | sidecar-root, sidecar-inner | d32fd7ecb505295ca83e92e321f95325daa1c27aa81dd5b7b2ba0344b5fc50d8 |  |
| `upgrades/neural_research_kits/vendor/K03_Event_Memory/events.js` | js | 7,174 | 150 | lf | utf-8 | 0 | 0 | 136 | ok | sidecar-root, sidecar-inner | 878cc77e429cf37d877c465f3f468612e1ca410870a0a18fe6174117d14b7b22 |  |
| `upgrades/neural_research_kits/vendor/K03_Event_Memory/world.js` | js | 2,324 | 47 | lf | utf-8 | 0 | 0 | 140 | ok | sidecar-root, sidecar-inner | fb60f99ef3f37f77e8550629b1486544573bf3bacfba94fef753533b0b555646 |  |
| `upgrades/neural_research_kits/vendor/K04_Neural_Memory_Discovery/README.md` | md | 5,039 | 53 | lf | utf-8 | 0 | 0 | 515 | ok | sidecar-root, sidecar-inner | fdfb1eab305130a5b402c2534e1d7dd72d939400e15e311138e19a793b60f995 |  |
| `upgrades/neural_research_kits/vendor/K04_Neural_Memory_Discovery/answers.js` | js | 915 | 24 | lf | utf-8 | 0 | 0 | 102 | ok | sidecar-root, sidecar-inner | 879b51eacc3883042b38c29120125de781a1444e32019efd952231e792b1b093 |  |
| `upgrades/neural_research_kits/vendor/K04_Neural_Memory_Discovery/compile.js` | js | 5,426 | 130 | lf | utf-8 | 0 | 0 | 109 | ok | sidecar-root, sidecar-inner | c409bae5fd934373a7ec5ff6d6ed00fe401f2747d86af3c22cd87dae19f0a189 |  |
| `upgrades/neural_research_kits/vendor/K04_Neural_Memory_Discovery/graphs.json` | json | 231,392 | 16838 | lf | utf-8 | 0 | 0 | 25 | ok | sidecar-root, sidecar-inner | 32f295aab0e8998ecf419eae37ff0cf214b31259fc6d67ea8355fc2801b778ab |  |
| `upgrades/neural_research_kits/vendor/K04_Neural_Memory_Discovery/learn.js` | js | 3,425 | 89 | lf | utf-8 | 0 | 0 | 91 | ok | sidecar-root, sidecar-inner | c1b27991060746780bde7b081462a422f2a5303ef3965ad64990a866817c3b4c |  |
| `upgrades/neural_research_kits/vendor/K05_Neural_Memory/README.md` | md | 5,889 | 56 | lf | utf-8 | 0 | 0 | 674 | ok | sidecar-root, sidecar-inner | 417d9f958016568641adf6c0312ec2ec2357063def3808b660e66b2410feb1ff |  |
| `upgrades/neural_research_kits/vendor/K05_Neural_Memory/network.js` | js | 11,873 | 271 | crlf | utf-8 | 0 | 0 | 169 | ok | sidecar-root, sidecar-inner | 4cd3b92b2ccb2978c38d6043a3625d6c727aa6ced712820f1a4153dac672a2a5 |  |
| `upgrades/neural_research_kits/vendor/K05_Neural_Memory/results.json` | json | 5,717 | 334 | lf | utf-8 | 0 | 0 | 37 | ok | sidecar-root, sidecar-inner | ce87fb5cd17a0b6fe389cf336b4e14ad639784019c953e9f1086888827131261 |  |
| `upgrades/neural_research_kits/vendor/K06_Question_Circuit/README.md` | md | 5,918 | 58 | lf | utf-8 | 0 | 0 | 464 | ok | sidecar-root, sidecar-inner | 659a76cba5dd66eea9cf9cc9e1f1d7fba3e5665f641dd499d57c8d1bea27ba1e |  |
| `upgrades/neural_research_kits/vendor/K06_Question_Circuit/compile.js` | js | 5,426 | 130 | lf | utf-8 | 0 | 0 | 109 | ok | sidecar-root, sidecar-inner | c409bae5fd934373a7ec5ff6d6ed00fe401f2747d86af3c22cd87dae19f0a189 |  |
| `upgrades/neural_research_kits/vendor/K06_Question_Circuit/model.json` | json | 83,782 | 6734 | lf | utf-8 | 0 | 0 | 25 | ok | sidecar-root, sidecar-inner | 4c9f33c83bd7dcad097bfe9f8119bef100781fd7022626b07c30bbcd375eeed6 |  |
| `upgrades/neural_research_kits/vendor/K06_Question_Circuit/network.js` | js | 2,371 | 45 | lf | utf-8 | 0 | 0 | 101 | ok | sidecar-root, sidecar-inner | 66291c060eaaf3328e2ad5ee77f9b5f4f635122cf2a283881afe38b3bdbe32fc |  |
| `upgrades/neural_research_kits/vendor/K06_Question_Circuit/reader.js` | js | 5,015 | 104 | lf | utf-8 | 0 | 0 | 191 | ok | sidecar-root, sidecar-inner | 10189c621f6952544e0ca4214c60dba4deae80102c53ac9635c32cff5734c6b0 |  |
| `upgrades/neural_research_kits/vendor/K06_Question_Circuit/scenes.json` | json | 1,411 | 114 | lf | utf-8 | 0 | 0 | 13 | ok | sidecar-root, sidecar-inner | 0298e454494e6fc7ffa460fddb663d92dd2b8b9cd761763636f2145b6f235424 |  |
| `upgrades/neural_research_kits/vendor/K06_Question_Circuit/test-questions.json` | json | 40,889 | 2972 | lf | utf-8 | 0 | 0 | 73 | ok | sidecar-root, sidecar-inner | 8bd8f9ee3aba84f928ce0d09034a6df4797470b074a954f15a824662505b0111 |  |
| `upgrades/neural_research_kits/vendor/K07_Neural_Action/README.md` | md | 5,687 | 50 | lf | utf-8 | 0 | 0 | 431 | ok | sidecar-root, sidecar-inner | 7836fb9b3c5cfb1fc2fc851c1b93f976fcee08286d42518071b2dd0e030281a1 |  |
| `upgrades/neural_research_kits/vendor/K07_Neural_Action/action-model.json` | json | 8,095 | 857 | lf | utf-8 | 0 | 0 | 25 | ok | sidecar-root, sidecar-inner | e9812082ac21faa26a75137934154e9477e70750dfb3a13452689bc234d6a849 |  |
| `upgrades/neural_research_kits/vendor/K07_Neural_Action/actions.js` | js | 5,913 | 124 | lf | utf-8 | 0 | 0 | 185 | ok | sidecar-root, sidecar-inner | d11696688e09c76976ca0816e68bf3db0df63f9da7b6558b5f6e4aec700d8fab |  |
| `upgrades/neural_research_kits/vendor/K07_Neural_Action/examples.json` | json | 3,908 | 326 | lf | utf-8 | 0 | 0 | 44 | ok | sidecar-root, sidecar-inner | 50179dbd8f2c3ea8fee11fe8266aca25f588005aeff5434aab3ee19e794424f9 |  |
| `upgrades/neural_research_kits/vendor/K07_Neural_Action/teacher.js` | js | 2,388 | 54 | crlf | utf-8 | 0 | 0 | 127 | ok | sidecar-root, sidecar-inner | 62ab7293901db710b782793bd4f98aa22d1f496d92bb12bf4943c895951f684f |  |
| `upgrades/neural_research_kits/vendor/K08_Neural_Connection/README.md` | md | 6,173 | 49 | lf | utf-8 | 0 | 0 | 465 | ok | sidecar-root, sidecar-inner | 6d3d95a6844293fb6ee1d5e0833e47d6e313553ed5b19a3e43e08c786cca8d81 |  |
| `upgrades/neural_research_kits/vendor/K08_Neural_Connection/discover.js` | js | 5,043 | 116 | crlf | utf-8 | 0 | 0 | 115 | ok | sidecar-root, sidecar-inner | 31706d5747c827ac593ac9b4f5f7a2213a09b39b6f6c934c0402d505cfe585b3 |  |
| `upgrades/neural_research_kits/vendor/K08_Neural_Connection/graph.js` | js | 2,922 | 63 | lf | utf-8 | 0 | 0 | 165 | ok | sidecar-root, sidecar-inner | 2ce5525cdfa47775e2f20d1cc95babea6cf04cdf96e56246b5d5f79fed90ba7a |  |
| `upgrades/neural_research_kits/vendor/K08_Neural_Connection/model.json` | json | 5,352 | 463 | lf | utf-8 | 0 | 0 | 30 | ok | sidecar-root, sidecar-inner | 524ca681b1db3943a0374d75aa698063d2a504ea4d556ce7da9788d7e57e0891 |  |
| `upgrades/neural_research_kits/vendor/K08_Neural_Connection/scenes.js` | js | 1,476 | 26 | crlf | utf-8 | 0 | 0 | 128 | ok | sidecar-root, sidecar-inner | 613d8bd7063c50f12ab4d5af51143a1dc0dbbcceeee74fe54365dc82ebc8eb40 |  |
| `upgrades/neural_research_kits/vendor/K09_Memory_Growth/README.md` | md | 5,369 | 92 | lf | utf-8 | 0 | 0 | 408 | ok | sidecar-root, sidecar-inner | 9c2188a0a505f7f4532407e06a646b8f7346c88816a4fe80d98fd2cc83d5afe0 |  |
| `upgrades/neural_research_kits/vendor/K09_Memory_Growth/discover.js` | js | 5,043 | 116 | crlf | utf-8 | 0 | 0 | 115 | ok | sidecar-root, sidecar-inner | 31706d5747c827ac593ac9b4f5f7a2213a09b39b6f6c934c0402d505cfe585b3 |  |
| `upgrades/neural_research_kits/vendor/K09_Memory_Growth/graph.js` | js | 2,922 | 63 | lf | utf-8 | 0 | 0 | 165 | ok | sidecar-root, sidecar-inner | 2ce5525cdfa47775e2f20d1cc95babea6cf04cdf96e56246b5d5f79fed90ba7a |  |
| `upgrades/neural_research_kits/vendor/K09_Memory_Growth/model.json` | json | 9,490 | 815 | lf | utf-8 | 0 | 0 | 52 | ok | sidecar-root, sidecar-inner | cdbdb8d888011fd6ee306da8be9ffc197994ce1c3ade7bbaeae6ed17de146ef1 |  |
| `upgrades/neural_research_kits/vendor/K09_Memory_Growth/recurrent.js` | js | 5,040 | 104 | crlf | utf-8 | 0 | 0 | 124 | ok | sidecar-root, sidecar-inner | a1a24a1f297e78eb85ce99d87a7ee01cef20e75f7e226bd3f6f72e029488929c |  |
| `upgrades/neural_research_kits/vendor/K09_Memory_Growth/share.js` | js | 2,397 | 60 | lf | utf-8 | 0 | 0 | 112 | ok | sidecar-root, sidecar-inner | 002557e782912e9e844a7c32765c1e20f1345dedc2ef1f82e53d2521bcbda657 |  |
| `upgrades/neural_research_kits/vendor/K09_Memory_Growth/shared.json` | json | 5,889 | 590 | lf | utf-8 | 0 | 0 | 23 | ok | sidecar-root, sidecar-inner | 17d202a658d482422b0c5ea93941f3bf5548bbed527ac3c09ce9cadcf50db680 |  |
| `upgrades/neural_research_kits/vendor/K10_Neural_Variable/README.md` | md | 6,162 | 92 | lf | utf-8 | 0 | 0 | 586 | ok | sidecar-root, sidecar-inner | b2854d02204a27444f22944f146f3fc942bed20b947a6981a52f9dc9802bfadf |  |
| `upgrades/neural_research_kits/vendor/K10_Neural_Variable/clear.json` | json | 11,214 | 1136 | lf | utf-8 | 0 | 0 | 32 | ok | sidecar-root, sidecar-inner | 33b337fce57d146f2d1dbe7aae0502c2ee995cf50a2ded773bca7b3247932331 |  |
| `upgrades/neural_research_kits/vendor/K10_Neural_Variable/moved.json` | json | 8,999 | 911 | lf | utf-8 | 0 | 0 | 32 | ok | sidecar-root, sidecar-inner | 4eac70e0efb33e0e9e31a0cad37df6133fc3bf86acb75e7e29646aa9bb0c6f26 |  |
| `upgrades/neural_research_kits/vendor/K10_Neural_Variable/original.json` | json | 8,847 | 895 | lf | utf-8 | 0 | 0 | 32 | ok | sidecar-root, sidecar-inner | 63f7f5359f36ebbaba01e1c683abae0ae5b205796aa0bfd2d02952cad857fd6d |  |
| `upgrades/neural_research_kits/vendor/K10_Neural_Variable/pair.json` | json | 10,302 | 1043 | lf | utf-8 | 0 | 0 | 32 | ok | sidecar-root, sidecar-inner | 09b271c4eb51f497afdd4cb0f5e9e19bf070da3565cda01104c538eb8992ba2d |  |
| `upgrades/neural_research_kits/vendor/K10_Neural_Variable/rare.json` | json | 23,497 | 2388 | lf | utf-8 | 0 | 0 | 32 | ok | sidecar-root, sidecar-inner | 2dd7b7a490d52ab8c923fc83c8f89266d8103bca9f5f0f425050bb5b4cd40c5a |  |
| `upgrades/neural_research_kits/vendor/K10_Neural_Variable/runtime.js` | js | 1,626 | 33 | crlf | utf-8 | 0 | 0 | 131 | ok | sidecar-root, sidecar-inner | 4b738918fb87424b043a410f08cc6b16f6ffd77a5c4e75e6dd9f96e57f2a58e3 |  |
| `upgrades/neural_research_kits/vendor/K10_Neural_Variable/xor.json` | json | 11,432 | 1159 | lf | utf-8 | 0 | 0 | 32 | ok | sidecar-root, sidecar-inner | 17024f7d4e0d5fa28427edb18e3e5c8a066043734d1eb0b41107c1f96341c4be |  |
| `upgrades/neural_research_kits/vendor/K11_Active_Neural/README.md` | md | 5,683 | 80 | lf | utf-8 | 0 | 0 | 500 | ok | sidecar-root, sidecar-inner | c809a11bb2885aab4da1f94889afb26045af47c1427963791b5e8c8bed3ae034 |  |
| `upgrades/neural_research_kits/vendor/K11_Active_Neural/base-model.json` | json | 5,352 | 463 | lf | utf-8 | 0 | 0 | 30 | ok | sidecar-root, sidecar-inner | 524ca681b1db3943a0374d75aa698063d2a504ea4d556ce7da9788d7e57e0891 |  |
| `upgrades/neural_research_kits/vendor/K11_Active_Neural/expand.js` | js | 3,255 | 73 | crlf | utf-8 | 0 | 0 | 92 | ok | sidecar-root, sidecar-inner | a196cbee74349e83c65e117a68f1a9c291c83fd759a5552c276aae053129d18c |  |
| `upgrades/neural_research_kits/vendor/K11_Active_Neural/learner.js` | js | 4,934 | 109 | crlf | utf-8 | 0 | 0 | 137 | ok | sidecar-root, sidecar-inner | 42f878abb3945b4df7bf158e5b06778dbe53a1d8b2e85a41ef10be63056c3a68 |  |
| `upgrades/neural_research_kits/vendor/K11_Active_Neural/network.js` | js | 4,978 | 103 | lf | utf-8 | 0 | 0 | 132 | ok | sidecar-root, sidecar-inner | c39620de03f992c0b0d31edcfbe7ba61c98e53699d07534448fe8e25656bc9d1 |  |
| `upgrades/neural_research_kits/vendor/K11_Active_Neural/thrice.json` | json | 6,659 | 669 | lf | utf-8 | 0 | 0 | 32 | ok | sidecar-root, sidecar-inner | b409e0cdfeccf94070671fb4cad15d5e0d3b08228972ed09b1a53ee66e1f3abb |  |
| `upgrades/neural_research_kits/vendor/K11_Active_Neural/twice.json` | json | 5,961 | 597 | lf | utf-8 | 0 | 0 | 32 | ok | sidecar-root, sidecar-inner | 598866f1aab0ebf8b9868965e8908036a2c8e40039ad9a571930a6ebf78661c7 |  |
| `upgrades/neural_research_kits/vendor/K12_Ownership_Neural/README.md` | md | 6,209 | 77 | lf | utf-8 | 0 | 0 | 567 | ok | sidecar-root, sidecar-inner | 8ea4e201a82baf93ab974e1b78136808c6c77ad584764a82f9da1174b89f539c |  |
| `upgrades/neural_research_kits/vendor/K12_Ownership_Neural/claim.json` | json | 149,231 | 9798 | lf | utf-8 | 0 | 0 | 27 | ok | sidecar-root, sidecar-inner | 370d11c1951ad9397dad86f83e6b35930eddc07222b9c4b67b99f9494c6e642a |  |
| `upgrades/neural_research_kits/vendor/K12_Ownership_Neural/model.json` | json | 146,875 | 9641 | lf | utf-8 | 0 | 0 | 27 | ok | sidecar-root, sidecar-inner | 445bb2080f249803fc73d0bdb99ebc531e40e7d69c9f0714788038712e147eb6 |  |
| `upgrades/neural_research_kits/vendor/K12_Ownership_Neural/runtime.js` | js | 4,859 | 98 | crlf | utf-8 | 0 | 0 | 144 | ok | sidecar-root, sidecar-inner | 2017d66ae3a56eed0e1e5e279aad6607550a9785ab7422953f9b8af1719259a3 |  |
| `upgrades/neural_research_kits/vendor/vendor_manifest.json` | json | 19,435 | 482 | lf | utf-8 | 0 | 0 | 115 | ok | sidecar-root, sidecar-inner | 031c4067075ec7464202c1eb6b6bb892cb20ad9fb7b3abd71b55bb01305d3ad9 |  |
| `validation/phase_0.json` | json | 3,200 | 74 | lf | utf-8 | 0 | 0 | 535 | ok | original | 44033cd7f9aa4c3cb252aba785f162c2a4f6ac20cbf21899428cb7992111622f |  |
| `validation/phase_0_report.md` | md | 2,227 | 55 | lf | utf-8 | 0 | 0 | 525 | ok | original | 88e8d4de8078d4b55561b6841e8270397268f814d49d2a19b6a37fe930091e2f |  |
| `validation/phase_1.json` | json | 2,837 | 68 | lf | utf-8 | 0 | 0 | 295 | ok | original | 1c83e07aa76ae0104d0f6a6a0b3aa2ca4cadd3f3f8dc74d298f50b32cb28b7ba |  |
| `validation/phase_1_report.md` | md | 2,034 | 55 | lf | utf-8 | 0 | 0 | 285 | ok | original | 9a3f481d779aef73fe213e0fe7fbf414cf8b89b53b313c57ee273df7ac145225 |  |
| `validation/phase_2.json` | json | 2,776 | 68 | lf | utf-8 | 0 | 0 | 295 | ok | original | d8ed9a7c444f49b176a186977df5d5a4b25eef05bbb00c87de4a8ff5ddc6e5f9 |  |
| `validation/phase_2_report.md` | md | 2,037 | 55 | lf | utf-8 | 0 | 0 | 285 | ok | original | 128fba2f2bb6f00e1b56072ba1a05b1a65ebd681da34d5dddf7598f19bade4c7 |  |
| `validation/phase_3.json` | json | 2,646 | 68 | lf | utf-8 | 0 | 0 | 295 | ok | original | 595d412b40eb536b5b4d1d3d82444c61de8296a51d969fc8a47fda498dd2d942 |  |
| `validation/phase_3_report.md` | md | 1,991 | 55 | lf | utf-8 | 0 | 0 | 285 | ok | original | d2daaa7ba5b26d147ae218bef5fca58783faa1e918f2be40a471ddd69a71adef |  |
| `validation/phase_4.json` | json | 3,081 | 68 | lf | utf-8 | 0 | 0 | 535 | ok | original | fd73eef539a163a1747c725dcaceea131183152119f544ecd35026c67301d907 |  |
| `validation/phase_4_report.md` | md | 2,226 | 55 | lf | utf-8 | 0 | 0 | 525 | ok | original | 3bd7ff5f08f1d3cacec5a7bb5fcd9765fe6a27e67039552d2b815288a863dae4 |  |
| `validation/phase_5.json` | json | 2,480 | 70 | lf | utf-8 | 0 | 0 | 156 | ok | original | f527bc87ccb4ec8876156e26bf3288855bc7d2ebf86f2871bc1d27f2c7185d8b |  |
| `validation/phase_5_report.md` | md | 1,876 | 55 | lf | utf-8 | 0 | 0 | 186 | ok | original | a069c22f39bdc006f558a058abf305e1120c575d02d19e25542f4e87e3dd2c73 |  |
| `validation/replay.json` | json | 817 | 30 | lf | utf-8 | 0 | 0 | 113 | ok | original | 5180358fc6bfa49de69528f8a16bce78a474ce687ad8a8677de10a7f6e665d27 |  |
| `validation/replay_baseline.json` | json | 4,153 | 98 | lf | utf-8 | 0 | 0 | 194 | ok | original | 8025de79ad935ab321063062e1abcda513761cdb5b8a5ee31bdf6747d6b54314 |  |
| `verification/replay/run1/digest.json` | json | 274 | 9 | lf | utf-8 | 0 | 0 | 88 | ok | original | caf59168d1d988e9a43e0ee4b48a445b98eec8b8450bcd82808d0d7fa07ab640 |  |
| `verification/replay/run2/digest.json` | json | 274 | 9 | lf | utf-8 | 0 | 0 | 88 | ok | original | 4af5fe782e7dc7d6af65135ea31f70ccd072944f07790195f2541a2940464a4b |  |
| `verification/replay/run3/digest.json` | json | 274 | 9 | lf | utf-8 | 0 | 0 | 88 | ok | original | e0c9c813d9161e907af0aef077ad1932db7e37642dbba85a1ab95bbe9f7b20fc |  |
