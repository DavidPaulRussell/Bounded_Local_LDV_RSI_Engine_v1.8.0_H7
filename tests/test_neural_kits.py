"""Repository integration tests for the additive neural research-kit layer."""
from __future__ import annotations

import ast
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from neural_research_kits import (  # noqa: E402
    AUDIT_SCHEMA,
    BUILD_NAME,
    CompiledAffineLaw,
    EXPECTED_KIT_IDS,
    GenericAffineLaw,
    HARDENING_REVISION,
    PACKAGE_VERSION,
    RELEASE_LINE,
    __release__,
    __version__,
    apply_all,
    audit_repository,
    boundary_vectors,
    build_context,
    build_profile,
    check_evidence_consistency,
    fixture_vectors,
    integration_matrix,
    load_stored_application,
    node_executable,
    render_location_audit_markdown,
    sha256_file,
    stable_digest,
    verify_integration_manifest,
    verify_original_manifest,
    verify_sha_manifest,
    verify_vendor,
)
from neural_research_kits.audit import (  # noqa: E402
    _scan_js_security,
    _scan_python_security,
    _strip_js_comments_and_strings,
)


def _node_available():
    return bool(os.environ.get("NEURAL_KITS_NODE") or shutil.which("node"))


def _yaml_available():
    try:
        import yaml  # noqa: F401
        return True
    except Exception:
        return False


def _skip_without_node():
    if not _node_available():
        pytest.skip("Node.js 18+ / NEURAL_KITS_NODE not available; kit adapter tests skipped")


def _copy_repo(tmp_path, name):
    dest = tmp_path / name
    shutil.copytree(
        ROOT, dest,
        ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache",
                                      ".mypy_cache", ".ruff_cache"),
    )
    return dest


@pytest.fixture(scope="module")
def stored_app():
    return load_stored_application(ROOT)


@pytest.fixture(scope="module")
def first_apply():
    _skip_without_node()
    return apply_all(ROOT)


@pytest.fixture(scope="module")
def audit_report():
    return audit_repository(ROOT, check_js=True)


def test_vendor_manifest_integrity():
    info = verify_vendor(ROOT)
    assert info["ok"], info
    assert info["kit_count"] == 12
    assert info["file_count"] == 59
    assert info["files_verified"] == 59
    assert info["mismatches"] == []


def test_original_manifest_unchanged():
    info = verify_original_manifest(ROOT)
    assert info["ok"], info
    assert info["entries"] > 0
    assert info["files_checked"] > 0
    assert info["files_checked"] + len(info["ephemeral_skipped"]) == info["entries"]


def test_sidecar_evidence_consistency(stored_app):
    info = check_evidence_consistency(ROOT)
    assert info["ok"], info
    assert info["kits_passed"] == 12
    assert info["stored_application_digest"] == stable_digest(stored_app)
    assert stored_app["kit_count"] == 12
    assert stored_app["kits_passed"] == 12
    assert stored_app["kits_failed"] == 0
    assert stored_app["kit_ids"] == EXPECTED_KIT_IDS
    assert info["sidecar_manifests"]["sidecar_inner"]["ok"] is True
    assert info["sidecar_manifests"]["sidecar_root"]["ok"] is True


