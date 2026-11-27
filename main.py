"""Publish the pre-rendered front page for grading.

The graded entrypoint for the news-image-20261126 entry: it places a copy
of entry.png (rendered in advance by render.py) into the directory named by
MAKEFUN_OUTPUT_DIR, so the scorer can find the image. Standard library only;
no network access and no randomness."""

from __future__ import annotations

from os import environ
from pathlib import Path
from shutil import copyfile


def _destination_dir() -> Path:
    raw = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(raw)


def _source_image() -> Path:
    return Path(__file__).resolve().parent / "entry.png"


def main() -> None:
    target_dir = _destination_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    copyfile(_source_image(), target_dir / "entry.png")


if __name__ == "__main__":
    main()
