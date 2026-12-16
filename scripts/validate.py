#!/usr/bin/env python3
"""Validate data/cases.json, Markdown links/anchors, and README/README.zh-CN parity."""

from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
VALID_STATUSES = {"replicated", "measured", "single_clip", "disputed", "miss", "same_wave"}
STATUS_MARKS = {
    "replicated": "✅",
    "measured": "📊",
    "single_clip": "🎬",
    "disputed": "⚠️",
    "miss": "❌",
}


def github_heading_slug(text: str) -> str:
    slug = text.strip().lower()
    slug = re.sub(r"[^\w\s-]", "", slug)
    slug = re.sub(r"\s+", "-", slug)
    return slug


def collect_anchors(md_path: pathlib.Path) -> set[str]:
    text = md_path.read_text(encoding="utf-8")
    anchors = set(re.findall(r'<a\s+id=["\']([^"\']+)["\']', text))
    for line in text.splitlines():
        m = re.match(r"^#{1,6}\s+(.+)$", line)
        if m:
            anchors.add(github_heading_slug(m.group(1)))
    return anchors


def check_local_links(md_path: pathlib.Path, errors: list[str]) -> None:
    text = md_path.read_text(encoding="utf-8")
    # Match markdown links and images
    for target in re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", text):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if target.startswith("#"):
            anchor = target[1:]
            if anchor not in collect_anchors(md_path):
                errors.append(f"{md_path.relative_to(ROOT)}: broken self-anchor #{anchor}")
            continue
        if target.startswith("../../issues"):
            continue
        path_part, _, anchor = target.partition("#")
        resolved = (md_path.parent / path_part).resolve()
        if not resolved.exists():
            errors.append(f"{md_path.relative_to(ROOT)}: missing target {target}")
            continue
        if anchor and resolved.is_file() and resolved.suffix == ".md":
            if anchor not in collect_anchors(resolved):
                errors.append(f"{md_path.relative_to(ROOT)}: broken anchor #{anchor} in {path_part}")


def main() -> int:
    errors: list[str] = []

    data_path = ROOT / "data" / "cases.json"
    data = json.loads(data_path.read_text(encoding="utf-8"))

    cat_ids = {c["id"] for c in data["categories"]}
    for cat in data["categories"]:
        if not (ROOT / cat["file"]).exists():
            errors.append(f"Missing category page: {cat['file']}")

    seen_ids: set[str] = set()
    for case in data["cases"]:
        cid = case["id"]
        if cid in seen_ids:
            errors.append(f"Duplicate case id: {cid}")
        seen_ids.add(cid)
        if case["category"] not in cat_ids:
            errors.append(f"Unknown category {case['category']} on {cid}")
        if case["status"] not in VALID_STATUSES:
            errors.append(f"Invalid status {case['status']} on {cid}")
        expected_mark = STATUS_MARKS.get(case["status"])
        if expected_mark and case["mark"] != expected_mark:
            errors.append(f"Mark mismatch on {cid}: got {case['mark']}, expected {expected_mark}")
        if "vertexaisearch.cloud.google.com" in json.dumps(case):
            errors.append(f"Unresolved vertexaisearch URL in {cid}")

    # Check all markdown files
    md_files = [
        ROOT / "README.md",
        ROOT / "README.zh-CN.md",
        ROOT / "CONTRIBUTING.md",
        *sorted((ROOT / "cases").glob("*.md")),
        *sorted((ROOT / "assets").rglob("*.md")),
    ]
    for md in md_files:
        txt = md.read_text(encoding="utf-8")
        if "vertexaisearch.cloud.google.com" in txt:
            errors.append(f"Unresolved vertexaisearch URL in {md.relative_to(ROOT)}")
        check_local_links(md, errors)

    # Check README.md vs README.zh-CN.md parity
    en = (ROOT / "README.md").read_text(encoding="utf-8")
    zh = (ROOT / "README.zh-CN.md").read_text(encoding="utf-8")
    en_urls = set(re.findall(r"https?://[^\s\)\]>]+", en))
    zh_urls = set(re.findall(r"https?://[^\s\)\]>]+", zh))
    if en_urls != zh_urls:
        errors.append(f"EN/ZH URL mismatch: EN-only={en_urls - zh_urls}, ZH-only={zh_urls - en_urls}")

    en_rows = [l for l in en.splitlines() if l.startswith("| ") and not l.startswith("|---")]
    zh_rows = [l for l in zh.splitlines() if l.startswith("| ") and not l.startswith("|---")]
    if len(en_rows) != len(zh_rows):
        errors.append(f"EN/ZH table row count mismatch: EN={len(en_rows)} vs ZH={len(zh_rows)}")

    # Verify every URL in data/cases.json appears in README.md or cases/*.md
    all_md_text = en + "\n" + "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "cases").glob("*.md"))
    all_md_urls = set(re.findall(r"https?://[^\s\)\]>]+", all_md_text))
    json_urls = set(re.findall(r"https?://[^\s\"<>]+", json.dumps(data)))
    missing_from_md = json_urls - all_md_urls
    if missing_from_md:
        errors.append(f"URLs in data/cases.json missing from Markdown: {sorted(missing_from_md)}")

    if errors:
        for e in errors:
            print("ERROR:", e, file=sys.stderr)
        return 1

    print(
        f"Validation OK: {len(data['cases'])} cases, {len(data['coverage'])} coverage links, "
        f"{len(data['papers'])} papers, {len(json_urls)} unique external URLs, "
        f"{len(en_rows)} README table rows (EN/ZH parity verified)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
