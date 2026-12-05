"""News-image entry: copy the pre-rendered entry.png to /output/entry.png.

Stdlib only. The image is rendered at build time and stored in the repo
as entry.png; this program only copies it, with no third-party imports.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    # Validate the pre-rendered image before copying it.
    max_bytes = 5 * 1024 * 1024
    if os.path.getsize(src) > max_bytes:
        raise ValueError("entry.png exceeds 5 MiB")
    with open(src, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a valid PNG file")
    if head[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if width <= 0 or height <= 0:
        raise ValueError("entry.png has invalid dimensions")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
