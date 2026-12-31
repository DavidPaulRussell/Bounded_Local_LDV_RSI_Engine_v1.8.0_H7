"""End-to-end static audit for a repository-integrated build location.

Hardened revision H7 / 1.8.0 (`neural-kit-audit/v8`) builds on H1-H6 with:
- Generated audit artifacts excluded from the self-scan (no self-referential
  digests) plus a stored-artifact freshness/integrity check
- Import-alias-aware AST Python security scanning (`eval`, `exec`,
  `__import__`, `os.system`/`popen`/`exec*`, unsafe `pickle`/`marshal`
  deserialization, `yaml.load`/`unsafe_load`/`full_load`, `subprocess(...,
  shell=<truthy>)`) with line numbers
- Comment- and string-aware JavaScript security scanning
- Cross-document version/release/revision consistency verification
  (`CHANGELOG.md`, `README_RELEASE.md`, `NOTICE`, `COPYRIGHT`,
  `neural_research_kits/README.md`, `PROVENANCE.md`, `INTEGRATION_MATRIX.md`)
- Unified manifest parsing via `verify_sha_manifest()` and
  `verify_integration_manifest()` plus deterministic Markdown report rendering
  (`render_location_audit_markdown`).
"""
from __future__ import annotations

import ast
import csv
import os
import re
import shutil
import subprocess
from pathlib import Path

from .runner import (
    AUDIT_SCHEMA,
    BUILD_NAME,
    BUILD_ROOT,
    EXPECTED_KIT_IDS,
    HARDENING_REVISION,
    PACKAGE_VERSION,
    RELEASE_LINE,
    SIDECAR_REL,
    _json_loads_strict,
    check_evidence_consistency,
    sha256_file,
    verify_integration_manifest,
    verify_original_manifest,
    verify_sha_manifest,
    verify_vendor,
)

SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", ".venv", "venv"}
# Outputs of this audit: excluded from the walk so stored file digests never reference themselves.
GENERATED_AUDIT_ARTIFACTS = {"HARDENED_LOCATION_AUDIT.md", "hardened_location_audit.json"}
TEXT_EXTS = {".json", ".jsonl", ".py", ".js", ".mjs", ".cjs", ".yml", ".yaml",
             ".md", ".txt", ".csv", ".toml", ".ini", ".cfg", ".ps1", ".cmd", ".sh"}
# Best-effort text extensions: line-audited when valid UTF-8/UTF-16, otherwise recorded
# as binary-skipped (some original locked .log/.state files use non-UTF-8 bytes).
BEST_EFFORT_TEXT_EXTS = {".log", ".state", ".h", ".bak"}
TEXT_NAMES = {".gitignore", ".gitattributes", "LICENSE", "COPYRIGHT", "NOTICE"}
MARKDOWN_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
ZERO_WIDTH_CHARS = {"\u200b", "\u200c", "\u200d", "\u2060", "\ufeff"}

_SAFE_YAML_LOADERS = {"SafeLoader", "CSafeLoader", "BaseLoader", "CBaseLoader", "_UniqueKeyLoader"}
_SUBPROCESS_CALLS = {"run", "Popen", "call", "check_call", "check_output"}

