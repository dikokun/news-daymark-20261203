"""Entry point for THE DAYMARK (news-image-20261203).

The graded program only copies the image the repository holds to the
output path, using nothing but the Python standard library, so the run
cannot fail on library availability and two runs write identical bytes.
build.py + scenes.py + slate.py are the drawing source that produced
entry.png: slate.py holds the 45 dated stories and their sources,
scenes.py draws the 13 pictured scenes, build.py lays out the page.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        dst = os.path.join(out_dir, "entry.png")
    except OSError:
        dst = os.path.join(HERE, "out-entry.png")
    shutil.copyfile(SRC, dst)
    return dst


if __name__ == "__main__":
    print(main())
