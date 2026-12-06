"""Run Kate's archived training and test scripts in a new workspace."""

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEVELOPMENT = ROOT / "data/processed/next_day/development"
KATE = ROOT / "work/kate"
ORIGINAL_ROOT = "Path('/content') if Path('/content').exists() else Path('/mnt/data')"


def verified_bytes(path, expected, *, normalize_lf=False):
    source = path.read_bytes()
    if normalize_lf and hashlib.sha256(source).hexdigest() != expected:
        source = source.replace(b"\r\n", b"\n")
    if hashlib.sha256(source).hexdigest() != expected:
        raise ValueError(f"SHA-256 mismatch for {path}")
    return source


def reproduce(directory):
    manifest_bytes = (DEVELOPMENT / "manifest.json").read_bytes()
    manifest = json.loads(manifest_bytes)
    raw_csv = ROOT / manifest["source_csv"]
    directory.mkdir(parents=True, exist_ok=False)
    (directory / "manifest.json").write_bytes(manifest_bytes)
    (directory / raw_csv.name).write_bytes(verified_bytes(raw_csv, manifest["source_sha256"]))
    for name, entry in manifest["files"].items():
        contents = verified_bytes(DEVELOPMENT / name, entry["sha256"], normalize_lf=True)
        (directory / name).write_bytes(contents)

    for original in (KATE / "training/train.py", KATE / "evaluation/final_evaluation.py"):
        script = original.read_text(encoding="utf-8")
        if script.count(ORIGINAL_ROOT) != 1:
            raise ValueError(f"Unexpected workspace declaration in {original}")
        script = script.replace(ORIGINAL_ROOT, f"Path({str(directory)!r})")
        staged = directory / original.name
        staged.write_text(script, encoding="utf-8", newline="\n")
        subprocess.run([sys.executable, "-B", str(staged)], cwd=directory, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, type=Path, help="New workspace directory")
    reproduce(parser.parse_args().output_dir.resolve())
