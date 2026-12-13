"""Pull Pinterest images for slideshow backgrounds, using pinscrape.

Usage:
  .venv/bin/python <skill>/scripts/grab.py "aesthetic morning routine" "cozy study desk" -n 30
  .venv/bin/python <skill>/scripts/grab.py "gym motivation" --any-shape --min-width 500

Each search lands in images/<search>/, keeping only portrait images
(taller than wide, good for 9:16 slides) at least --min-width pixels wide.
images/<search>/sources.csv records the original URL of every saved file.
"""
import argparse
import csv
import re
from pathlib import Path

import cv2
import numpy as np
import requests
from pinscrape import Pinterest
from pinscrape.utils import MAX_IMAGE_BYTES, REQUEST_TIMEOUT, image_hash, is_allowed_image_url

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
    "Referer": "https://www.pinterest.com/",
}


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "search"


def fetch(session: requests.Session, url: str):
    if not is_allowed_image_url(url):
        return None
    r = session.get(url, headers=HEADERS, timeout=REQUEST_TIMEOUT, stream=True)
    if r.status_code != 200:
        return None
    data = r.raw.read(MAX_IMAGE_BYTES + 1, decode_content=True)
    if len(data) > MAX_IMAGE_BYTES:
        return None
    return data


def grab(query: str, count: int, min_width: int, portrait_only: bool, out_root: Path):
    folder = out_root / slug(query)
    folder.mkdir(parents=True, exist_ok=True)
    log_path = folder / "sources.csv"
    seen_urls = set()
    if log_path.exists():
        with log_path.open() as f:
            seen_urls = {row["url"] for row in csv.DictReader(f)}

    p = Pinterest(sleep_time=1)
    urls = p.search(query, count)
    session = requests.Session()
    hashes, saved, skipped = set(), 0, 0

    new_log = not log_path.exists()
    with log_path.open("a", newline="") as f:
        w = csv.writer(f)
        if new_log:
            w.writerow(["file", "url", "width", "height"])
        for url in urls:
            if url in seen_urls:
                continue
            data = fetch(session, url)
            img = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR) if data else None
            if img is None:
                skipped += 1
                continue
            h, wd = img.shape[:2]
            hsh = image_hash(img)
            if wd < min_width or (portrait_only and h <= wd) or hsh in hashes:
                skipped += 1
                continue
            hashes.add(hsh)
            name = Path(url.split("?")[0]).name
            (folder / name).write_bytes(data)  # original bytes, no re-encode
            w.writerow([name, url, wd, h])
            saved += 1

    print(f"{query!r}: {len(urls)} found, {saved} saved, {skipped} filtered -> {folder}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("queries", nargs="+", help="Pinterest search terms, one folder each")
    ap.add_argument("-n", "--count", type=int, default=25, help="results to request per search (default 25)")
    ap.add_argument("--min-width", type=int, default=700, help="skip images narrower than this (default 700)")
    ap.add_argument("--any-shape", action="store_true", help="keep landscape and square images too")
    ap.add_argument("-o", "--out", default="images", help="output folder (default images/)")
    a = ap.parse_args()
    for q in a.queries:
        grab(q, a.count, a.min_width, not a.any_shape, Path(a.out))


if __name__ == "__main__":
    main()
