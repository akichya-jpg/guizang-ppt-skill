#!/usr/bin/env python3
"""Copy selected local 3D icons into a generated deck's images/icons/3d directory."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "assets" / "3d-icons.manifest.json"
ICON_DIR = ROOT / "assets" / "3d-icons"


def load_manifest(path: Path = MANIFEST_PATH) -> dict[str, Any]:
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(manifest, dict) or not isinstance(manifest.get("items"), list):
        raise ValueError("3D icon manifest must contain an items array")
    return manifest


def index_manifest(manifest: dict[str, Any]) -> dict[str, dict[str, Any]]:
    index: dict[str, dict[str, Any]] = {}
    for item in manifest["items"]:
        if not isinstance(item, dict):
            continue
        for key in ["id", "name", "fileName"]:
            value = item.get(key)
            if isinstance(value, str) and value:
                index[value] = item
    return index


def icons_from_html(path: Path) -> list[str]:
    html = path.read_text(encoding="utf-8")
    visual_ids = re.findall(r'\bdata-visual-id="([^"]+)"', html)
    src_files = [
        Path(match).name
        for match in re.findall(r'\bsrc="images/icons/3d/([^"]+)"', html)
    ]
    return list(dict.fromkeys([*visual_ids, *src_files]))


def copy_icon(item: dict[str, Any], deck_dir: Path) -> Path:
    file_name = str(item.get("fileName") or "")
    if not file_name:
        raise ValueError("Manifest item is missing fileName")
    source = ICON_DIR / file_name
    if not source.exists():
        raise FileNotFoundError(f"Missing local 3D icon: {source}")
    target_dir = deck_dir / "images" / "icons" / "3d"
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / file_name
    shutil.copy2(source, target)
    return target


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("deck_dir", help="Deck output directory, for example output/my-deck")
    parser.add_argument("--icon", action="append", default=[], help="3D icon id, name, or fileName to copy")
    parser.add_argument("--from-html", help="Read data-visual-id and images/icons/3d src values from an HTML file")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    deck_dir = Path(args.deck_dir)
    manifest = load_manifest()
    index = index_manifest(manifest)
    requested = list(args.icon)

    if args.from_html:
        requested.extend(icons_from_html(Path(args.from_html)))
    requested = list(dict.fromkeys(requested))

    if not requested:
        print("No 3D icons requested.")
        return 0

    copied = []
    errors = []
    seen_files = set()
    for key in requested:
        item = index.get(key)
        if not item:
            errors.append(f"No manifest item for {key}")
            continue
        file_name = str(item.get("fileName") or "")
        if file_name in seen_files:
            continue
        seen_files.add(file_name)
        try:
            copied.append(str(copy_icon(item, deck_dir)))
        except (OSError, ValueError) as exc:
            errors.append(str(exc))

    if errors:
        print("Failed to prepare deck assets:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(json.dumps({"deck_dir": str(deck_dir), "copied": copied}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
