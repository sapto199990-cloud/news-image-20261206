"""Copy the shipped news image to the grader's output file.

This repository enters the make.fun bounty that asks for one image
summing up the world news of Sunday 6 December 2026. The picture
itself lives in entry.png next to this script; running the script
places a byte-for-byte copy at /output/entry.png, the file the
judge is shown.

For a local trial, point MAKEFUN_OUTPUT_DIR at a scratch folder:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

The script relies only on the standard library. A plain file copy
keeps the output deterministic: run it twice and both runs leave
exactly the same bytes behind.
"""

import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PICTURE = ROOT / "entry.png"

BYTE_LIMIT = 1048576
WIDTH_LIMIT = 1024
HEIGHT_LIMIT = 1024


def destination_folder():
    """Where the finished image belongs.

    The grader provides /output. A MAKEFUN_OUTPUT_DIR setting
    overrides it so the entry can be tried out on a workstation.
    """
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(override) if override else Path("/output")


def png_dimensions(blob):
    """Width and height from a PNG header, or None for other data."""
    if len(blob) < 24 or blob[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if blob[12:16] != b"IHDR":
        return None
    return (int.from_bytes(blob[16:20], "big"),
            int.from_bytes(blob[20:24], "big"))


def jpeg_dimensions(blob):
    """Width and height from a JPEG frame header, else None."""
    if len(blob) < 3 or blob[:3] != b"\xff\xd8\xff":
        return None
    cursor = 2
    while cursor + 9 <= len(blob) and blob[cursor] == 0xFF:
        marker = blob[cursor + 1]
        if marker == 0xFF:
            cursor += 1
            continue
        if marker == 0x01 or 0xD0 <= marker <= 0xD8:
            cursor += 2
            continue
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height = int.from_bytes(blob[cursor + 5:cursor + 7], "big")
            width = int.from_bytes(blob[cursor + 7:cursor + 9], "big")
            return width, height
        if marker in (0xD9, 0xDA):
            return None
        cursor += 2 + int.from_bytes(blob[cursor + 2:cursor + 4], "big")
    return None


def image_dimensions(blob):
    """Pixel size of PNG or JPEG bytes; None when unreadable."""
    found = png_dimensions(blob)
    return found if found is not None else jpeg_dimensions(blob)


def limit_violations(blob):
    """Gate limits this picture breaks, as short readable lines."""
    notes = []
    if len(blob) > BYTE_LIMIT:
        notes.append("picture cap: entry.png is %d bytes (max %d)"
                     % (len(blob), BYTE_LIMIT))
    dims = image_dimensions(blob)
    if dims is None:
        notes.append("picture: entry.png is neither a PNG nor a JPEG "
                     "whose size can be read")
    elif dims[0] > WIDTH_LIMIT or dims[1] > HEIGHT_LIMIT:
        notes.append("picture cap: entry.png is %dx%d pixels "
                     "(max %dx%d)"
                     % (dims[0], dims[1], WIDTH_LIMIT, HEIGHT_LIMIT))
    elif dims[0] < 1 or dims[1] < 1:
        notes.append("picture cap: entry.png is %dx%d pixels (min 1x1)"
                     % dims)
    return notes


def report(blob, notes):
    """Explain on stderr why the gate would refuse the picture."""
    dims = image_dimensions(blob)
    facts = "%d bytes" % len(blob)
    if dims is not None:
        facts += ", %dx%d pixels" % dims
    word = "reason" if len(notes) == 1 else "reasons"
    print("main.py: copied entry.png (%s), but the gate refuses it "
          "(%d %s):" % (facts, len(notes), word), file=sys.stderr)
    for note in notes:
        print("  " + note, file=sys.stderr)


def run():
    """Ship entry.png to the output folder; warn past gate limits."""
    if not PICTURE.is_file():
        print("main.py: entry.png is missing beside main.py; "
              "the repository must ship the entry image",
              file=sys.stderr)
        return 1
    blob = PICTURE.read_bytes()
    folder = destination_folder()
    folder.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PICTURE, folder / "entry.png")
    notes = limit_violations(blob)
    if notes:
        report(blob, notes)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
