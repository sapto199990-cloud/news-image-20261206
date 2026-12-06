"""Entry program for the make.fun bounty news-image-20261206.

The image for this entry is the entry.png shipped beside this file.
Running the program copies that image to /output/entry.png, which is
the file the judge sees. Outside the grader container, the
MAKEFUN_OUTPUT_DIR environment variable stands in for /output so the
entry can be exercised locally:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

Only the Python standard library is used, and the copy is a plain
byte-for-byte copy, so two runs always write identical bytes.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE_IMAGE = HERE / "entry.png"
MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def output_directory():
    """Return the directory the entry image must be written to."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def png_size(data):
    """Return (width, height) for PNG bytes, or None when not a PNG."""
    signature = b"\x89PNG\r\n\x1a\n"
    if len(data) < 24 or not data.startswith(signature):
        return None
    if data[12:16] != b"IHDR":
        return None
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def jpeg_size(data):
    """Return (width, height) for JPEG bytes, or None when not a JPEG."""
    if len(data) < 3 or data[0:3] != b"\xff\xd8\xff":
        return None
    index = 2
    while index + 9 <= len(data) and data[index] == 0xFF:
        marker = data[index + 1]
        if marker == 0xFF:
            index += 1
        elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
            index += 2
        elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            height = int.from_bytes(data[index + 5:index + 7], "big")
            width = int.from_bytes(data[index + 7:index + 9], "big")
            return width, height
        elif marker in (0xD9, 0xDA):
            return None
        else:
            index += 2 + int.from_bytes(data[index + 2:index + 4], "big")
    return None


def picture_size(data):
    """Return the pixel size of PNG or JPEG bytes, or None."""
    return png_size(data) or jpeg_size(data)


def gate_problems(data):
    """List the gate limits the picture bytes are past, if any."""
    problems = []
    if len(data) > MAX_BYTES:
        problems.append(
            "picture cap: entry.png is %d bytes (max %d)"
            % (len(data), MAX_BYTES)
        )
    size = picture_size(data)
    if size is None:
        problems.append(
            "picture: entry.png is neither a PNG nor a JPEG "
            "whose size can be read"
        )
    elif size[0] > MAX_WIDTH or size[1] > MAX_HEIGHT:
        problems.append(
            "picture cap: entry.png is %dx%d pixels (max %dx%d)"
            % (size[0], size[1], MAX_WIDTH, MAX_HEIGHT)
        )
    elif size[0] < 1 or size[1] < 1:
        problems.append(
            "picture cap: entry.png is %dx%d pixels (min 1x1)"
            % (size[0], size[1])
        )
    return problems


def main():
    """Copy the shipped entry image to the output directory."""
    if not SOURCE_IMAGE.is_file():
        print(
            "main.py: entry.png is missing beside main.py; "
            "the repository must ship the entry image",
            file=sys.stderr,
        )
        return 1
    data = SOURCE_IMAGE.read_bytes()
    destination_dir = output_directory()
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / "entry.png"
    shutil.copyfile(SOURCE_IMAGE, destination)
    problems = gate_problems(data)
    if problems:
        size = picture_size(data)
        facts = "%d bytes" % len(data)
        if size is not None:
            facts += ", %dx%d pixels" % size
        print(
            "main.py: copied entry.png (%s), but the gate refuses "
            "it (%d %s):"
            % (facts, len(problems),
               "reason" if len(problems) == 1 else "reasons"),
            file=sys.stderr,
        )
        for problem in problems:
            print("  " + problem, file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
