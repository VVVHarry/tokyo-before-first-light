#!/usr/bin/env python3
"""Download original media from this project's private releases and check each file."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "docs" / "release-assets.json"


def checksum(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def matches(path, item):
    return (path.is_file() and path.stat().st_size == item["bytes"]
            and checksum(path) == item["sha256"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("selection", choices=("all", "film", "edit"), nargs="?", default="all")
    args = parser.parse_args()
    if not shutil.which("gh"):
        parser.exit(1, "GitHub CLI (gh) is required. You can also download via the Releases page.\n")

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for item in manifest["assets"]:
        if args.selection != "all" and item["group"] != args.selection:
            continue
        destination = ROOT / item["path"]
        if destination.exists():
            if not matches(destination, item):
                parser.exit(1, f"Existing file differs and was kept: {item['path']}\n")
            print(f"Verified existing {item['path']}", flush=True)
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(prefix=".release-", dir=destination.parent) as scratch:
            subprocess.run(
                ["gh", "release", "download", item["tag"], "--repo", manifest["repository"],
                 "--pattern", item["name"], "--dir", scratch],
                check=True,
            )
            payload = Path(scratch) / item["name"]
            if not matches(payload, item):
                parser.exit(1, f"Download failed verification: {item['name']}\n")
            if destination.exists():
                parser.exit(1, f"A file appeared and was kept: {item['path']}\n")
            payload.rename(destination)
            print(f"Downloaded and verified {item['path']}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
