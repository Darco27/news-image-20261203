"""Copy the entry image to the make.fun output directory.

Stdlib only: the grader image is plain Python 3.13, so no third-party
imports. The image itself (entry.png, actually JPEG bytes — the format is
told by its first bytes) lives in this repository next to this script.
"""
import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
SRC = HERE / "entry.png"

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def _jpeg_size(data: bytes) -> tuple[int, int]:
    """Width and height from a JPEG's first frame header, or (0, 0)."""
    at = 2
    while at + 9 <= len(data) and data[at] == 0xFF:
        marker = data[at + 1]
        if marker == 0xFF:
            at += 1
        elif marker in (0x01, *range(0xD0, 0xD9)):
            at += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height = struct.unpack(">H", data[at + 5:at + 7])[0]
            width = struct.unpack(">H", data[at + 7:at + 9])[0]
            return width, height
        elif marker in (0xD9, 0xDA):
            return 0, 0
        else:
            at += 2 + struct.unpack(">H", data[at + 2:at + 4])[0]
    return 0, 0


def _check(data: bytes) -> None:
    """Refuse to ship an image outside the competition's limits."""
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes (max {MAX_BYTES})")
    if data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
        width, height = struct.unpack(">II", data[16:24])
    elif data[:2] == b"\xff\xd8":
        width, height = _jpeg_size(data)
    else:
        raise SystemExit("entry.png is neither PNG nor JPEG")
    if width < 1 or height < 1 or width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(f"entry.png is {width}x{height} (max {MAX_SIDE}x{MAX_SIDE})")


def main() -> None:
    data = SRC.read_bytes()
    _check(data)
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, OUT / "entry.png")


if __name__ == "__main__":
    main()