JS_SECURITY_PATTERNS = (
    (re.compile(r"\beval\s*\("), "use of eval()"),
    (re.compile(r"\bnew\s+Function\s*\("), "Function constructor"),
    (re.compile(r"\bdocument\.write\s*\("), "document.write usage"),
    (re.compile(r"\.innerHTML\b"), "innerHTML assignment (XSS risk)"),
    (re.compile(r"\.outerHTML\b"), "outerHTML assignment (XSS risk)"),
)
SECRET_PATTERNS = (
    re.compile(r"(?i)(api[_-]?key|secret|password|token|passwd)\s*[:=]\s*['\"][^'\"]{8,}['\"]"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"ghp_[A-Za-z0-9]{36}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
)
LONG_LINE_THRESHOLD = 1000
VERSION_SYNC_DOCS = (
    "CHANGELOG.md",
    "README_RELEASE.md",
    "NOTICE",
    "COPYRIGHT",
    "neural_research_kits/README.md",
    "neural_research_kits/PROVENANCE.md",
    "neural_research_kits/INTEGRATION_MATRIX.md",
)
RELEASE_LINE_FORMS = (RELEASE_LINE, RELEASE_LINE.lstrip("v"))


def _read_text(path, allow_utf16=False):
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        return raw[3:].decode("utf-8"), True, "utf-8-bom"
    if allow_utf16 and raw.startswith(b"\xff\xfe"):
        return raw[2:].decode("utf-16-le"), True, "utf-16-le"
    if allow_utf16 and raw.startswith(b"\xfe\xff"):
        return raw[2:].decode("utf-16-be"), True, "utf-16-be"
    return raw.decode("utf-8"), False, "utf-8"


def _yaml_unique_load(text, yaml_mod):
    """Load YAML rejecting duplicate mapping keys (PyYAML safe loader extension)."""
    class _UniqueKeyLoader(yaml_mod.SafeLoader):
        pass

    def _construct_mapping(loader, node, deep=False):
        loader.flatten_mapping(node)
        mapping = {}
        for key_node, value_node in node.value:
            key = loader.construct_object(key_node, deep=deep)
            try:
                hash(key)
            except TypeError as exc:
                raise yaml_mod.constructor.ConstructorError(
                    "while constructing a mapping", node.start_mark,
                    f"unhashable key: {exc}", key_node.start_mark)
            if key in mapping:
                raise yaml_mod.constructor.ConstructorError(
                    "while constructing a mapping", node.start_mark,
                    f"duplicate key: {key!r}", key_node.start_mark)
            mapping[key] = loader.construct_object(value_node, deep=deep)
        return mapping

    _UniqueKeyLoader.add_constructor(
        yaml_mod.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping)
    return yaml_mod.load(text, Loader=_UniqueKeyLoader)


def _module_aliases(tree):
    """Map local import names to dotted module/attribute paths for AST analysis."""
    aliases = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname:
                    aliases[alias.asname] = alias.name
                else:
                    top = alias.name.split(".")[0]
                    aliases[top] = top
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            for alias in node.names:
                if alias.name == "*":
                    continue
                local = alias.asname or alias.name
                aliases[local] = f"{mod}.{alias.name}" if mod else alias.name
    return aliases


def _resolve_call_name(expr, aliases):
    if isinstance(expr, ast.Name):
        return aliases.get(expr.id, expr.id)
    if isinstance(expr, ast.Attribute):
        base = _resolve_call_name(expr.value, aliases)
        return f"{base}.{expr.attr}" if base else expr.attr
    return ""


def _yaml_loader_name(node):
    loader_node = next((kw.value for kw in node.keywords if kw.arg == "Loader"), None)
    if loader_node is None and len(node.args) >= 2:
        loader_node = node.args[1]
    if isinstance(loader_node, ast.Name):
        return loader_node.id
    if isinstance(loader_node, ast.Attribute):
        return loader_node.attr
    return ""


def _scan_python_security(tree):
    """AST-based security pattern scanner for Python modules (import-alias aware)."""
    findings = []
    aliases = _module_aliases(tree)
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        lineno = getattr(node, "lineno", 0)
        fn = node.func
        qname = _resolve_call_name(fn, aliases)
        if isinstance(fn, ast.Name) and fn.id in ("eval", "exec", "__import__"):
            findings.append(f"line {lineno}: use of {fn.id}()")
            continue
        if qname in ("eval", "exec", "__import__",
                     "builtins.eval", "builtins.exec", "builtins.__import__"):
            name = qname.rsplit(".", 1)[-1]
            msg = f"line {lineno}: use of {name}()"
            if msg not in findings:
                findings.append(msg)
            continue
        parts = qname.split(".")
        owner = parts[-2] if len(parts) >= 2 else ""
        attr = parts[-1]
        if owner == "os":
            if attr in ("system", "popen") or attr.startswith("exec"):
                findings.append(f"line {lineno}: {qname}() call")
        elif owner in ("pickle", "marshal", "dill"):
            if attr in ("load", "loads"):
                findings.append(f"line {lineno}: unsafe {qname}() deserialization")
        elif owner in ("yaml", "yaml_mod"):
            if attr in ("unsafe_load", "full_load"):
                findings.append(f"line {lineno}: unsafe {qname}() call")
            elif attr == "load":
                if _yaml_loader_name(node) not in _SAFE_YAML_LOADERS:
                    findings.append(f"line {lineno}: yaml.load() without SafeLoader")
        elif owner == "subprocess" and attr in _SUBPROCESS_CALLS:
            for kw in node.keywords:
                if kw.arg == "shell" and isinstance(kw.value, ast.Constant) and kw.value.value:
                    findings.append(f"line {lineno}: subprocess.{attr}(shell=True)")
    return findings


def _strip_js_comments_and_strings(text):
    """Blank JavaScript comments and string/template literal contents.

    Preserves newlines and quote delimiters so security-pattern matching sees
    only executable code and does not fire on documentation strings or comments.
    """
    out = []
    i = 0
    n = len(text)
    state = "code"  # code | single | double | template | line_comment | block_comment
    while i < n:
        ch = text[i]
        nxt = text[i + 1] if i + 1 < n else ""
        if state == "code":
            if ch == "/" and nxt == "/":
                state = "line_comment"
                out.append("  ")
                i += 2
                continue
            if ch == "/" and nxt == "*":
                state = "block_comment"
                out.append("  ")
                i += 2
                continue
            if ch == "'":
                state = "single"
                out.append(ch)
                i += 1
                continue
            if ch == '"':
                state = "double"
                out.append(ch)
                i += 1
                continue
            if ch == "`":
                state = "template"
                out.append(ch)
                i += 1
                continue
            out.append(ch)
            i += 1
            continue
        if state == "line_comment":
            if ch in "\r\n":
                state = "code"
                out.append(ch)
            else:
                out.append(" ")
            i += 1
            continue
        if state == "block_comment":
            if ch == "*" and nxt == "/":
                state = "code"
                out.append("  ")
                i += 2
                continue
            out.append(ch if ch in "\r\n" else " ")
            i += 1
            continue
        # Inside a string or template literal.
        quote = {"single": "'", "double": '"', "template": "`"}[state]
        if ch == "\\" and i + 1 < n:
            out.append(" ")
            esc = text[i + 1]
            out.append(esc if esc in "\r\n" else " ")
            i += 2
            continue
        if ch == quote:
            state = "code"
            out.append(ch)
            i += 1
            continue
        out.append(ch if ch in "\r\n" else " ")
        i += 1
    return "".join(out)


def _scan_js_security(text):
    """Comment- and string-aware JavaScript security pattern scanner."""
    body = _strip_js_comments_and_strings(text)
    findings = []
    for pat, desc in JS_SECURITY_PATTERNS:
        if pat.search(body):
            findings.append(f"pattern {pat.pattern!r}: {desc}")
    return findings


def _line_ending_style(text):
    crlf = text.count("\r\n")
    lf = text.count("\n") - crlf
    cr = text.count("\r") - crlf
    if crlf + lf + cr == 0:
        return "none"
    if crlf and (lf or cr):
        return "mixed"
    if crlf:
        return "crlf"
    if cr:
        return "cr"
    return "lf"


def audit_repository(build_root=None, check_js=True, max_listing=200, include_files=False,
                     check_artifacts=True):
    root = Path(build_root).resolve() if build_root is not None else BUILD_ROOT.resolve()
    if not root.is_dir():
        raise FileNotFoundError(f"build root not found: {root}")
    issues = []
    warnings = []
    file_records = []
    counters = {"issues": 0, "warnings": 0}
    active = {"issues": [], "warnings": []}

    def add_issue(check, path, detail):
        text_detail = str(detail)[:300]
        counters["issues"] += 1
        active["issues"].append(text_detail)
        if len(issues) < max_listing:
            issues.append({"check": check, "path": path, "detail": text_detail})

    def add_warning(check, path, detail):
        text_detail = str(detail)[:300]
        counters["warnings"] += 1
        active["warnings"].append(text_detail)
        if len(warnings) < max_listing:
            warnings.append({"check": check, "path": path, "detail": text_detail})

    counts = {
        "files_scanned": 0, "files_hashed": 0, "bytes_scanned": 0, "lines_total": 0,
        "lines_by_kind": {}, "json": 0, "jsonl": 0, "jsonl_records": 0,
        "py": 0, "py_compiled": 0, "js": 0, "js_checked": 0, "yml": 0, "yaml_checked": 0,
        "csv": 0, "md": 0, "manifests": 0, "markdown_links_checked": 0,
        "binary_or_other_files": 0, "utf16_text_files": 0,
        "lines_trailing_ws": 0, "lines_non_ascii": 0, "lines_zero_width": 0,
        "max_line_length": 0, "files_accounted": 0, "files_unaccounted": 0,
        "empty_files": 0, "duplicate_content_groups": 0, "duplicate_content_files": 0,
        "security_findings": 0, "long_lines": 0, "mixed_line_ending_files": 0,
        "markdown_all_links_checked": 0,
    }
    manifest_paths = []
    js_unchecked = 0
    node = os.environ.get("NEURAL_KITS_NODE") or shutil.which("node")
    try:
        import yaml as _yaml  # type: ignore
        yaml_mod = _yaml
    except Exception:
        yaml_mod = None

    for dp, dn, fn in os.walk(root):
        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
        for f in sorted(fn):
            p = Path(dp) / f
            rel = p.relative_to(root).as_posix()
            if rel in GENERATED_AUDIT_ARTIFACTS:
                continue
            active["issues"] = []
            active["warnings"] = []
            if p.is_symlink():
                add_warning("filesystem", rel, "symlink encountered; text parse skipped")
                file_records.append({"path": rel, "kind": "symlink", "bytes": 0,
                                     "lines": None, "status": "warning"})
                continue
            try:
                size = p.stat().st_size
            except OSError as exc:
                add_issue("filesystem", rel, f"stat failed: {exc}")
                file_records.append({"path": rel, "kind": "unknown", "bytes": 0,
                                     "lines": None, "status": "error"})
                continue
            counts["files_scanned"] += 1
            counts["bytes_scanned"] += size
            if size == 0 and f not in ("__init__.py", ".gitkeep", ".gitignore"):
                counts["empty_files"] += 1
                add_warning("empty_file", rel, "file is empty (0 bytes)")
            digest = None
            try:
                digest = sha256_file(p)
                counts["files_hashed"] += 1
            except OSError as exc:
                add_issue("filesystem", rel, f"hash failed: {exc}")
            if f == "SHA256SUMS.txt" or f.startswith("SHA256SUMS_") or f in (
                    "NEURAL_UPGRADE_SHA256SUMS.txt", "REPOSITORY_INTEGRATION_SHA256SUMS.txt"):
                manifest_paths.append(p)
            ext = p.suffix.lower()
            kind = ({".py": "py", ".yml": "yml", ".yaml": "yaml", ".md": "md",
                     ".js": "js", ".mjs": "js", ".cjs": "js"}.get(ext, ext.lstrip("."))
                    or ("gitignore" if f == ".gitignore" else
                        ("gitattributes" if f == ".gitattributes" else
                         ("txt" if f in ("LICENSE", "COPYRIGHT", "NOTICE") else "binary"))))
            is_text = ext in TEXT_EXTS or ext in BEST_EFFORT_TEXT_EXTS or f in TEXT_NAMES
            if not is_text:
                counts["binary_or_other_files"] += 1
                file_records.append({
                    "path": rel, "kind": kind, "bytes": size, "sha256": digest,
                    "encoding": "binary", "lines": None, "status": "binary-skipped",
                })
                continue
            before_issues = counters["issues"]
            before_warnings = counters["warnings"]
            allow_utf16 = (ext in BEST_EFFORT_TEXT_EXTS or f in TEXT_NAMES)
            try:
                text, bom, encoding = _read_text(p, allow_utf16=allow_utf16)
            except UnicodeDecodeError as exc:
                if ext in BEST_EFFORT_TEXT_EXTS:
                    counts["binary_or_other_files"] += 1
                    file_records.append({
                        "path": rel, "kind": kind, "bytes": size, "sha256": digest,
                        "encoding": "binary", "lines": None,
                        "status": "binary-skipped",
                        "detail": f"non-UTF-8/UTF-16 bytes; line audit skipped ({str(exc)[:80]})",
                    })
                    continue
                add_issue("encoding", rel, f"not valid UTF-8: {exc}")
                file_records.append({"path": rel, "kind": kind, "bytes": size,
                                     "sha256": digest, "lines": None, "status": "error"})
                continue
            except OSError as exc:
                add_issue("filesystem", rel, f"read failed: {exc}")
                file_records.append({"path": rel, "kind": kind, "bytes": size,
                                     "sha256": digest, "lines": None, "status": "error"})
                continue

            lines = text.splitlines()
            if ext in BEST_EFFORT_TEXT_EXTS or f in TEXT_NAMES:
                has_nul = "\x00" in text
                has_ctrl = any(ord(ch) < 32 and ch not in "\t\r\n" for ch in text)
                if has_nul or has_ctrl:
                    counts["binary_or_other_files"] += 1
                    file_records.append({
                        "path": rel, "kind": kind, "bytes": size, "sha256": digest,
                        "encoding": encoding, "lines": None,
                        "status": "binary-skipped",
                        "detail": "binary/control bytes present; line audit skipped",
                    })
                    continue
            line_count = len(lines)
            if encoding.startswith("utf-16"):
                counts["utf16_text_files"] += 1
            counts["lines_total"] += line_count
            counts["lines_by_kind"][kind] = counts["lines_by_kind"].get(kind, 0) + line_count
            endings = _line_ending_style(text)
            rec = {
                "path": rel, "kind": kind, "bytes": size, "sha256": digest,
                "encoding": encoding, "lines": line_count,
                "line_endings": endings,
                "has_bom": bom,
                "lines_with_tabs": 0,
            }
            if bom and encoding == "utf-8-bom":
                if ext == ".py":
                    add_warning("encoding", rel,
                                "UTF-8 BOM present (Python byte parser accepts BOM; locked file left untouched)")
                else:
                    add_warning("encoding", rel, "UTF-8 BOM present")

            # Line-by-line pass for NUL/control/tab/whitespace/width/Unicode metrics.
            nul_reported = False
            control_lines = 0
            tab_lines = 0
            trailing_ws_lines = 0
            non_ascii_lines = 0
            zero_width_lines = 0
            max_line_length = 0
            for lineno, line in enumerate(lines, 1):
                if len(line) > max_line_length:
                    max_line_length = len(line)
                if len(line) > LONG_LINE_THRESHOLD:
                    counts["long_lines"] += 1
                    if counts["long_lines"] <= 20:
                        add_warning("long_line", rel, f"line {lineno}: {len(line)} chars (threshold {LONG_LINE_THRESHOLD})")
                if line != line.rstrip(" \t"):
                    trailing_ws_lines += 1
                if any(ord(ch) > 127 for ch in line):
                    non_ascii_lines += 1
                if any(ch in ZERO_WIDTH_CHARS for ch in line):
                    zero_width_lines += 1
                if "\x00" in line and not nul_reported:
                    add_issue("line", rel, f"NUL character on line {lineno}")
                    nul_reported = True
                if any(ord(ch) < 32 and ch not in "\t\r\n" for ch in line):
                    control_lines += 1
                if "\t" in line:
                    tab_lines += 1
            if control_lines:
                add_warning("line", rel, f"{control_lines} line(s) contain control characters")
            counts["lines_trailing_ws"] += trailing_ws_lines
            counts["lines_non_ascii"] += non_ascii_lines
            counts["lines_zero_width"] += zero_width_lines
            if max_line_length > counts["max_line_length"]:
                counts["max_line_length"] = max_line_length
            rec["lines_with_tabs"] = tab_lines
            rec["trailing_ws_lines"] = trailing_ws_lines
            rec["non_ascii_lines"] = non_ascii_lines
            rec["zero_width_lines"] = zero_width_lines
            rec["max_line_length"] = max_line_length

            py_tree = None
            if ext == ".json":
                counts["json"] += 1
                try:
                    _json_loads_strict(text)
                    rec["checks"] = ["utf8", "lines", "strict-json"]
                except Exception as exc:
                    add_issue("json", rel, str(exc))
            elif ext == ".jsonl":
                counts["jsonl"] += 1
                for lineno, line in enumerate(lines, 1):
                    if not line.strip():
                        add_issue("jsonl", rel, f"line {lineno}: blank JSONL line")
                        continue
                    counts["jsonl_records"] += 1
                    try:
                        _json_loads_strict(line)
                    except Exception as exc:
                        add_issue("jsonl", rel, f"line {lineno}: {exc}")
                        break
                rec["checks"] = ["utf8", "lines", "strict-jsonl"]
            elif ext == ".py":
                counts["py"] += 1
                try:
                    raw_py = p.read_bytes()
                    py_tree = ast.parse(raw_py, filename=rel)
                    compile(raw_py, rel, "exec", dont_inherit=True)
                    counts["py_compiled"] += 1
                    rec["checks"] = ["utf8", "lines", "python-ast", "python-compile", "ast-security"]
                except Exception as exc:
                    add_issue("python", rel, f"{type(exc).__name__}: {exc}")
            elif ext in (".js", ".mjs", ".cjs"):
                counts["js"] += 1
                if check_js and node:
                    try:
                        proc = subprocess.run([node, "--check", str(p)], capture_output=True,
                                              text=True, timeout=30)
                        counts["js_checked"] += 1
                        if proc.returncode != 0:
                            detail = (proc.stderr or proc.stdout or "syntax error").strip().splitlines()
                            add_issue("javascript", rel, detail[0] if detail else "syntax error")
                        rec["checks"] = ["utf8", "lines", "node-syntax"]
                    except Exception as exc:
                        add_issue("javascript", rel, f"node --check failed: {exc}")
                elif check_js and not node:
                    js_unchecked += 1
            elif ext in (".yml", ".yaml"):
                counts["yml"] += 1
                if "\t" in text:
                    add_issue("yaml", rel, "tab character in YAML")
                if yaml_mod is not None:
                    try:
                        parsed = _yaml_unique_load(text, yaml_mod)
                        counts["yaml_checked"] += 1
                        if not isinstance(parsed, (dict, list)):
                            add_issue("yaml", rel, "top-level YAML is not a mapping/list")
                        elif isinstance(parsed, dict):
                            if True in parsed:
                                add_issue("yaml", rel,
                                          "unquoted YAML 1.1 boolean key (quote 'on'/'off')")
                            if "/workflows/" in rel:
                                for req in ("name", "on", "jobs"):
                                    if req not in parsed:
                                        add_issue("yaml", rel, f"workflow missing top-level {req!r}")
                        rec["checks"] = ["utf8", "lines", "yaml-unique-key-load"]
                    except Exception as exc:
                        add_issue("yaml", rel, str(exc))
                else:
                    if not text.strip():
                        add_issue("yaml", rel, "empty YAML")
                    elif not any(":" in line for line in lines):
                        add_issue("yaml", rel, "no YAML key/value lines found")
                    add_warning("yaml", rel, "PyYAML unavailable; deep YAML parse skipped")
            elif ext == ".csv":
                counts["csv"] += 1
                try:
                    rows = list(csv.reader(lines, strict=True))
                    if not rows:
                        add_issue("csv", rel, "empty CSV")
                    else:
                        width = len(rows[0])
                        for lineno, row in enumerate(rows[1:], 2):
                            if row and len(row) != width:
                                add_issue("csv", rel,
                                          f"line {lineno}: expected {width} columns, got {len(row)}")
                                break
                    rec["checks"] = ["utf8", "lines", "csv-shape"]
                except Exception as exc:
                    add_issue("csv", rel, str(exc))
            elif ext == ".md":
                counts["md"] += 1
                if text.count("```") % 2:
                    add_issue("markdown", rel, "unbalanced fenced code blocks")
                for m in MARKDOWN_LINK_RE.finditer(text):
                    target = m.group(1).strip().strip("<>")
                    if not target or target.startswith(("#", "http://", "https://", "mailto:")):
                        continue
                    target_path = target.split("#", 1)[0].split("?", 1)[0]
                    if not target_path:
                        continue
                    counts["markdown_links_checked"] += 1
                    counts["markdown_all_links_checked"] += 1
                    resolved = (p.parent / target_path).resolve()
                    try:
                        resolved.relative_to(root)
                    except ValueError:
                        add_issue("markdown", rel, f"local link escapes repo: {target}")
                        continue
                    if not resolved.exists():
                        add_issue("markdown", rel, f"broken local link: {target}")
                rec["checks"] = ["utf8", "lines", "markdown-fences"]
            else:
                rec["checks"] = ["utf8", "lines"]

            # AST-based Python security scanning & comment-aware JS security scanning.
            if ext == ".py" and py_tree is not None:
                for desc in _scan_python_security(py_tree):
                    counts["security_findings"] += 1
                    if counts["security_findings"] <= 50:
                        add_warning("security", rel, desc)
            elif ext in (".js", ".mjs", ".cjs"):
                for desc in _scan_js_security(text):
                    counts["security_findings"] += 1
                    if counts["security_findings"] <= 50:
                        add_warning("security", rel, desc)
            # Secret-like pattern scanning (all text files).
            for sp in SECRET_PATTERNS:
                if sp.search(text):
                    counts["security_findings"] += 1
                    if counts["security_findings"] <= 50:
                        add_warning("security", rel, "possible hardcoded secret detected")
                    break

            # Line-ending consistency check.
            if endings == "mixed":
                counts["mixed_line_ending_files"] += 1
                add_warning("line_endings", rel, "mixed line endings (CRLF/LF/CR)")

            added_issues = counters["issues"] - before_issues
            added_warnings = counters["warnings"] - before_warnings
            rec["status"] = "error" if added_issues else ("warning" if added_warnings else "ok")
            rec["issue_count"] = added_issues
            rec["warning_count"] = added_warnings
            if active["issues"]:
                rec["detail"] = active["issues"][-1]
            elif active["warnings"]:
                rec["detail"] = active["warnings"][-1]
            file_records.append(rec)

    if js_unchecked:
        add_warning("javascript", ".",
                    f"Node unavailable; JS syntax check skipped for {js_unchecked} file(s)")

    # ---- SHA manifest verification ------------------------------------------
    manifests = {}
    manifest_entry_paths = {}
    sidecar = root / SIDECAR_REL
    for mp in sorted(set(manifest_paths)):
        rel = mp.relative_to(root).as_posix()
        if mp.parent == root:
            base = root
        elif mp.parent == sidecar:
            base = sidecar
        else:
            base = mp.parent
        info = verify_sha_manifest(mp, base, ignore_missing_pycache=(rel == "SHA256SUMS.txt"))
        manifests[rel] = {
            "entries": info["entries"],
            "files_checked": info["files_checked"],
            "ephemeral_skipped": len(info["ephemeral_skipped"]),
            "ok": info["ok"],
            "problems": info["problems"][:5],
        }
        counts["manifests"] += 1
        if not info["ok"]:
            add_issue("sha256_manifest", rel, "; ".join(info["problems"][:3]) or "verification failed")
        mapped_paths = []
        for entry_path in info.get("paths", []):
            try:
                mapped_paths.append((base / entry_path).resolve().relative_to(root).as_posix())
            except ValueError:
                add_issue("sha256_manifest", rel, f"entry escapes build root: {entry_path!r}")
        manifest_entry_paths[rel] = mapped_paths
    for rel in ("SHA256SUMS.txt", "SHA256SUMS_NEURAL_UPGRADE.txt",
                "SHA256SUMS_REPO_INTEGRATION.txt",
                "upgrades/neural_research_kits/SHA256SUMS_UPGRADE.txt"):
        if not (root / rel).is_file():
            add_issue("sha256_manifest", rel, "required manifest missing")

    pkg_dir = root / "neural_research_kits"
    int_info = verify_integration_manifest(root)
    if not int_info["ok"]:
        for prob in int_info["problems"][:5]:
            add_issue("integration_manifest", "SHA256SUMS_REPO_INTEGRATION.txt", prob)

    # ---- Cross-document version/release/revision consistency (H7) -----------
    version_consistency_ok = True
    for doc_rel in VERSION_SYNC_DOCS:
        doc_path = root / doc_rel
        if not doc_path.is_file():
            version_consistency_ok = False
            add_issue("version_consistency", doc_rel, "required documentation file missing")
            continue
        doc_text = doc_path.read_text(encoding="utf-8", errors="replace")
        release_ok = any(form in doc_text for form in RELEASE_LINE_FORMS)
        if PACKAGE_VERSION not in doc_text or HARDENING_REVISION not in doc_text or not release_ok:
            version_consistency_ok = False
            add_issue(
                "version_consistency",
                doc_rel,
                f"does not reference current version {PACKAGE_VERSION} / {HARDENING_REVISION} / {RELEASE_LINE}",
            )

    # ---- Evidence / package / original manifest consistency -----------------
    vendor = verify_vendor(root)
    if not vendor.get("ok"):
        add_issue("vendor", "upgrades/neural_research_kits/vendor/vendor_manifest.json",
                  f"vendor check failed: {vendor.get('mismatches', vendor.get('error'))}")
    evidence = check_evidence_consistency(root)
    if not evidence.get("ok"):
        add_issue("evidence", "upgrades/neural_research_kits",
                  "; ".join(evidence.get("problems", [])[:5]))
    original = verify_original_manifest(root)
    if not original.get("ok"):
        add_issue("original_manifest", "SHA256SUMS.txt",
                  "; ".join(original.get("problems", [])[:5]) or "original manifest verification failed")

    # ---- Full file accounting coverage --------------------------------------
    accounted_by = {}
    for mrel, paths in manifest_entry_paths.items():
        for rp in paths:
            accounted_by.setdefault(rp, []).append(mrel)
    declared = {
        "SHA256SUMS.txt": "manifest-root",
        "SHA256SUMS_NEURAL_UPGRADE.txt": "manifest-root",
        "SHA256SUMS_REPO_INTEGRATION.txt": "manifest-root",
    }
    unaccounted = []
    accounted_count = 0
    for rec in file_records:
        rel = rec["path"]
        tags = sorted(set(accounted_by.get(rel, [])))
        if not tags and rel in declared:
            tags = [declared[rel]]
        rec["accounted_by"] = tags
        if tags:
            accounted_count += 1
        else:
            unaccounted.append(rel)
            add_issue("accounting", rel, "file is not covered by any checksum manifest")
    counts["files_accounted"] = accounted_count
    counts["files_unaccounted"] = len(unaccounted)
    coverage_by_manifest = {mrel: len(paths) for mrel, paths in sorted(manifest_entry_paths.items())}

    # ---- Duplicate content detection ----------------------------------------
    by_hash = {}
    for rec in file_records:
        h = rec.get("sha256")
        if h and len(h) == 64:
            by_hash.setdefault(h, []).append(rec["path"])
    dup_groups = 0
    dup_files = 0
    for h, paths in by_hash.items():
        if len(paths) > 1:
            dup_groups += 1
            dup_files += len(paths)
            if dup_groups <= 20:
                add_warning("duplicate_content", paths[0],
                            f"{len(paths)} files share SHA-256 {h[:12]}...: {paths[1:3]}")
    counts["duplicate_content_groups"] = dup_groups
    counts["duplicate_content_files"] = dup_files

    # ---- Line-ending consistency across the location -------------------------
    endings_seen = set()
    for rec in file_records:
        le = rec.get("line_endings")
        if le and le not in ("none", None):
            endings_seen.add(le)
    if len(endings_seen) > 1:
        add_warning("line_endings", ".", f"mixed line endings across location: {sorted(endings_seen)}")

    # ---- Cross-manifest consistency (sidecar root manifest vs upgrades/) -----
    sidecar_root_manifest = root / "SHA256SUMS_NEURAL_UPGRADE.txt"
    if sidecar_root_manifest.is_file() and sidecar.is_dir():
        sidecar_files = set()
        for dp, dn, fn in os.walk(sidecar):
            dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
            for f in fn:
                sidecar_files.add((Path(dp) / f).relative_to(root).as_posix())
        manifest_entries = set(manifest_entry_paths.get("SHA256SUMS_NEURAL_UPGRADE.txt", []))
        sidecar_manifest_entries = {e for e in manifest_entries if e.startswith("upgrades/")}
        missing_sidecar = sorted(sidecar_files - sidecar_manifest_entries)
        extra_sidecar = sorted(sidecar_manifest_entries - sidecar_files)
        if missing_sidecar:
            add_issue("cross_manifest", "SHA256SUMS_NEURAL_UPGRADE.txt",
                      f"sidecar files missing from manifest: {missing_sidecar[:5]}")
        if extra_sidecar:
            add_issue("cross_manifest", "SHA256SUMS_NEURAL_UPGRADE.txt",
                      f"manifest entries missing on disk: {extra_sidecar[:5]}")

    if pkg_dir.is_dir():
        for dp, dn, fn in os.walk(pkg_dir):
            for d in dn:
                if d in SKIP_DIRS:
                    add_warning("cleanliness", (Path(dp) / d).relative_to(root).as_posix(),
                                "cache directory inside integration package")

    # ---- Stored audit-artifact integrity / freshness (H7) --------------------
    artifact_check = {"checked": bool(check_artifacts), "ok": False}
    if check_artifacts:
        json_path = root / "hardened_location_audit.json"
        md_path = root / "HARDENED_LOCATION_AUDIT.md"
        stored_report = None
        artifacts_ok = True
        if not json_path.is_file():
            artifacts_ok = False
            add_issue("audit_artifact", "hardened_location_audit.json",
                      "required generated audit artifact missing")
        else:
            try:
                stored_report = _json_loads_strict(json_path.read_text(encoding="utf-8"))
            except Exception as exc:
                artifacts_ok = False
                add_issue("audit_artifact", "hardened_location_audit.json",
                          f"invalid stored audit JSON: {exc}")
        if not md_path.is_file():
            artifacts_ok = False
            add_issue("audit_artifact", "HARDENED_LOCATION_AUDIT.md",
                      "required generated audit artifact missing")
        if isinstance(stored_report, dict):
            expected_meta = {
                "schema": AUDIT_SCHEMA,
                "package_version": PACKAGE_VERSION,
                "release_line": RELEASE_LINE,
                "hardening_revision": HARDENING_REVISION,
            }
            for key, want in expected_meta.items():
                if stored_report.get(key) != want:
                    artifacts_ok = False
                    add_issue("audit_artifact", "hardened_location_audit.json",
                              f"stored audit {key} is {stored_report.get(key)!r}, expected {want!r}")
            stored_files = stored_report.get("files")
            current_files = {rec["path"]: (rec.get("bytes"), rec.get("sha256")) for rec in file_records}
            if not isinstance(stored_files, list):
                artifacts_ok = False
                add_issue("audit_artifact", "hardened_location_audit.json",
                          "stored audit lacks per-file records; regenerate audit artifacts")
            else:
                stored_map = {}
                for item in stored_files:
                    if isinstance(item, dict) and isinstance(item.get("path"), str):
                        stored_map[item["path"]] = (item.get("bytes"), item.get("sha256"))
                if stored_map != current_files:
                    artifacts_ok = False
                    add_issue("audit_artifact", "hardened_location_audit.json",
                              "stored audit file records differ from current repository state; regenerate audit artifacts")
            if md_path.is_file():
                try:
                    if md_path.read_text(encoding="utf-8") != render_location_audit_markdown(stored_report):
                        artifacts_ok = False
                        add_issue("audit_artifact", "HARDENED_LOCATION_AUDIT.md",
                                  "markdown report does not match hardened_location_audit.json")
                except Exception as exc:
                    artifacts_ok = False
                    add_issue("audit_artifact", "HARDENED_LOCATION_AUDIT.md",
                              f"could not render comparison: {exc}")
        elif stored_report is not None:
            artifacts_ok = False
            add_issue("audit_artifact", "hardened_location_audit.json",
                      "stored audit JSON is not an object")
        artifact_check["ok"] = artifacts_ok

    report = {
        "schema": AUDIT_SCHEMA,
        "build": BUILD_NAME,
        "package_version": PACKAGE_VERSION,
        "release_line": RELEASE_LINE,
        "hardening_revision": HARDENING_REVISION,
        "hash_algorithm": "sha256",
        "ok": counters["issues"] == 0,
        "counts": counts,
        "issue_count": counters["issues"],
        "warning_count": counters["warnings"],
        "issues": issues,
        "warnings": warnings,
        "truncated": {"issues": max(0, counters["issues"] - len(issues)),
                      "warnings": max(0, counters["warnings"] - len(warnings))},
        "manifests": manifests,
        "checks": {
            "vendor_ok": bool(vendor.get("ok")),
            "evidence_ok": bool(evidence.get("ok")),
            "original_manifest_ok": bool(original.get("ok")),
            "integration_manifest_ok": bool(int_info.get("ok")),
            "version_consistency_ok": version_consistency_ok,
            "audit_artifacts_ok": artifact_check["ok"] if check_artifacts else None,
            "kit_ids": list(EXPECTED_KIT_IDS),
            "py_compile_checked": counts["py_compiled"],
            "js_checked": counts["js_checked"],
            "yaml_deep_checked": counts["yaml_checked"],
            "accounting_ok": counts["files_unaccounted"] == 0,
            "empty_files_ok": counts["empty_files"] == 0,
        },
        "security": {
            "findings": counts["security_findings"],
            "long_lines": counts["long_lines"],
            "mixed_line_ending_files": counts["mixed_line_ending_files"],
        },
        "duplicate_content": {
            "groups": counts["duplicate_content_groups"],
            "files": counts["duplicate_content_files"],
        },
        "file_accounting": {
            "accounted": counts["files_accounted"],
            "unaccounted": counts["files_unaccounted"],
            "coverage_by_manifest": coverage_by_manifest,
            "unaccounted_files": sorted(unaccounted)[:50],
            "empty_files": counts["empty_files"],
        },
        "generated_artifacts_excluded": sorted(GENERATED_AUDIT_ARTIFACTS),
        "stored_application_digest": evidence.get("stored_application_digest"),
        "file_count": len(file_records),
    }
    if include_files:
        report["files"] = sorted(file_records, key=lambda x: x["path"])
    return report


_MANIFEST_LABEL = {
    "SHA256SUMS.txt": "original",
    "SHA256SUMS_NEURAL_UPGRADE.txt": "sidecar-root",
    "SHA256SUMS_REPO_INTEGRATION.txt": "integration",
    "upgrades/neural_research_kits/SHA256SUMS_UPGRADE.txt": "sidecar-inner",
}


def render_location_audit_markdown(report):
    """Render a deterministic HARDENED_LOCATION_AUDIT.md report from an audit dict."""
    c = report["counts"]
    ch = report["checks"]
    files = report.get("files", [])
    lines = [
        f"# Hardened Location Audit - {report['build']}",
        "",
        f"- Package version: **{report['package_version']}** / release line **`{report['release_line']}`** / hardening revision **{report['hardening_revision']}**",
        f"- Audit schema: **`{report['schema']}`**",
        f"- Audit result: **{'PASS' if report['ok'] else 'FAIL'}**",
        f"- Blocking issues: **{report['issue_count']}**; warnings: **{report['warning_count']}**",
        f"- Files audited: **{c['files_scanned']}** ({c['bytes_scanned']:,} bytes; {report['file_count']} file records; **{c['lines_total']:,}** text lines)",
        f"- Generated audit artifacts excluded from self-scan: {', '.join(report.get('generated_artifacts_excluded', []))}",
        f"- Manifest file accounting: **{c['files_accounted']}/{report['file_count']}** files covered by checksum manifests or declared manifest roots; unaccounted **{c['files_unaccounted']}**",
        f"- Per-file SHA-256 digests recorded: **{c['files_hashed']}** (hash algorithm: `{report['hash_algorithm']}`)",
        f"- Encoding detail: UTF-16 text logs line-audited: {c['utf16_text_files']}; binary/other skipped: {c['binary_or_other_files']}",
        f"- Line metrics: trailing-whitespace lines {c['lines_trailing_ws']}, non-ASCII lines {c['lines_non_ascii']}, zero-width-character lines {c['lines_zero_width']}, max line length {c['max_line_length']:,}",
        f"- Text parse totals: JSON {c['json']}, JSONL {c['jsonl']} ({c['jsonl_records']} records), Python {c['py']} ({c['py_compiled']} byte-compiled), JavaScript {c['js_checked']}/{c['js']}, YAML {c['yaml_checked']}/{c['yml']} (unique-key loader), Markdown {c['md']}, CSV {c['csv']}, SHA manifests {c['manifests']}",
        f"- Security scan (AST Python + comment-aware JS + secrets): **{c['security_findings']}** finding(s)",
        "",
        "## Integrity checks",
        "",
        "| Check | Result |",
        "|---|---|",
        f"| Vendor manifest (59 files / 12 kits) | {'PASS' if ch['vendor_ok'] else 'FAIL'} |",
        f"| Sidecar evidence and manifests | {'PASS' if ch['evidence_ok'] else 'FAIL'} |",
        f"| Original build SHA256SUMS.txt | {'PASS' if ch['original_manifest_ok'] else 'FAIL'} |",
        f"| Repository integration SHA256SUMS_REPO_INTEGRATION.txt | {'PASS' if ch.get('integration_manifest_ok') else 'FAIL'} |",
        f"| Cross-document version consistency | {'PASS' if ch.get('version_consistency_ok') else 'FAIL'} |",
        f"| Stored audit artifacts (schema/freshness) | {'PASS' if ch.get('audit_artifacts_ok') else ('SKIPPED' if ch.get('audit_artifacts_ok') is None else 'FAIL')} |",
        f"| Full file accounting (all files covered) | {'PASS' if ch['accounting_ok'] else 'FAIL'} |",
        f"| File-level/per-line audit + per-file SHA-256 | {'PASS' if report['ok'] else 'FAIL'} |",
        "",
        "### SHA-256 manifests verified",
        "",
        "| Manifest | Entries | Files checked | Ephemeral skipped | Result | Problems |",
        "|---|---:|---:|---:|---|---|",
    ]
    for mrel, minfo in sorted(report["manifests"].items()):
        probs = "; ".join(minfo.get("problems", []))
        lines.append(
            f"| `{mrel}` | {minfo['entries']} | {minfo['files_checked']} | "
            f"{minfo.get('ephemeral_skipped', 0)} | {'PASS' if minfo['ok'] else 'FAIL'} | {probs} |"
        )

    # Aggregate totals by kind
    by_kind = {}
    for f in files:
        k = f["kind"]
        agg = by_kind.setdefault(k, {
            "files": 0, "bytes": 0, "lines": 0, "trail": 0,
            "non_ascii": 0, "zw": 0, "max_len": 0, "issues": 0, "warnings": 0,
        })
        agg["files"] += 1
        agg["bytes"] += f.get("bytes") or 0
        agg["lines"] += f.get("lines") or 0
        agg["trail"] += f.get("trailing_ws_lines") or 0
        agg["non_ascii"] += f.get("non_ascii_lines") or 0
        agg["zw"] += f.get("zero_width_lines") or 0
        agg["max_len"] = max(agg["max_len"], f.get("max_line_length") or 0)
        if f.get("issue_count"):
            agg["issues"] += 1
        if f.get("warning_count"):
            agg["warnings"] += 1

    lines.extend([
        "",
        "## Line-by-line totals by kind",
        "",
        "| Kind | Files | Bytes | Lines | Trail ws lines | Non-ASCII lines | Zero-width lines | Max line | Files with issues | Files with warnings |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ])
    for k in sorted(by_kind):
        a = by_kind[k]
        lines.append(
            f"| `{k}` | {a['files']} | {a['bytes']:,} | {a['lines']:,} | {a['trail']} | "
            f"{a['non_ascii']} | {a['zw']} | {a['max_len']:,} | {a['issues']} | {a['warnings']} |"
        )

    lines.extend([
        "",
        "## Line-by-line file audit",
        "",
        "Every non-generated file present at audit time is listed with its size, line count, line-ending style, encoding,",
        "line metrics (tabs, trailing whitespace, max line length), per-line NUL/control-character checks,",
        "parser/syntax result, flags, full SHA-256 digest and manifest accounting coverage. The generated audit",
        "artifacts themselves are excluded to avoid self-referential digests.",
        "",
        "| File | Kind | Bytes | Lines | Endings | Enc | Tabs | Trail ws | Max len | Status | Covered by | SHA-256 | Flags |",
        "|---|---|---:|---:|---|---|---:|---:|---:|---|---|---|---|",
    ])
    for f in files:
        covered = ", ".join(_MANIFEST_LABEL.get(t, t) for t in f.get("accounted_by", []))
        detail = str(f.get("detail", "")).replace("|", "\\|")
        lines.append(
            f"| `{f['path']}` | {f['kind']} | {f['bytes']:,} | {f.get('lines') if f.get('lines') is not None else '-'} | "
            f"{f.get('line_endings', '-')} | {f.get('encoding', '-')} | {f.get('lines_with_tabs', '-')} | "
            f"{f.get('trailing_ws_lines', '-')} | {f.get('max_line_length', '-')} | {f['status']} | "
            f"{covered} | {f.get('sha256', '')} | {detail} |"
        )
    return "\n".join(lines) + "\n"
