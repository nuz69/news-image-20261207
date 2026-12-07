#!/usr/bin/env python3
import argparse
import hashlib
import os
from pathlib import Path

EXPECTED_HASH = "6f86117aff1a42efaa210ead2820971e545ff86c3351c3706811489e11c8fc02"

def main():
    parser = argparse.ArgumentParser(description="Copy and verify entry.png for make.fun competition.")
    parser.add_argument("--output-dir", help="Override output directory")
    args = parser.parse_args()

    # 1. Resolve source path relative to script's own location
    script_dir = Path(__file__).resolve().parent
    source_path = script_dir / "entry.png"

    # 2. Raise FileNotFoundError if source is missing
    if not source_path.is_file():
        raise FileNotFoundError(f"Source file not found: {source_path}")

    # Read source bytes and compute source SHA-256 hash
    source_bytes = source_path.read_bytes()
    source_size = len(source_bytes)

    # Validate PNG magic signature (89 50 4E 47 0D 0A 1A 0A)
    PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
    if not source_bytes.startswith(PNG_SIGNATURE):
        raise RuntimeError(f"Source file is not a valid PNG (invalid magic signature): {source_path}")

    source_hash = hashlib.sha256(source_bytes).hexdigest()

    # 4. Verify source hash equals expected hash
    if source_hash != EXPECTED_HASH:
        raise RuntimeError(
            f"Source hash mismatch! Expected {EXPECTED_HASH}, got {source_hash}"
        )

    # 3. Determine output destination
    if args.output_dir:
        output_dir = Path(args.output_dir)
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    else:
        output_dir = Path("/output")

    dest_path = output_dir / "entry.png"

    # Ensure output directory exists
    output_dir.mkdir(parents=True, exist_ok=True)

    # Copy bytes verbatim
    dest_path.write_bytes(source_bytes)

    # 4. Verify destination file exists and compute its hash
    if not dest_path.is_file():
        raise RuntimeError(f"Destination file was not created: {dest_path}")

    dest_bytes = dest_path.read_bytes()
    dest_hash = hashlib.sha256(dest_bytes).hexdigest()

    if source_hash != dest_hash:
        raise RuntimeError(
            f"Hash verification failed between source ({source_hash}) and destination ({dest_hash})"
        )

    # 5. Print confirmation line
    print(f"Successfully copied {source_path} to {dest_path} | SHA-256: {dest_hash} | Size: {source_size} bytes")

if __name__ == "__main__":
    main()
