#!/usr/bin/env python3
from __future__ import annotations

import argparse
import shutil
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Reconstruct the TAS-B model directory from GitHub shards.")
    parser.add_argument(
        "--src-dir",
        type=Path,
        default=Path("model"),
        help="Directory that contains the sharded files inside the cloned repository.",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path("msmarco-distilbert-base-tas-b"),
        help="Output directory for the reconstructed model.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    src_dir = args.src_dir.resolve()
    out_dir = args.out_dir.resolve()
    if not src_dir.exists():
        raise SystemExit(f"Missing source directory: {src_dir}")
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    shard_groups: dict[Path, list[Path]] = {}
    for path in sorted(src_dir.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(src_dir)
        marker = ".part-"
        if marker in path.name:
            base_name = path.name.split(marker, 1)[0]
            base_rel = rel.with_name(base_name)
            shard_groups.setdefault(base_rel, []).append(path)
        else:
            target = out_dir / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)

    for rel, parts in sorted(shard_groups.items()):
        target = out_dir / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("wb") as dst:
            for part in sorted(parts):
                dst.write(part.read_bytes())

    print(out_dir)


if __name__ == "__main__":
    main()
