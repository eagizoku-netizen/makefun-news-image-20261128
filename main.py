#!/usr/bin/env python3
"""Validate news.png (PNG, 1024x1024, at most 1 MiB) and copy it to the
output directory as entry.png.

Usage: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
Only the standard library is used.
"""
import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "news.png")
MAX_BYTES = 1048576
MAX_DIM = 1024


def check_png(path):
    with open(path, "rb") as f:
        data = f.read()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"too large: {len(data)} bytes > {MAX_BYTES}")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("not a PNG file")
    # Parse IHDR and verify every chunk's CRC.
    pos = 8
    width = height = None
    while pos < len(data):
        if pos + 8 > len(data):
            raise SystemExit("truncated chunk header")
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        ctype = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            raise SystemExit(f"truncated chunk {ctype!r}")
        crc_stored = struct.unpack(">I", data[end - 4:end])[0]
        crc_actual = zlib.crc32(ctype + data[pos + 8:pos + 8 + length]) & 0xFFFFFFFF
        if crc_stored != crc_actual:
            raise SystemExit(f"bad CRC in chunk {ctype!r}")
        if ctype == b"IHDR":
            width, height = struct.unpack(">II", data[pos + 8:pos + 16])
        pos = end
        if ctype == b"IEND":
            break
    if width is None:
        raise SystemExit("missing IHDR")
    if width > MAX_DIM or height > MAX_DIM:
        raise SystemExit(f"too big: {width}x{height} > {MAX_DIM}x{MAX_DIM}")
    if pos != len(data):
        raise SystemExit("trailing data after IEND")
    return width, height, len(data)


def main():
    width, height, size = check_png(SRC)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./out")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    print(f"OK: {SRC} is {width}x{height} PNG, {size} bytes "
          f"(<= {MAX_BYTES}); copied to {dest}")


if __name__ == "__main__":
    main()
