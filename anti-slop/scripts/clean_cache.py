from __future__ import annotations

import argparse
import shutil
from pathlib import Path

CACHE_DIRS = {
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".parcel-cache",
    ".turbo",
    ".eslintcache",
}
CACHE_SUFFIXES = {".pyc", ".pyo"}
SKIP_DIRS = {".git", "node_modules", ".venv", "venv"}


def clean_caches(root: Path, dry_run: bool = False) -> list[Path]:
    removed: list[Path] = []
    if not root.exists():
        return removed

    for item in sorted(root.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        if any(part in SKIP_DIRS for part in item.parts):
            continue
        if item.is_dir() and item.name in CACHE_DIRS:
            removed.append(item)
            if not dry_run:
                shutil.rmtree(item, ignore_errors=True)
        elif item.is_file() and (item.suffix in CACHE_SUFFIXES or item.name == ".eslintcache"):
            removed.append(item)
            if not dry_run:
                item.unlink(missing_ok=True)

    return removed


def main() -> int:
    parser = argparse.ArgumentParser(description="Remove leftover Python/JS verification caches safely.")
    parser.add_argument("target", nargs="?", default=".", help="Target directory to clean (default: current directory)")
    parser.add_argument("--dry-run", action="store_true", help="List cache targets without deleting them")
    args = parser.parse_args()

    root = Path(args.target).resolve()
    targets = clean_caches(root, dry_run=args.dry_run)
    action = "Would remove" if args.dry_run else "Removed"
    for path in targets:
        print(f"{action}: {path}")
    print(f"Done. {len(targets)} cache item(s) processed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
