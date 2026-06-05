#!/usr/bin/env python3
"""Resolve semantic 3D icon queries against assets/3d-icons.manifest.json."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "assets" / "3d-icons.manifest.json"
ICON_DIR = ROOT / "assets" / "3d-icons"


class AssetResolveError(Exception):
    """Raised when a manifest cannot be read or queried."""


def load_manifest(path: Path = MANIFEST_PATH) -> dict[str, Any]:
    if not path.exists():
        raise AssetResolveError(f"3D icon manifest not found: {path}")
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssetResolveError(f"Invalid 3D icon manifest: {exc}") from exc
    if not isinstance(manifest, dict) or not isinstance(manifest.get("items"), list):
        raise AssetResolveError("3D icon manifest must contain an items array")
    return manifest


def terms(value: str) -> list[str]:
    parts = [part for part in re.split(r"[\s,，/|;；:：]+", value.strip()) if part]
    if len(value) >= 2:
        parts.extend(value[index:index + 2] for index in range(len(value) - 1))
    return list(dict.fromkeys(parts))


def item_text(item: dict[str, Any]) -> str:
    fields: list[str] = []
    for key in ["id", "name", "fileName", "category", "description"]:
        value = item.get(key)
        if isinstance(value, str):
            fields.append(value)
    for key in ["tags", "scenes"]:
        values = item.get(key)
        if isinstance(values, list):
            fields.extend(str(value) for value in values)
    return " ".join(fields)


def score_item(query: str, item: dict[str, Any]) -> int:
    query_text = query.strip()
    if not query_text:
        return 0
    text = item_text(item)
    score = 0

    for key in ["id", "name"]:
        if item.get(key) == query_text:
            score += 120
    if query_text in text:
        score += 60

    for value in item.get("tags", []):
        value = str(value)
        if value and (value in query_text or query_text in value):
            score += 35
    for value in item.get("scenes", []):
        value = str(value)
        if value and (value in query_text or query_text in value):
            score += 25

    for term in terms(query_text):
        if len(term) >= 2 and term in text:
            score += 3
    return score


def with_paths(item: dict[str, Any], score: int, query: str) -> dict[str, Any]:
    file_name = str(item.get("fileName") or "")
    local_path = str(item.get("localPath") or f"3d-icons/{file_name}")
    source_path = ICON_DIR / file_name
    return {
        "query": query,
        "miss": False,
        "asset_id": str(item.get("id") or item.get("name") or query),
        "name": str(item.get("name") or item.get("id") or query),
        "fileName": file_name,
        "localPath": local_path,
        "sourcePath": str(source_path),
        "exists": source_path.exists(),
        "category": str(item.get("category") or ""),
        "score": score,
    }


def resolve_asset(query: str, manifest_path: Path = MANIFEST_PATH, min_score: int = 20) -> dict[str, Any] | None:
    manifest = load_manifest(manifest_path)
    best: tuple[int, dict[str, Any] | None] = (0, None)
    for item in manifest["items"]:
        if not isinstance(item, dict):
            continue
        score = score_item(query, item)
        if score > best[0]:
            best = (score, item)

    if best[0] < min_score or best[1] is None:
        return None
    return with_paths(best[1], best[0], query)


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="Semantic query, for example: 大模型 / 风险监测 / 复习题")
    parser.add_argument("--manifest", default=str(MANIFEST_PATH), help="Path to 3D icon manifest")
    parser.add_argument("--min-score", type=int, default=20, help="Minimum score to count as a match")
    parser.add_argument("--allow-miss", action="store_true", help="Return success with a miss payload")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    try:
        resolved = resolve_asset(args.query, Path(args.manifest), args.min_score)
    except AssetResolveError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if resolved is None:
        print(json.dumps({"query": args.query, "miss": True}, ensure_ascii=False, indent=2))
        return 0 if args.allow_miss else 2

    print(json.dumps(resolved, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
