#!/usr/bin/env python3
"""The 36 decan cards: 1909 drawings by Pamela Colman Smith (public domain scans, Wikimedia Commons), cleaned.

Per card: scan -> Real-ESRGAN (BSD-3, anime model) -> paper and margins removed -> card frame -> WebP.
Nothing is redrawn. Source and tools: README.md.

Run: TAROT_WORK=<folder> TAROT_TOOLS=<folder with esrgan/> python3 scripts/tarot_art.py [name ...]
Finished steps are kept in the work folder and skipped on the next run; delete a card's files to redo it.
"""
import json
import os
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
WORK = Path(os.environ["TAROT_WORK"])
TOOLS = Path(os.environ["TAROT_TOOLS"])  # esrgan/
OUT = ROOT / "webp"
SUITS = {"wands": "Wands", "cups": "Cups", "swords": "Swords", "pents": "Pentacles"}
NAMES = [f"{suit}{n:02d}" for suit in SUITS for n in range(2, 11)]
AGENT = {"User-Agent": "almanac-art/1.0"}
LUMA = np.array([0.299, 0.587, 0.114], np.float32)


def fetch(name: str) -> Path:
    path = WORK / f"{name}-scan.jpg"
    if not path.exists():
        title = f"RWS1909_-_{SUITS[name[:-2]]}_{name[-2:]}.jpeg"
        url = "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(title)
        for attempt in range(5):
            try:
                data = urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=60).read()
                break
            except OSError:
                time.sleep(20 * (attempt + 1))
        else:
            raise RuntimeError(f"cannot download {title}")
        path.write_bytes(data)
        time.sleep(2)
    return path


def upscale(source: Path, target: Path) -> Path:
    if not target.exists():
        subprocess.run([TOOLS / "esrgan/realesrgan-ncnn-vulkan", "-i", source, "-o", target,
                        "-n", "realesrgan-x4plus-anime", "-m", TOOLS / "esrgan/models"],
                       check=True, capture_output=True)
    return target


def clean(name: str, big: Path, scan: Path) -> Path:
    """The drawing alone: yellowed paper turned warm white, everything outside the printed frame cut off."""
    target = WORK / f"{name}-art.png"
    if target.exists():
        return target
    a = np.asarray(Image.open(big).convert("RGB")).astype(np.float32)
    s = np.asarray(Image.open(scan).convert("RGB")).astype(np.float32)
    h, w = s.shape[:2]
    # the card's own margin, outside the printed frame: that is the paper (the sky is often the lightest area)
    out, inn = max(2, w // 140), max(5, w // 55)
    margin = np.concatenate([s[h // 8:-h // 8, out:inn].reshape(-1, 3), s[h // 8:-h // 8, -inn:-out].reshape(-1, 3),
                             s[out:inn, w // 8:-w // 8].reshape(-1, 3), s[-inn:-out, w // 8:-w // 8].reshape(-1, 3)])
    paper = np.median(margin[(margin @ LUMA > 150) & (margin.min(1) < 250)], axis=0)
    # the gamma keeps the printed colours dense: white balance alone leaves them pale
    a = np.clip((a - 10) / (paper - 10), 0, 1) ** 1.25 * np.array([250, 246, 235], np.float32)
    dark = (a @ LUMA) < 100
    x0, x1, y0, y1 = (frame_edge(view) for view in (dark, dark[:, ::-1], dark.T, dark.T[:, ::-1]))
    height, width = dark.shape
    inset = 4
    Image.fromarray(a[y0 + inset:height - y1 - inset, x0 + inset:width - x1 - inset].astype(np.uint8)).save(target)
    return target


def frame_edge(dark: np.ndarray) -> int:
    """Distance from the left edge to the printed frame line; the other sides are passed in turned."""
    height, width = dark.shape
    skip, stop, found = width // 130, width // 9, []
    for part in np.array_split(np.arange(height // 8, 7 * height // 8), 12):  # short pieces: scans are tilted
        line = dark[part][:, skip:stop].mean(0) > 0.6
        if line.any():
            found.append(skip + int(line.argmax()))
    return int(np.percentile(found, 40)) if len(found) >= 4 else width // 28


def frame(name: str, art: Path) -> Path:
    target = WORK / f"{name}-card.png"
    picture = Image.open(art).convert("RGB")
    width, height = 2816, round(2816 * picture.height / picture.width)  # the frame below is drawn for this width
    picture = picture.resize((width, height), Image.LANCZOS)
    m = 104
    card = Image.new("RGBA", (width + 2 * m, height + 2 * m), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle([0, 0, width + 2 * m - 1, height + 2 * m - 1], radius=120, fill=(248, 242, 226, 255))
    d.rounded_rectangle([36, 36, width + 2 * m - 37, height + 2 * m - 37], radius=90,
                        outline=(165, 130, 47, 255), width=10)
    card.paste(picture, (m, m))
    d.rectangle([m - 14, m - 14, m + width + 13, m + height + 13], outline=(23, 21, 31, 255), width=16)
    card.save(target)
    OUT.mkdir(exist_ok=True)
    card.resize((760, 1280), Image.LANCZOS).save(OUT / f"{name}.webp", quality=88, method=6)
    return target


def main() -> None:
    WORK.mkdir(parents=True, exist_ok=True)
    failed = []
    for name in sys.argv[1:] or NAMES:
        start = time.time()
        try:
            scan = fetch(name)
            art = clean(name, upscale(scan, WORK / f"{name}-scan4x.png"), scan)
            frame(name, art)
            print(f"{name} done in {time.time() - start:.0f}s", flush=True)
        except Exception as error:  # one bad card must not stop the other 35
            failed.append(name)
            print(f"{name} FAILED: {error}", flush=True)
    print("failed:", json.dumps(failed))


if __name__ == "__main__":
    main()
