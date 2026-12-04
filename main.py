"""THE DAYMARK - Thursday 3 December 2026, final front page (v12).

The finished page is committed in this repository as entry.png.
This program's whole job is to deliver that file, byte for byte,
to the output path the grader reads - the same bytes on every run.

The page itself: 34 stories from Thursday 3 December 2026, thirteen
of them pictured, drawn and laid out by the build pipeline in the
author's workspace and committed here as a single PNG.
"""

import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
TARGET = Path("/output/entry.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)


def png_size(data: bytes) -> tuple[int, int]:
    """Width and height from the IHDR chunk of a PNG byte string."""
    if data[12:16] != b"IHDR":
        raise SystemExit("entry image has no IHDR chunk")
    return struct.unpack(">II", data[16:24])


def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit(f"entry image missing from repository: {SOURCE}")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    written = TARGET.read_bytes()
    if written != SOURCE.read_bytes():
        raise SystemExit("copied bytes differ from the committed entry image")
    if not written.startswith(PNG_SIGNATURE):
        raise SystemExit("entry image is not a PNG")
    if png_size(written) != EXPECTED_SIZE:
        raise SystemExit(f"entry image is not {EXPECTED_SIZE[0]}x{EXPECTED_SIZE[1]}")
    print(f"wrote {TARGET} ({len(written)} bytes, verified)")


if __name__ == "__main__":
    main()
