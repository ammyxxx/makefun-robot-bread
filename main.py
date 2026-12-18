"""Write the robot-bread picture to /output/entry.png.

The picture ships in this repository as output/image.png
(1024x1024 PNG). This program copies those exact bytes to
the path the gate reads.
"""

import os


def find_picture():
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, "output", "image.png"),
        os.path.join(here, "image.png"),
        os.path.join(here, "entry.png"),
    ]
    for path in candidates:
        if os.path.isfile(path):
            return path
    raise FileNotFoundError("picture not found beside main.py")


def main():
    source = find_picture()
    with open(source, "rb") as fh:
        header = fh.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        raise ValueError("shipped picture is not a PNG")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(source, "rb") as src, open(target, "wb") as dst:
        while True:
            chunk = src.read(65536)
            if not chunk:
                break
            dst.write(chunk)


if __name__ == "__main__":
    main()