def test_affine_compiled_and_memoized_parity():
    generic = GenericAffineLaw()
    compiled = CompiledAffineLaw(max_cache=4096)
    assert generic.to_bytes() == compiled.to_bytes()
    assert generic.sha() == compiled.sha()
    assert len(compiled.sha()) == 32

    vecs, expected, source = fixture_vectors(ROOT)
    assert len(vecs) == 20
    if source == "build_fixture_affine_records":
        assert len(expected) == 20

    for v, exp in zip(vecs, expected):
        x, u = (v[0], v[1]), v[2]
        base = generic.evaluate(x, u)
        got = compiled.evaluate(x, u)
        assert got == base
        if source == "build_fixture_affine_records":
            assert got[0] == exp

    # Boundary and deterministic pseudo-random parity checks beyond fixtures.
    extra = [((v[0], v[1]), v[2]) for v in boundary_vectors()]
    state = int.from_bytes((ROOT.name + "|affine|" + source).encode("utf-8"), "little") & ((1 << 64) - 1)
    for _ in range(200):
        vals = []
        for _j in range(3):
            state = (state * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
            vals.append((state >> 32) - (1 << 31))
        extra.append(((vals[0], vals[1]), vals[2]))
    for x, u in extra:
        assert compiled.evaluate(x, u) == generic.evaluate(x, u)

    # Memo cache behavior and uncached path.
    compiled.clear_cache()
    x, u = (vecs[0][0], vecs[0][1]), vecs[0][2]
    a = compiled.evaluate(x, u)
    b = compiled.evaluate(x, u)
    assert a == b
    ci = compiled.cache_info()
    assert ci["size"] == 1 and ci["hits"] == 1 and ci["misses"] == 1
    assert compiled.evaluate_uncached(x, u) == a

    # Fixture law digest parity with the reference law bytes when present.
    first = json.loads((ROOT / "fixtures" / "expected.jsonl").read_text(encoding="utf-8").splitlines()[0])
    if "law_sha256" in first:
        assert compiled.sha_hex() == first["law_sha256"]


def test_affine_hardening_and_strict_validation():
    bad_terms = [
        [(0, 0, 1.5)],
        [(0, 0, True)],
        [(2, 0, 1)],
        [(0, 3, 1)],
        [(0, 0, 2**31)],
        [("0", 0, 1)],
        "not-a-term-list",
    ]
    for terms in bad_terms:
        with pytest.raises(ValueError):
            GenericAffineLaw(terms)
    for bad_cache in (-1, 1.5, True, "10"):
        with pytest.raises(ValueError):
            CompiledAffineLaw(max_cache=bad_cache)
    with pytest.raises(ValueError):
        stable_digest({"x": float("nan")})
    with pytest.raises(ValueError):
        GenericAffineLaw().evaluate((1,), 0)

    # H6: strict integer and exact 2-element validation on evaluate/evaluate_uncached.
    for law in (GenericAffineLaw(), CompiledAffineLaw()):
        for bad_x, bad_u in (
            ((1, 2, 3), 0),
            ((True, 0), 0),
            ((0, 1.5), 0),
            ((0, 1), False),
            ((0, 1), "0"),
        ):
            with pytest.raises(ValueError):
                law.evaluate(bad_x, bad_u)
    with pytest.raises(ValueError):
        CompiledAffineLaw().evaluate_uncached((1, False), 0)

    terms = [(0, 0, 1), (1, 1, 1)]
    generic = GenericAffineLaw(terms)
    bounded = CompiledAffineLaw(terms=terms, max_cache=2)
    for v in [(1, 2, 3), (4, 5, 6), (7, 8, 9), (1, 2, 3)]:
        x, u = (v[0], v[1]), v[2]
        assert bounded.evaluate(x, u) == generic.evaluate(x, u)
    assert bounded.cache_info()["size"] <= 2
    assert PACKAGE_VERSION == __version__ == "1.8.0"
    assert RELEASE_LINE == __release__ == "v1.8.0-neural-kits-hardened"
    assert HARDENING_REVISION == "H7"
    assert AUDIT_SCHEMA == "neural-kit-audit/v8"
    assert BUILD_NAME == "B18_Bounded_Local_LDV_RSI_Engine"


def test_manifest_parser_rejects_tamper():
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        target = base / "a.txt"
        target.write_text("hello\n", encoding="utf-8")
        h = sha256_file(target)

        good = base / "good.sha256"
        good.write_text(f"{h}  a.txt\n", encoding="utf-8")
        assert verify_sha_manifest(good, base)["ok"] is True

        dup = base / "dup.sha256"
        dup.write_text(f"{h}  a.txt\n{h}  a.txt\n", encoding="utf-8")
        assert verify_sha_manifest(dup, base)["ok"] is False

        malformed = base / "malformed.sha256"
        malformed.write_text("not-a-hash  a.txt\n", encoding="utf-8")
        assert verify_sha_manifest(malformed, base)["ok"] is False

        traversal = base / "traversal.sha256"
        traversal.write_text(f"{h}  ../outside.txt\n", encoding="utf-8")
        assert verify_sha_manifest(traversal, base)["ok"] is False

        wrong = base / "wrong.sha256"
        wrong.write_text(f"{'0' * 64}  a.txt\n", encoding="utf-8")
        assert verify_sha_manifest(wrong, base)["ok"] is False

        missing = base / "missing.sha256"
        missing.write_text(f"{h}  absent.txt\n", encoding="utf-8")
        assert verify_sha_manifest(missing, base)["ok"] is False


def test_manifest_strictness_h3():
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        target = base / "a.txt"
        target.write_text("hello\n", encoding="utf-8")
        h = sha256_file(target)

        blank = base / "blank.sha256"
        blank.write_text(f"{h}  a.txt\n\n", encoding="utf-8")
        assert verify_sha_manifest(blank, base)["ok"] is False

        casefold_dup = base / "casefold.sha256"
        casefold_dup.write_text(f"{h}  a.txt\n{h}  A.txt\n", encoding="utf-8")
        assert verify_sha_manifest(casefold_dup, base)["ok"] is False

        trailing_dot = base / "trailing_dot.sha256"
        trailing_dot.write_text(f"{h}  sub./a.txt\n", encoding="utf-8")
        assert verify_sha_manifest(trailing_dot, base)["ok"] is False

        control = base / "control.sha256"
        control.write_text(f"{h}  a\x01.txt\n", encoding="utf-8")
        assert verify_sha_manifest(control, base)["ok"] is False


def test_manifest_ephemeral_pycache_opt_in_h6():
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        target = base / "a.txt"
        target.write_text("hello\n", encoding="utf-8")
        h = sha256_file(target)

        manifest = base / "sums.txt"
        manifest.write_text(
            f"{h}  a.txt\n{'0' * 64}  pkg/__pycache__/mod.cpython-315.pyc\n",
            encoding="utf-8",
        )
        # Default strict mode MUST reject missing pycache entries.
        strict_res = verify_sha_manifest(manifest, base)
        assert strict_res["ok"] is False

        # Opt-in mode skips absent __pycache__/*.py[co] and records them.
        opt_res = verify_sha_manifest(manifest, base, ignore_missing_pycache=True)
        assert opt_res["ok"] is True
        assert opt_res["files_checked"] == 1
        assert opt_res["ephemeral_skipped"] == ["pkg/__pycache__/mod.cpython-315.pyc"]

        # If a .pyc file IS present with a wrong hash, opt-in mode MUST still fail.
        pyc = base / "pkg" / "__pycache__" / "mod.cpython-315.pyc"
        pyc.parent.mkdir(parents=True)
        pyc.write_bytes(b"tampered")
        tampered_res = verify_sha_manifest(manifest, base, ignore_missing_pycache=True)
        assert tampered_res["ok"] is False

        # Missing non-pycache files MUST still fail even with opt-in enabled.
        missing_real = base / "sums_missing.txt"
        missing_real.write_text(f"{h}  a.txt\n{h}  real_missing.py\n", encoding="utf-8")
        assert verify_sha_manifest(missing_real, base, ignore_missing_pycache=True)["ok"] is False


def test_bindings_and_context():
    profile = build_profile(ROOT)
    assert profile["folder"] == ROOT.name
    assert profile["fixture_records"] > 0
    assert len(profile["fixture_digest_sha256"]) == 64
    assert profile["package_version"] == PACKAGE_VERSION
    assert profile["release_line"] == RELEASE_LINE
    assert profile["hardening_revision"] == HARDENING_REVISION
    assert profile["build_name"] == BUILD_NAME
    assert profile["audit_schema"] == AUDIT_SCHEMA
    assert profile["original_manifest_untouched"] is True

    matrix = integration_matrix(ROOT)
    assert matrix["build"] == BUILD_NAME
    assert matrix["package_version"] == PACKAGE_VERSION
    assert len(matrix["kits"]) == 12
    assert [r["kit_id"] for r in matrix["kits"]] == EXPECTED_KIT_IDS
    for row in matrix["kits"]:
        assert row["status"] == "PASS"
        assert row["checks_passed"] >= 1
        assert (ROOT / row["integrated_module"]).is_dir()
        assert (ROOT / row["evidence"]).is_file()
    affine = matrix["affine_evaluator"]
    assert affine["module"] == "neural_research_kits.affine"
    assert (ROOT / affine["evidence"]).is_file()

    ctx = build_context(ROOT)
    assert ctx["profile"]["folder"] == ROOT.name
    assert ctx["sidecar"]["kits_passed"] == 12
    assert ctx["sidecar"]["affine_parity_vectors"] == 20
    assert ctx["package_version"] == PACKAGE_VERSION
    assert ctx["audit_schema"] == AUDIT_SCHEMA
    assert ctx["build_name"] == BUILD_NAME


def test_static_audit_clean(audit_report):
    report = audit_report
    assert report["ok"], report["issues"][:5]
    assert report["schema"] == AUDIT_SCHEMA
    assert report["package_version"] == PACKAGE_VERSION
    assert report["issue_count"] == 0
    assert report["counts"]["json"] > 0
    assert report["counts"]["jsonl"] > 0
    assert report["counts"]["py"] > 0
    assert report["counts"]["js"] > 0
    if _node_available():
        assert report["counts"]["js_checked"] == report["counts"]["js"]
    else:
        assert report["counts"]["js_checked"] == 0
        assert any("Node unavailable" in w["detail"] for w in report["warnings"])
    assert report["counts"]["yml"] >= 1
    if _yaml_available():
        assert report["counts"]["yaml_checked"] == report["counts"]["yml"]
    else:
        assert report["counts"]["yaml_checked"] == 0
    assert report["counts"]["manifests"] >= 4
    assert report["counts"]["lines_total"] > 0
    assert report["counts"]["files_hashed"] == report["counts"]["files_scanned"]
    assert report["counts"]["files_unaccounted"] == 0
    assert report["security"]["findings"] == 0
    assert report["checks"]["accounting_ok"] is True
    assert report["checks"]["version_consistency_ok"] is True
    assert report["checks"]["integration_manifest_ok"] is True
    assert report["checks"]["audit_artifacts_ok"] is True
    assert report["counts"]["py_compiled"] == report["counts"]["py"]
    assert report["checks"]["py_compile_checked"] == report["counts"]["py"]
    assert report["checks"]["vendor_ok"] is True
    assert report["checks"]["evidence_ok"] is True
    assert report["checks"]["original_manifest_ok"] is True


def test_location_audit_artifacts():
    md_path = ROOT / "HARDENED_LOCATION_AUDIT.md"
    json_path = ROOT / "hardened_location_audit.json"
    assert md_path.is_file() and json_path.is_file()
    raw = json_path.read_text(encoding="utf-8")
    report = json.loads(raw)
    assert report["schema"] == AUDIT_SCHEMA
    assert report["hash_algorithm"] == "sha256"
    assert report["build"] == BUILD_NAME
    assert report["package_version"] == PACKAGE_VERSION
    assert report["release_line"] == RELEASE_LINE
    assert report["hardening_revision"] == HARDENING_REVISION
    assert report["ok"] is True and report["issue_count"] == 0
    assert report["checks"]["audit_artifacts_ok"] is True
    assert report["generated_artifacts_excluded"] == ["HARDENED_LOCATION_AUDIT.md", "hardened_location_audit.json"]
    assert report["counts"]["lines_total"] > 0
    assert isinstance(report.get("files"), list) and len(report["files"]) == report["file_count"]
    assert all(f["path"] not in report["generated_artifacts_excluded"] for f in report["files"])
    assert any(f["kind"] == "py" and f["lines"] and f["lines"] > 0 for f in report["files"])
    # Every audited file record must carry a matching byte count and SHA-256 digest.
    for f in report["files"]:
        target = ROOT / f["path"]
        assert target.is_file(), f["path"]
        assert target.stat().st_size == f["bytes"], f["path"]
        assert len(f["sha256"]) == 64, f["path"]
        assert sha256_file(target) == f["sha256"], f["path"]
    total_lines = sum(f.get("lines") or 0 for f in report["files"])
    assert total_lines == report["counts"]["lines_total"]
    md = md_path.read_text(encoding="utf-8")
    assert "Line-by-line file audit" in md and "SHA-256" in md
    assert md == render_location_audit_markdown(report)
    # Integration manifest still verifies after audit report generation.
    manifest = verify_sha_manifest(ROOT / "SHA256SUMS_REPO_INTEGRATION.txt", ROOT)
    assert manifest["ok"], manifest


def test_audit_file_accounting_h4():
    report = json.loads((ROOT / "hardened_location_audit.json").read_text(encoding="utf-8"))
    acct = report["file_accounting"]
    assert acct["unaccounted"] == 0 and acct["unaccounted_files"] == []
    assert acct["accounted"] == report["file_count"]
    assert report["counts"]["files_accounted"] == report["file_count"]
    assert report["counts"]["files_unaccounted"] == 0
    assert report["checks"]["accounting_ok"] is True
    coverage = acct["coverage_by_manifest"]
    for manifest_rel in (
        "SHA256SUMS.txt",
        "SHA256SUMS_NEURAL_UPGRADE.txt",
        "SHA256SUMS_REPO_INTEGRATION.txt",
        "upgrades/neural_research_kits/SHA256SUMS_UPGRADE.txt",
    ):
        assert manifest_rel in coverage and coverage[manifest_rel] > 0, manifest_rel
    files = report["files"]
    assert all(f.get("accounted_by") for f in files)
    by_path = {f["path"]: f["accounted_by"] for f in files}
    assert any("SHA256SUMS.txt" in tags for tags in by_path.values())
    assert any("SHA256SUMS_NEURAL_UPGRADE.txt" in tags for tags in by_path.values())
    assert any("SHA256SUMS_REPO_INTEGRATION.txt" in tags for tags in by_path.values())
    assert any("upgrades/neural_research_kits/SHA256SUMS_UPGRADE.txt" in tags
               for tags in by_path.values())
    assert any(path.startswith("neural_research_kits/") and
               "SHA256SUMS_REPO_INTEGRATION.txt" in tags
               for path, tags in by_path.items())
    assert "NEURAL_UPGRADE.md" in by_path and \
        "SHA256SUMS_NEURAL_UPGRADE.txt" in by_path["NEURAL_UPGRADE.md"]
    # Every checksum manifest path list is exposed for audit/accounting reuse.
    parsed = verify_sha_manifest(ROOT / "SHA256SUMS_REPO_INTEGRATION.txt", ROOT)
    assert parsed["ok"] and len(parsed["paths"]) == parsed["entries"] == 18
    assert ".gitattributes" in parsed["paths"]


def test_node_adapter_all_kits_pass(first_apply, stored_app):
    app = first_apply
    assert app["build"] == BUILD_NAME
    assert app["kit_count"] == 12
    assert app["kits_passed"] == 12
    assert app["kits_failed"] == 0
    assert app["kit_ids"] == EXPECTED_KIT_IDS
    assert all(k["status"] == "PASS" for k in app["kits"])
    assert app["vendor_files_verified"] == 59
    # Fresh adapter run must match the stored deterministic sidecar output.
    assert stable_digest(app) == stable_digest(stored_app)


def test_node_adapter_deterministic(first_apply):
    _skip_without_node()
    second = apply_all(ROOT)
    assert stable_digest(second) == stable_digest(first_apply)


def test_audit_h5_security_and_content(audit_report):
    report = audit_report
    assert "security" in report
    assert "duplicate_content" in report
    assert report["security"]["findings"] >= 0
    assert isinstance(report["security"]["long_lines"], int)
    assert isinstance(report["security"]["mixed_line_ending_files"], int)
    assert report["duplicate_content"]["groups"] >= 0
    assert report["duplicate_content"]["files"] >= 0
    assert report["counts"]["empty_files"] == 0
    assert report["counts"]["long_lines"] >= 0
    assert report["counts"]["mixed_line_ending_files"] >= 0
    assert report["counts"]["markdown_all_links_checked"] >= 0
    assert report["checks"]["empty_files_ok"] is True
    assert report["counts"]["files_accounted"] == report["file_count"]
    # Per-file records carry accounted_by and line-ending info.
    raw = json.loads((ROOT / "hardened_location_audit.json").read_text(encoding="utf-8"))
    assert raw["schema"] == AUDIT_SCHEMA
    for f in raw["files"]:
        assert "accounted_by" in f
        assert "sha256" in f and len(f["sha256"]) == 64


def test_ast_security_scanner_precision_h6():
    # Integration package itself must have zero AST security findings (including zero exec()).
    for py_path in sorted((ROOT / "neural_research_kits").glob("*.py")):
        tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
        assert _scan_python_security(tree) == [], f"Unexpected security finding in {py_path.name}"

    # Scanner must still catch real dangerous calls.
    bad_src = (
        "import os, subprocess, yaml, pickle\n"
        "eval('1+1')\n"
        "exec('x=1')\n"
        "os.system('echo hi')\n"
        "subprocess.run('ls', shell=True)\n"
        "yaml.load('a: 1')\n"
        "pickle.loads(b'')\n"
    )
    findings = _scan_python_security(ast.parse(bad_src))
    assert len(findings) == 6, findings

    # Safe calls and string literals must not trigger false positives.
    safe_src = (
        "import subprocess, yaml\n"
        "MSG = 'eval( exec( shell=True'\n"
        "subprocess.run(['echo', 'ok'], shell=False)\n"
        "yaml.load('a: 1', Loader=yaml.SafeLoader)\n"
    )
    assert _scan_python_security(ast.parse(safe_src)) == []


def test_version_consistency_h7(audit_report):
    assert audit_report["checks"]["version_consistency_ok"] is True
    release_forms = (RELEASE_LINE, RELEASE_LINE.lstrip("v"))
    for rel in (
        "CHANGELOG.md",
        "README_RELEASE.md",
        "NOTICE",
        "COPYRIGHT",
        "neural_research_kits/README.md",
        "neural_research_kits/PROVENANCE.md",
        "neural_research_kits/INTEGRATION_MATRIX.md",
    ):
        text = (ROOT / rel).read_text(encoding="utf-8")
        assert PACKAGE_VERSION in text, rel
        assert HARDENING_REVISION in text, rel
        assert any(form in text for form in release_forms), rel


def test_license_copyright_notice_and_readme_h6():
    for fname in ("LICENSE", "COPYRIGHT", "NOTICE", "README_RELEASE.md"):
        assert (ROOT / fname).is_file(), fname
    lic = (ROOT / "LICENSE").read_text(encoding="utf-8")
    assert "GNU GENERAL PUBLIC LICENSE" in lic and "Version 3" in lic
    for fname in ("COPYRIGHT", "NOTICE", "README_RELEASE.md"):
        text = (ROOT / fname).read_text(encoding="utf-8")
        assert "Copyright (C) 2026 RUSSELL PHILIP SMITHSON" in text, fname
        assert "GNU General Public License" in text, fname


def test_security_scanner_alias_and_js_hardening_h7():
    extra_bad = (
        "import os as o, subprocess as sp\n"
        "from pickle import loads as load_pickle\n"
        "from os import system as sysc\n"
        "from builtins import eval as ev\n"
        "o.popen('x')\n"
        "sp.run(['x'], shell=1)\n"
        "load_pickle(b'')\n"
        "sysc('x')\n"
        "yaml.unsafe_load('a: 1')\n"
        "ev('1+1')\n"
    )
    findings = _scan_python_security(ast.parse(extra_bad))
    assert len(findings) == 6, findings
    joined = "\n".join(findings)
    for needle in ("os.popen()", "subprocess.run(shell=True)", "pickle.loads()",
                   "os.system()", "yaml.unsafe_load()", "use of eval()"):
        assert needle in joined, (needle, findings)
    safe_src = (
        "import yaml\n"
        "yaml.load('a: 1', yaml.SafeLoader)\n"
        "yaml.load('a: 1', Loader=yaml.SafeLoader)\n"
    )
    assert _scan_python_security(ast.parse(safe_src)) == []

    safe_js = (
        'const a = "eval( innerHTML new Function(";\n'
        "// eval( document.write( innerHTML\n"
        "/* new Function( outerHTML\n   eval( */\n"
        "const b = 1;\n"
    )
    stripped = _strip_js_comments_and_strings(safe_js)
    assert "eval(" not in stripped and "innerHTML" not in stripped
    assert "new Function(" not in stripped and "document.write(" not in stripped
    assert _scan_js_security(safe_js) == []
    danger_js = "const a = 1; eval('x'); document.body.innerHTML = 'y';"
    danger = _scan_js_security(danger_js)
    assert len(danger) == 2, danger


def test_manifest_trailing_whitespace_rejected_h7():
    with tempfile.TemporaryDirectory() as td:
        base = Path(td)
        target = base / "a.txt"
        target.write_text("hello\n", encoding="utf-8")
        h = sha256_file(target)
        good = base / "good.sha256"
        good.write_text(f"{h}  a.txt\n", encoding="utf-8")
        assert verify_sha_manifest(good, base)["ok"] is True
        trailing_space = base / "trailing_space.sha256"
        trailing_space.write_text(f"{h}  a.txt \n", encoding="utf-8")
        assert verify_sha_manifest(trailing_space, base)["ok"] is False
        trailing_tab = base / "trailing_tab.sha256"
        trailing_tab.write_text(f"{h}  a.txt\t\n", encoding="utf-8")
        assert verify_sha_manifest(trailing_tab, base)["ok"] is False


def test_verify_integration_manifest_h7(tmp_path):
    info = verify_integration_manifest(ROOT)
    assert info["ok"], info["problems"]
    assert info["entries"] == info["files_checked"] == 18
    assert ".gitattributes" in info["paths"]

    copy = _copy_repo(tmp_path, "MissingEntry")
    manifest = copy / "SHA256SUMS_REPO_INTEGRATION.txt"
    lines = [ln for ln in manifest.read_text(encoding="utf-8").splitlines(keepends=True)
             if not ln.rstrip().endswith(".gitattributes")]
    manifest.write_text("".join(lines), encoding="utf-8", newline="\n")
    bad = verify_integration_manifest(copy)
    assert bad["ok"] is False
    assert bad["missing"] == [".gitattributes"]

    copy2 = _copy_repo(tmp_path, "Tampered")
    runner = copy2 / "neural_research_kits" / "runner.py"
    runner.write_text(runner.read_text(encoding="utf-8") + "\n# tampered\n",
                      encoding="utf-8", newline="\n")
    tampered = verify_integration_manifest(copy2)
    assert tampered["ok"] is False
    assert tampered["problems"]


def test_repacked_checkout_build_identity_h7(tmp_path):
    copy = _copy_repo(tmp_path, "Bounded_Local_LDV_RSI_Engine_v1.8.0_H7")
    assert copy.name != BUILD_NAME
    orig = verify_original_manifest(copy)
    assert orig["ok"], orig["problems"]
    evidence = check_evidence_consistency(copy)
    assert evidence["ok"], evidence["problems"]
    assert evidence["build_name"] == BUILD_NAME
    audit = audit_repository(copy, check_js=False)
    assert audit["ok"], audit["issues"][:5]
    if _node_available():
        app = apply_all(copy)
        stored = load_stored_application(ROOT)
        assert app["build"] == BUILD_NAME
        assert stable_digest(app) == stable_digest(stored)


def test_stale_or_missing_audit_artifacts_detected_h7(tmp_path):
    copy = _copy_repo(tmp_path, "StaleArtifact")
    changelog = copy / "CHANGELOG.md"
    changelog.write_text(changelog.read_text(encoding="utf-8") + "\nstale\n",
                         encoding="utf-8", newline="\n")
    report = audit_repository(copy, check_js=False)
    assert report["ok"] is False
    assert any(i["check"] == "audit_artifact" for i in report["issues"])
    assert any(i["check"] == "integration_manifest" for i in report["issues"])

    copy2 = _copy_repo(tmp_path, "MissingArtifact")
    (copy2 / "HARDENED_LOCATION_AUDIT.md").unlink()
    report2 = audit_repository(copy2, check_js=False)
    assert report2["ok"] is False
    assert any(i["check"] == "audit_artifact" and "HARDENED_LOCATION_AUDIT.md" in i["path"]
               for i in report2["issues"])


def test_empty_stored_application_rejected_h7(tmp_path):
    copy = _copy_repo(tmp_path, "EmptyApp")
    (copy / "upgrades" / "neural_research_kits" / "kit_application.json").write_text(
        "{}\n", encoding="utf-8", newline="\n")
    info = check_evidence_consistency(copy)
    assert info["ok"] is False
    assert any("stored kit_application" in p for p in info["problems"]), info["problems"]


def test_vendor_rejects_unlisted_and_symlink_files_h7(tmp_path):
    copy = _copy_repo(tmp_path, "VendorUnlisted")
    vendor = copy / "upgrades" / "neural_research_kits" / "vendor"
    (vendor / "unlisted.txt").write_text("x\n", encoding="utf-8")
    info = verify_vendor(copy)
    assert info["ok"] is False
    assert any("unlisted" in m["reason"] for m in info["mismatches"]), info["mismatches"]

    copy2 = _copy_repo(tmp_path, "VendorSymlink")
    vendor2 = copy2 / "upgrades" / "neural_research_kits" / "vendor"
    link = vendor2 / "evil-link.txt"
    try:
        os.symlink(copy2 / "config.json", link)
    except (OSError, NotImplementedError):
        return
    info2 = verify_vendor(copy2)
    assert info2["ok"] is False
    assert any("symlink" in m["reason"] for m in info2["mismatches"]), info2["mismatches"]


def test_node_executable_rejects_missing_path_h7():
    with pytest.raises(RuntimeError):
        node_executable("definitely-not-a-real-node-executable-xyz")


def test_audit_reproducible_without_generated_artifacts_h7():
    stored = json.loads((ROOT / "hardened_location_audit.json").read_text(encoding="utf-8"))
    fresh = audit_repository(ROOT, check_js=False, include_files=True)
    assert fresh["ok"], fresh["issues"][:5]
    assert fresh["schema"] == AUDIT_SCHEMA
    assert fresh["generated_artifacts_excluded"] == ["HARDENED_LOCATION_AUDIT.md", "hardened_location_audit.json"]
    assert fresh["file_count"] == stored["file_count"]
    stored_map = {f["path"]: (f["bytes"], f["sha256"]) for f in stored["files"]}
    fresh_map = {f["path"]: (f["bytes"], f["sha256"]) for f in fresh["files"]}
    assert fresh_map == stored_map
    assert not any(p in fresh_map for p in fresh["generated_artifacts_excluded"])
