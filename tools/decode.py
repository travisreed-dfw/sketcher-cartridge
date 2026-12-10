#!/usr/bin/env python3
"""Reads a smART Sketcher 2.0 cartridge image and writes its pictures as PNG files.
For looking at a cartridge you own. The drawings belong to the toy's maker."""
import struct, sys, zlib
from pathlib import Path

S = 512
W, H = 160, 128

def png(path, rgb, w, h):
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))
    raw = b"".join(b"\x00" + rgb[y * w * 3:(y + 1) * w * 3] for y in range(h))
    Path(path).write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
                           + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))

def rgb_row(row):
    out = bytearray()
    for i in range(0, 320, 2):
        v = (row[i] << 8) | row[i + 1]
        r, g, b = (v >> 11) & 31, (v >> 5) & 63, v & 31
        out += bytes(((r << 3) | (r >> 2), (g << 2) | (g >> 4), (b << 3) | (b >> 2)))
    return bytes(out)

def is_row(b):
    return b[:2] == b"\x00\x00" and b[322:].count(0) == 190 and b.count(0) != S

def is_header(b):
    return b[0] == 0 and b[1] != 0 and b[2:].count(0) == 510

def lessons(d):
    """Yields (lesson number, step count, [full pictures as RGB bytes]).
    A lesson is a header block (its step count) followed by full pictures, one row
    per block, with animation records in between. A lesson ends at the next header."""
    n = len(d) // S
    headers = [s for s in range(1, n) if is_header(d[s * S:(s + 1) * S])]
    # A real header is followed straight away by a picture.
    headers = [s for s in headers if is_row(d[(s + 1) * S:(s + 2) * S])]
    for lesson, start in enumerate(headers, 1):
        end = headers[lesson] if lesson < len(headers) else n
        pictures, rows = [], []
        for sector in range(start + 1, end):
            b = d[sector * S:(sector + 1) * S]
            if is_row(b):
                rows.append(rgb_row(b[2:322]))
                if len(rows) == H:
                    pictures.append(b"".join(rows)); rows = []
            else:
                rows = []
        yield lesson, d[start * S + 1], pictures

if __name__ == "__main__":
    image, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    d = image.read_bytes()
    for lesson, steps, pictures in lessons(d):
        print(f"lesson {lesson}: {steps} steps, {len(pictures)} pictures")
        for i, rgb in enumerate(pictures, 1):
            png(out / f"lesson-{lesson:02d}-step-{i:02d}.png", rgb, W, H)
