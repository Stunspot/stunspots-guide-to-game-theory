#!/usr/bin/env python3
"""Deterministic builder and parity/OKF verifier for Stunspot's Guide to Game Theory.

Canonical source authority lives in `knowledge-packs/by-report/` (an OKF v0.3
knowledge bundle). This script deterministically builds and verifies:

- `knowledge-packs/by-report/index.md` (preserving root OKF v0.3 frontmatter)
- `knowledge-packs/compiled-packs/*.md` (frontmatter stripped; sibling links rewritten)
- `knowledge-packs/omnibus/knowledge-game-theory-omnibus.md` (frontmatter stripped; links -> anchors)

Usage:
    python scripts/build_and_verify.py --build
    python scripts/build_and_verify.py --check
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.parse
from pathlib import Path
from typing import Any

try:
    import yaml  # type: ignore
except ImportError:
    yaml = None

REPO_ROOT = Path(__file__).resolve().parent.parent
BY_REPORT_DIR = REPO_ROOT / "knowledge-packs" / "by-report"
COMPILED_DIR = REPO_ROOT / "knowledge-packs" / "compiled-packs"
OMNIBUS_DIR = REPO_ROOT / "knowledge-packs" / "omnibus"
OMNIBUS_FILE = OMNIBUS_DIR / "knowledge-game-theory-omnibus.md"

VOLUMES: list[dict[str, Any]] = [
    {
        "filename": "knowledge-game-theory-vol-1-a-c-foundations-of-strategic-reality.md",
        "title": "Volume 1. A-C — Foundations of Strategic Reality",
        "codes": ["A", "B", "C"],
    },
    {
        "filename": "knowledge-game-theory-vol-2-d-g-major-operating-domains.md",
        "title": "Volume 2. D-G — Major Operating Domains",
        "codes": ["D", "E", "F", "G"],
    },
    {
        "filename": "knowledge-game-theory-vol-3-h-j-constraint-and-specialization-layers.md",
        "title": "Volume 3. H-J — Constraint and Specialization Layers",
        "codes": ["H", "I", "J"],
    },
    {
        "filename": "knowledge-game-theory-vol-4-k-l-diagnostic-and-execution-layers.md",
        "title": "Volume 4. K-L — Diagnostic and Execution Layers",
        "codes": ["K", "L"],
    },
]

REPORT_FILES: dict[str, str] = {
    "A": "a-the-geometry-of-strategic-conflict.md",
    "B": "b-equilibrium-and-information.md",
    "C": "c-strategic-representation-and-formalization.md",
    "D": "d-sequential-strategy-and-dynamic-commitment.md",
    "E": "e-bargaining-coalition-pressure-and-surplus-division.md",
    "F": "f-repeated-interaction-reputation-and-the-shadow-of-the-future.md",
    "G": "g-mechanism-design-and-institutional-engineering.md",
    "H": "h-evolutionary-and-population-game-dynamics.md",
    "I": "i-networked-games-externalities-and-systemic-inefficiency.md",
    "J": "j-strategic-failure-and-diagnostic-analysis.md",
    "K": "k-system-reconstruction-and-applied-strategic-method.md",
    "L": "l-institutional-evolution-and-strategic-ecology.md",
}

FILE_TO_CODE: dict[str, str] = {v: k for k, v in REPORT_FILES.items()}
LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(\s*<?([^)\s>]+)>?(?:\s+(\"[^\"]*\"|'[^']*'))?\s*\)")
TEXT_EXTS = {".md", ".json", ".yml", ".yaml", ".cff", ".py", ".css", ".html", ".txt"}
TEXT_NAMES = {".editorconfig", ".gitattributes", ".gitignore"}


class DuplicateKeyError(ValueError):
    """Raised when a YAML mapping contains duplicate keys (forbidden by OKF §4)."""


if yaml is not None:

    class _StrictLoader(yaml.SafeLoader):
        """SafeLoader that refuses duplicate keys and keeps timestamps as text."""

        def construct_mapping(self, node: Any, deep: bool = False) -> dict[Any, Any]:
            seen: set[Any] = set()
            for key_node, _ in node.value:
                key = self.construct_object(key_node, deep=deep)
                if key in seen:
                    raise DuplicateKeyError(f"duplicate YAML key {key!r} at line {key_node.start_mark.line + 1}")
                seen.add(key)
            return super().construct_mapping(node, deep=deep)

    _StrictLoader.yaml_implicit_resolvers = {
        ch: [(tag, rx) for tag, rx in resolvers if tag != "tag:yaml.org,2002:timestamp"]
        for ch, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
    }


def _parse_fallback_scalar(raw: str) -> Any:
    """Parse a YAML 1.2 scalar without PyYAML, preserving quotes vs numeric/bool types."""
    val = raw.strip()
    if len(val) >= 2 and val[0] == '"' and val[-1] == '"':
        inner = val[1:-1]
        return inner.replace('\\"', '"').replace("\\\\", "\\")
    if len(val) >= 2 and val[0] == "'" and val[-1] == "'":
        return val[1:-1].replace("''", "'")
    if val in ("null", "~", ""):
        return None
    if val == "true":
        return True
    if val == "false":
        return False
    if re.fullmatch(r"[+-]?\d+", val):
        return int(val)
    if re.fullmatch(r"[+-]?(?:\d+\.\d*|\.\d+)(?:[eE][+-]?\d+)?", val):
        return float(val)
    return val


def _parse_yaml_fallback(yaml_body: str) -> dict[str, Any]:
    """Minimal top-level YAML mapping parser when PyYAML is unavailable."""
    meta: dict[str, Any] = {}
    for lineno, line in enumerate(yaml_body.split("\n"), start=1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not line.startswith((" ", "\t", "-")):
            if ":" not in line:
                continue
            k, v = line.split(":", 1)
            key = k.strip()
            if key in meta:
                raise DuplicateKeyError(f"duplicate YAML key {key!r} at line {lineno}")
            meta[key] = _parse_fallback_scalar(v)
    return meta


def gfm_anchor(heading_text: str) -> str:
    """Compute the GitHub Flavored Markdown anchor for a heading."""
    s = heading_text.strip().lower().replace("`", "")
    out = []
    for ch in s:
        if ch.isalnum() or ch in (" ", "-"):
            out.append(ch)
    return "".join(out).replace(" ", "-")


def collect_anchors(markdown_body: str) -> set[str]:
    """Collect all GFM heading anchors from a Markdown body (excluding code fences)."""
    anchors: set[str] = set()
    seen_counts: dict[str, int] = {}
    fence: str | None = None
    for line in markdown_body.splitlines():
        st = line.lstrip()
        if fence is None and st.startswith(("```", "~~~")):
            fence = st[:3]
            continue
        if fence is not None:
            if st.startswith(fence):
                fence = None
            continue
        m_h = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
        if m_h:
            base = gfm_anchor(m_h.group(1))
            count = seen_counts.get(base, 0)
            seen_counts[base] = count + 1
            anchors.add(base if count == 0 else f"{base}-{count}")
    return anchors


def split_frontmatter(text: str) -> tuple[str, dict[str, Any], str, int]:
    """Return (raw_frontmatter_block, parsed_dict, body, first_body_line_number)."""
    normalized = text.replace("\r\n", "\n")
    lines = normalized.split("\n")
    if not lines or lines[0] != "---":
        return "", {}, normalized, 1
    for idx in range(1, len(lines)):
        if lines[idx] == "---":
            raw_block = "\n".join(lines[: idx + 1])
            yaml_body = "\n".join(lines[1:idx])
            body_lines = lines[idx + 1 :]
            first_body_line = idx + 2
            while body_lines and body_lines[0] == "":
                body_lines.pop(0)
                first_body_line += 1
            body = "\n".join(body_lines)
            if yaml is not None:
                try:
                    parsed = yaml.load(yaml_body, Loader=_StrictLoader)
                except yaml.YAMLError as exc:
                    raise ValueError(f"invalid YAML frontmatter: {str(exc).splitlines()[0]}") from exc
                if parsed is None:
                    meta: dict[str, Any] = {}
                elif isinstance(parsed, dict):
                    meta = parsed
                else:
                    raise ValueError("YAML frontmatter is not a mapping")
            else:
                meta = _parse_yaml_fallback(yaml_body)
            return raw_block, meta, body, first_body_line
    raise ValueError("Unclosed YAML frontmatter block")


def load_reports() -> dict[str, dict[str, Any]]:
    reports: dict[str, dict[str, Any]] = {}
    for code, filename in REPORT_FILES.items():
        path = BY_REPORT_DIR / filename
        raw = path.read_text(encoding="utf-8")
        fm_raw, meta, body, _ = split_frontmatter(raw)
        first_line = body.splitlines()[0] if body.splitlines() else ""
        if not first_line.startswith("# "):
            raise ValueError(f"{path} body does not start with an H1 heading")
        h1_title = first_line[2:].strip()
        reports[code] = {
            "code": code,
            "filename": filename,
            "path": path,
            "fm_raw": fm_raw,
            "meta": meta,
            "body": body.rstrip("\n") + "\n",
            "h1_title": h1_title,
            "anchor": gfm_anchor(h1_title),
        }
    return reports


def rewrite_sibling_links(
    body: str,
    reports: dict[str, dict[str, Any]],
    in_same_file_codes: set[str],
    external_prefix: str | None,
) -> str:
    """Rewrite relative and OKF root-relative report links outside code blocks."""
    out_lines: list[str] = []
    fence: str | None = None

    def replace_match(match: re.Match[str]) -> str:
        bang, label, target, title_part = match.group(1), match.group(2), match.group(3), match.group(4)
        if bang == "!" or target.startswith(("#", "http://", "https://", "mailto:")):
            return match.group(0)
        if "#" in target:
            base_target, frag = target.split("#", 1)
        else:
            base_target, frag = target, None
        clean_name = base_target
        if clean_name.startswith("./"):
            clean_name = clean_name[2:]
        elif clean_name.startswith("/"):
            clean_name = clean_name[1:]
        if clean_name in FILE_TO_CODE:
            target_code = FILE_TO_CODE[clean_name]
            title_suffix = f" {title_part}" if title_part else ""
            if target_code in in_same_file_codes:
                new_frag = frag if frag else reports[target_code]["anchor"]
                return f"[{label}](#{new_frag}{title_suffix})"
            if external_prefix is not None:
                frag_suffix = f"#{frag}" if frag else ""
                return f"[{label}]({external_prefix}{clean_name}{frag_suffix}{title_suffix})"
        return match.group(0)

    for line in body.splitlines():
        stripped = line.lstrip()
        if fence is None and stripped.startswith(("```", "~~~")):
            fence = stripped[:3]
            out_lines.append(line)
            continue
        if fence is not None:
            if stripped.startswith(fence):
                fence = None
            out_lines.append(line)
            continue
        parts = re.split(r"(`[^`]*`)", line)
        for i in range(0, len(parts), 2):
            parts[i] = LINK_RE.sub(replace_match, parts[i])
        out_lines.append("".join(parts))

    return "\n".join(out_lines).rstrip("\n") + "\n"


def render_bundle_index(reports: dict[str, dict[str, Any]]) -> str:
    index_path = BY_REPORT_DIR / "index.md"
    existing = index_path.read_text(encoding="utf-8")
    fm_raw, _, _, _ = split_frontmatter(existing)
    if not fm_raw:
        raise ValueError("knowledge-packs/by-report/index.md must contain OKF v0.3 root frontmatter")
    lines = [fm_raw, ""]
    for vol in VOLUMES:
        lines.append(f"# {vol['title']}")
        lines.append("")
        for code in vol["codes"]:
            rep = reports[code]
            title = rep["meta"].get("title") or rep["h1_title"]
            desc = rep["meta"].get("description") or ""
            suffix = f" - {desc}" if desc else ""
            lines.append(f"* [{title}]({rep['filename']}){suffix}")
        lines.append("")
    return "\n".join(lines).rstrip("\n") + "\n"


def render_compiled_pack(vol: dict[str, Any], reports: dict[str, dict[str, Any]]) -> str:
    in_vol = set(vol["codes"])
    lines = [f"# {vol['title']}", ""]
    for code in vol["codes"]:
        rep = reports[code]
        lines.append(f"- [{rep['h1_title']}](#{rep['anchor']})")
    parts = ["\n".join(lines)]
    for code in vol["codes"]:
        body = rewrite_sibling_links(
            reports[code]["body"],
            reports,
            in_same_file_codes=in_vol,
            external_prefix="../by-report/",
        ).rstrip("\n")
        parts.append(body)
    return "\n\n---\n\n".join(parts) + "\n"


def render_omnibus(reports: dict[str, dict[str, Any]]) -> str:
    all_codes = set(REPORT_FILES.keys())
    toc_lines = ["# Stunspot's Guide to Game Theory — Complete Omnibus", ""]
    for vol in VOLUMES:
        toc_lines.append(f"**{vol['title']}**")
        toc_lines.append("")
        for code in vol["codes"]:
            rep = reports[code]
            toc_lines.append(f"- [{rep['h1_title']}](#{rep['anchor']})")
        toc_lines.append("")
    sections = ["\n".join(toc_lines).rstrip("\n")]
    for vol in VOLUMES:
        for idx, code in enumerate(vol["codes"]):
            body = rewrite_sibling_links(
                reports[code]["body"],
                reports,
                in_same_file_codes=all_codes,
                external_prefix=None,
            ).rstrip("\n")
            if idx == 0:
                sections.append(f"> **{vol['title']}**\n\n{body}")
            else:
                sections.append(body)
    return "\n\n---\n\n".join(sections) + "\n"


def write_lf(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content.replace("\r\n", "\n").encode("utf-8"))


def build_all() -> None:
    reports = load_reports()
    write_lf(BY_REPORT_DIR / "index.md", render_bundle_index(reports))
    for vol in VOLUMES:
        write_lf(COMPILED_DIR / vol["filename"], render_compiled_pack(vol, reports))
    write_lf(OMNIBUS_FILE, render_omnibus(reports))
    print("Built index.md, 4 compiled packs, and 1 omnibus deterministically (pure LF).")


def _is_under(path: Path, directory: Path) -> bool:
    try:
        path.resolve().relative_to(directory.resolve())
        return True
    except ValueError:
        return False


def check_all() -> int:
    errors: list[str] = []
    try:
        reports = load_reports()
    except (ValueError, DuplicateKeyError) as exc:
        print(f"VERIFICATION FAILED (1 error(s)):\n  - Frontmatter error: {exc}")
        return 1

    # 1. Pure LF check across tracked text files
    for p in sorted(REPO_ROOT.rglob("*")):
        if ".git" in p.parts or not p.is_file():
            continue
        if p.suffix.lower() in TEXT_EXTS or p.name in TEXT_NAMES:
            if b"\r\n" in p.read_bytes():
                errors.append(f"CRLF detected: {p.relative_to(REPO_ROOT).as_posix()}")

    # 2. Exact deterministic parity of index.md, compiled-packs, omnibus
    try:
        expected_outputs: list[tuple[Path, str]] = [
            (BY_REPORT_DIR / "index.md", render_bundle_index(reports)),
            (OMNIBUS_FILE, render_omnibus(reports)),
        ]
        for vol in VOLUMES:
            expected_outputs.append((COMPILED_DIR / vol["filename"], render_compiled_pack(vol, reports)))
    except (ValueError, DuplicateKeyError) as exc:
        errors.append(f"Build render error: {exc}")
        expected_outputs = []

    for path, expected in expected_outputs:
        if not path.is_file():
            errors.append(f"Missing generated file: {path.relative_to(REPO_ROOT).as_posix()}")
            continue
        actual = path.read_text(encoding="utf-8")
        if actual != expected:
            errors.append(
                f"Parity drift in {path.relative_to(REPO_ROOT).as_posix()} "
                f"(actual={len(actual.encode('utf-8'))}B, expected={len(expected.encode('utf-8'))}B)"
            )

    # 3. Verify all local relative links, OKF bundle-root '/' links, image links, and anchors
    md_files = [p for p in sorted(REPO_ROOT.rglob("*.md")) if ".git" not in p.parts]
    anchor_cache: dict[Path, set[str]] = {}
    body_cache: dict[Path, tuple[str, int]] = {}
    for md in md_files:
        try:
            _, _, body, start_line = split_frontmatter(md.read_text(encoding="utf-8"))
        except (ValueError, DuplicateKeyError) as exc:
            errors.append(f"Frontmatter error in {md.relative_to(REPO_ROOT).as_posix()}: {exc}")
            continue
        body_cache[md] = (body, start_line)
        anchor_cache[md] = collect_anchors(body)

    for md, (body, start_line) in body_cache.items():
        in_okf_bundle = _is_under(md, BY_REPORT_DIR)
        anchors = anchor_cache[md]
        fence = None
        for offset, line in enumerate(body.splitlines()):
            lineno = start_line + offset
            st = line.lstrip()
            if fence is None and st.startswith(("```", "~~~")):
                fence = st[:3]
                continue
            if fence is not None:
                if st.startswith(fence):
                    fence = None
                continue
            parts = re.split(r"(`[^`]*`)", line)
            for i in range(0, len(parts), 2):
                for m in LINK_RE.finditer(parts[i]):
                    target = m.group(3)
                    if target.startswith(("http://", "https://", "mailto:")):
                        continue
                    if target.startswith("#"):
                        frag = urllib.parse.unquote(target[1:])
                        if frag not in anchors:
                            errors.append(
                                f"Broken anchor {target} in {md.relative_to(REPO_ROOT).as_posix()}:{lineno}"
                            )
                        continue
                    if "#" in target:
                        raw_path, raw_frag = target.split("#", 1)
                        frag = urllib.parse.unquote(raw_frag)
                    else:
                        raw_path, frag = target, None
                    rel_part = urllib.parse.unquote(raw_path)
                    if rel_part.startswith("/"):
                        base = BY_REPORT_DIR if in_okf_bundle else REPO_ROOT
                        resolved = Path(os.path.normpath(base / rel_part.lstrip("/")))
                    else:
                        resolved = Path(os.path.normpath(md.parent / rel_part))
                    if not resolved.exists():
                        errors.append(
                            f"Broken link {target} in {md.relative_to(REPO_ROOT).as_posix()}:{lineno}"
                        )
                    elif frag and resolved.is_file() and resolved.suffix.lower() == ".md":
                        target_anchors = anchor_cache.get(resolved.resolve())
                        if target_anchors is None:
                            _, _, tbody, _ = split_frontmatter(resolved.read_text(encoding="utf-8"))
                            target_anchors = collect_anchors(tbody)
                            anchor_cache[resolved.resolve()] = target_anchors
                        if frag not in target_anchors:
                            errors.append(
                                f"Broken cross-file anchor {target} in {md.relative_to(REPO_ROOT).as_posix()}:{lineno}"
                            )

    # 4. Verify OKF v0.3 essentials on knowledge-packs/by-report
    mf = json.loads((REPO_ROOT / "manifest.json").read_text(encoding="utf-8"))
    root_index = BY_REPORT_DIR / "index.md"
    try:
        _, idx_meta, _, _ = split_frontmatter(root_index.read_text(encoding="utf-8"))
    except (ValueError, DuplicateKeyError) as exc:
        errors.append(f"Frontmatter error in by-report/index.md: {exc}")
        idx_meta = {}
    if idx_meta.get("okf_version") != "0.3" or not isinstance(idx_meta.get("okf_version"), str):
        errors.append(
            f"by-report/index.md okf_version must be quoted string '0.3', found {idx_meta.get('okf_version')!r}"
        )
    if not (BY_REPORT_DIR / "log.md").is_file():
        errors.append("Missing OKF log file: knowledge-packs/by-report/log.md")
    else:
        log_text = (BY_REPORT_DIR / "log.md").read_text(encoding="utf-8")
        if log_text.startswith("---\n"):
            errors.append("knowledge-packs/by-report/log.md must not contain YAML frontmatter (OKF §9)")

    allowed_types = set(mf.get("okf", {}).get("concept_types", []))
    for code, rep in reports.items():
        rep_type = rep["meta"].get("type")
        if not isinstance(rep_type, str) or not rep_type.strip():
            errors.append(f"Report {code} missing required OKF string 'type' frontmatter")
        elif allowed_types and rep_type not in allowed_types:
            errors.append(f"Report {code} type {rep_type!r} not in manifest okf.concept_types {sorted(allowed_types)}")
        if rep["meta"].get("x-cd-report-code") != code:
            errors.append(f"Report {code} x-cd-report-code mismatch")

    # 5. Verify manifest.json counts, cross-file version alignment, and exact KB parity across all docs
    canon_ver = mf["canon"]["version"]
    release_date = mf["canon"]["date_released"]
    if mf["counts"]["source_reports"] != len(reports):
        errors.append("manifest.json source_reports count mismatch")
    if mf["counts"]["compiled_packs"] != len(VOLUMES):
        errors.append("manifest.json compiled_packs count mismatch")
    if mf["counts"]["omnibus_files"] != 1:
        errors.append("manifest.json omnibus_files count mismatch")
    if idx_meta.get("x-cd-canon-version") != canon_ver:
        errors.append(
            f"by-report/index.md x-cd-canon-version ({idx_meta.get('x-cd-canon-version')!r}) != manifest.json ({canon_ver!r})"
        )
    for code, rep in reports.items():
        if rep["meta"].get("x-cd-canon-version") != canon_ver:
            errors.append(f"Report {code} x-cd-canon-version != manifest.json ({canon_ver!r})")

    cff_text = (REPO_ROOT / "CITATION.cff").read_text(encoding="utf-8")
    m_cff = re.search(r'^version:\s*"([^"]+)"', cff_text, re.M)
    if not m_cff or m_cff.group(1) != canon_ver:
        errors.append(f"CITATION.cff version mismatch (expected {canon_ver!r})")
    m_cff_date = re.search(r'^date-released:\s*"([^"]+)"', cff_text, re.M)
    if not m_cff_date or m_cff_date.group(1) != release_date:
        errors.append(f"CITATION.cff date-released mismatch (expected {release_date!r})")

    # Compute exact KB figures from disk
    rep_kbs = {code: round(rep["path"].stat().st_size / 1024) for code, rep in reports.items()}
    vol_kbs = {vol["filename"]: round((COMPILED_DIR / vol["filename"]).stat().st_size / 1024) for vol in VOLUMES}
    rep_total_kb = round(sum(rep["path"].stat().st_size for rep in reports.values()) / 1024)
    comp_total_kb = round(sum((COMPILED_DIR / v["filename"]).stat().st_size for v in VOLUMES) / 1024)
    omni_kb = round(OMNIBUS_FILE.stat().st_size / 1024)
    idx_kb = round(root_index.stat().st_size / 1024)
    log_kb = round((BY_REPORT_DIR / "log.md").stat().st_size / 1024)
    rep_min_kb, rep_max_kb = min(rep_kbs.values()), max(rep_kbs.values())
    vol_min_kb, vol_max_kb = min(vol_kbs.values()), max(vol_kbs.values())

    # Row-bound KB checks in docs/knowledge-packs.md
    kp_doc = (REPO_ROOT / "docs" / "knowledge-packs.md").read_text(encoding="utf-8")
    for code, rep in reports.items():
        kb = rep_kbs[code]
        if f"/{rep['filename']}) (`{kb} KB`)" not in kp_doc:
            errors.append(f"docs/knowledge-packs.md KB mismatch for Report {code} (expected `{kb} KB`)")
    for vol in VOLUMES:
        vkb = vol_kbs[vol["filename"]]
        row_pat = re.compile(rf"/{re.escape(vol['filename'])}\)\s*\|\s*[^|\n]+\|\s*{vkb} KB\s*\|")
        if not row_pat.search(kp_doc):
            errors.append(f"docs/knowledge-packs.md row KB mismatch for {vol['filename']} (expected {vkb} KB on same row)")
    if f"/{OMNIBUS_FILE.name}) (`{omni_kb} KB`, 1 file)" not in kp_doc:
        errors.append(f"docs/knowledge-packs.md KB mismatch for omnibus (expected `{omni_kb} KB`)")
    if f"/index.md) (`{idx_kb} KB`)" not in kp_doc or f"/log.md) (`{log_kb} KB`)" not in kp_doc:
        errors.append(f"docs/knowledge-packs.md index.md/log.md KB mismatch (expected `{idx_kb} KB` / `{log_kb} KB`)")

    # Cross-doc version and aggregate KB checks
    doc_expectations: dict[str, list[str]] = {
        "README.md": [
            f"status-v{canon_ver}_release",
            f"Guide to Game Theory (v{canon_ver})",
            f"Version **{canon_ver}** (`{release_date}`",
            f"{comp_total_kb} KB",
            f"{rep_total_kb} KB",
            f"{omni_kb} KB",
            f"{vol_min_kb} KB – {vol_max_kb} KB",
            f"{rep_min_kb} KB – {rep_max_kb} KB",
        ],
        "STATUS.md": [
            f"is at **v{canon_ver}**",
            f"Version: **{canon_ver}**",
            f"Release date: **{release_date}**",
            f"`{rep_total_kb} KB`",
            f"`{comp_total_kb} KB`",
            f"`{omni_kb} KB`",
        ],
        "SUPPORT.md": [
            f"(**v{canon_ver}**",
        ],
        "MANIFEST.md": [
            f"- Version: {canon_ver}",
            f"- Release date: {release_date}",
            f"`{rep_total_kb} KB`",
            f"`{comp_total_kb} KB`",
            f"`{omni_kb} KB`",
            f"`{idx_kb} KB`",
            f"`{log_kb} KB`",
        ],
        "knowledge-packs/README.md": [
            f"{rep_total_kb} KB",
            f"{comp_total_kb} KB",
            f"{omni_kb} KB",
        ],
        "docs/index.md": [
            f"**v{canon_ver}**",
            f"**Version:** {canon_ver} (`{release_date}`",
            f"{comp_total_kb} KB",
            f"{rep_total_kb} KB",
            f"{omni_kb} KB",
        ],
        "docs/how-to-use-this-canon.md": [
            f"Guide to Game Theory (v{canon_ver})",
            f"`canon_version`: `{canon_ver}`",
            f"`release_date`: `{release_date}`",
            f"{comp_total_kb} KB",
            f"{rep_total_kb} KB",
            f"{omni_kb} KB",
        ],
    }
    for rel_doc, required_snippets in doc_expectations.items():
        text = (REPO_ROOT / rel_doc).read_text(encoding="utf-8")
        for snippet in required_snippets:
            if snippet not in text:
                errors.append(f"{rel_doc} missing expected version/KB marker {snippet!r}")

    # Row-bound KB check in MANIFEST.md too
    manifest_md = (REPO_ROOT / "MANIFEST.md").read_text(encoding="utf-8")
    for code, rep in reports.items():
        kb = rep_kbs[code]
        if f"`knowledge-packs/by-report/{rep['filename']}` (`{kb} KB`)" not in manifest_md:
            errors.append(f"MANIFEST.md KB mismatch for Report {code} (expected `{kb} KB`)")
    for vol in VOLUMES:
        vkb = vol_kbs[vol["filename"]]
        if f"`knowledge-packs/compiled-packs/{vol['filename']}` (`{vkb} KB`)" not in manifest_md:
            errors.append(f"MANIFEST.md KB mismatch for {vol['filename']} (expected `{vkb} KB`)")


    # Professional AI/web standards checks (llms.txt, AGENTS.md, context7.json, .zenodo.json, robots.txt, sitemap, JSON-LD, CI)
    for req_std in ("AGENTS.md", "context7.json", ".zenodo.json", "docs/llms.txt", "docs/robots.txt", ".github/workflows/verify-canon.yml"):
        if not (REPO_ROOT / req_std).is_file():
            errors.append(f"Missing required standard artifact: {req_std}")
    if (REPO_ROOT / "context7.json").is_file():
        try:
            c7_data = json.loads((REPO_ROOT / "context7.json").read_text(encoding="utf-8"))
            if c7_data.get("$schema") != "https://context7.com/schema/context7.json":
                errors.append("context7.json missing official $schema URL")
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid context7.json: {exc}")
    if (REPO_ROOT / ".zenodo.json").is_file():
        try:
            z_data = json.loads((REPO_ROOT / ".zenodo.json").read_text(encoding="utf-8"))
            if z_data.get("license") != "cc-by-4.0" or z_data.get("upload_type") != "dataset":
                errors.append(".zenodo.json license/upload_type mismatch")
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid .zenodo.json: {exc}")
    if (REPO_ROOT / "docs/llms.txt").is_file():
        llms_txt = (REPO_ROOT / "docs/llms.txt").read_text(encoding="utf-8")
        if canon_ver not in llms_txt or "index.md" not in llms_txt:
            errors.append("docs/llms.txt missing current version or OKF index.md pointer")
        prev_pos = -1
        for rep_code in sorted(reports.keys()):
            fn = reports[rep_code]["filename"]
            pos = llms_txt.find(fn)
            if pos < 0:
                errors.append(f"docs/llms.txt missing canonical report {fn}")
            elif pos < prev_pos:
                errors.append(f"docs/llms.txt report {fn} out of canonical order")
            else:
                prev_pos = pos
    if (REPO_ROOT / "docs/robots.txt").is_file():
        if "Sitemap:" not in (REPO_ROOT / "docs/robots.txt").read_text(encoding="utf-8"):
            errors.append("docs/robots.txt missing Sitemap directive")
    if (REPO_ROOT / "docs/_config.yml").is_file():
        if "jekyll-sitemap" not in (REPO_ROOT / "docs/_config.yml").read_text(encoding="utf-8"):
            errors.append("docs/_config.yml missing jekyll-sitemap plugin")
    if (REPO_ROOT / "docs/_layouts/default.html").is_file():
        lay_txt = (REPO_ROOT / "docs/_layouts/default.html").read_text(encoding="utf-8")
        m_ld = re.search(r'<script type="application/ld\+json">\s*([\s\S]*?)\s*</script>', lay_txt)
        if not m_ld:
            errors.append("docs/_layouts/default.html missing application/ld+json block")
        else:
            try:
                ld_obj = json.loads(m_ld.group(1))
                if ld_obj.get("@type") != "Dataset" or ld_obj.get("version") != canon_ver or ld_obj.get("dateModified") != release_date:
                    errors.append("docs/_layouts/default.html JSON-LD @type/version/dateModified mismatch")
            except json.JSONDecodeError as exc:
                errors.append(f"Invalid JSON-LD in docs/_layouts/default.html: {exc}")

    if errors:
        print(f"VERIFICATION FAILED ({len(errors)} error(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1

    rep_bytes = sum(r["path"].stat().st_size for r in reports.values())
    comp_bytes = sum((COMPILED_DIR / v["filename"]).stat().st_size for v in VOLUMES)
    omni_bytes = OMNIBUS_FILE.stat().st_size
    print(
        f"VERIFICATION PASSED: 12 source reports ({rep_bytes:,}B / {rep_total_kb} KB), "
        f"4 compiled packs ({comp_bytes:,}B / {comp_total_kb} KB), "
        f"1 omnibus ({omni_bytes:,}B / {omni_kb} KB), 0 CRLF, 0 broken links, 0 parity drift."
    )
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build and verify Stunspot's Guide to Game Theory.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--build", action="store_true", help="Regenerate index.md, compiled packs, and omnibus")
    group.add_argument("--check", action="store_true", help="Verify parity, links, LF line endings, and OKF basics")
    args = parser.parse_args(argv)
    if args.build:
        build_all()
        return 0
    return check_all()


if __name__ == "__main__":
    sys.exit(main())
