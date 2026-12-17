#!/usr/bin/env python3
"""Validate the dimensions and required files for each extension's artwork."""

from pathlib import Path
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
EXPECTED = {"logo.png": (128, 128), "background.png": (1200, 260)}


def png_dimensions(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    if len(data) < 24 or data[:8] != b"\\x89PNG\\r\\n\\x1a\\n" or data[12:16] != b"IHDR":
        raise ValueError(f"{path}: not a valid PNG")
    return struct.unpack(">II", data[16:24])


def main() -> int:
    folders = sorted(path for path in ASSETS.iterdir() if path.is_dir())
    if not folders:
        print("No extension asset folders found", file=sys.stderr)
        return 1
    errors = []
    for folder in folders:
        for filename, expected in EXPECTED.items():
            path = folder / filename
            if not path.is_file():
                errors.append(f"{path.relative_to(ROOT)}: required artwork is missing")
                continue
            try:
                actual = png_dimensions(path)
            except (OSError, ValueError) as error:
                errors.append(str(error))
                continue
            if actual != expected:
                errors.append(
                    f"{path.relative_to(ROOT)}: expected {expected[0]}x{expected[1]}, "
                    f"got {actual[0]}x{actual[1]}"
                )
    if errors:
        print("\\n".join(errors), file=sys.stderr)
        return 1
    print(f"Validated logo and background sizes for {len(folders)} extensions.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
