#!/usr/bin/env python3
"""Copy the Fridge at 3 A.M. entry image to the output directory."""

import os
import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024


def validate_png(source: Path) -> tuple[int, int]:
    """Check existence, PNG signature, file size, and IHDR dimensions."""
    if not source.is_file():
        raise FileNotFoundError(f"Source image not found: {source}")
    size = source.stat().st_size
    if size > MAX_BYTES:
        raise ValueError(f"Image is {size} bytes; limit is {MAX_BYTES} bytes")
    with source.open("rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != PNG_SIGNATURE:
        raise ValueError("Source file does not have a valid PNG signature")
    if header[12:16] != b"IHDR":
        raise ValueError("PNG is missing its IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if width == 0 or height == 0:
        raise ValueError(f"Invalid PNG dimensions: {width}x{height}")
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(
            f"Image is {width}x{height}; limit is "
            f"{MAX_DIMENSION}x{MAX_DIMENSION}"
        )
    return width, height


def main() -> None:
    source = Path(__file__).resolve().parent / "fridge-3am.png"
    try:
        width, height = validate_png(source)
    except (FileNotFoundError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        raise SystemExit(1) from error
    print(f"Validated {source.name}: {width}x{height} PNG")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(f"Wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
