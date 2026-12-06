# -*- coding: utf-8 -*-
"""Resolve official audio.ncs.io MP3 URLs from ncs.io track pages."""
import json
import re
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TRACKS = ROOT / "scripts" / "ncs-tracks.json"
OUT = ROOT / "scripts" / "ncs-audio.json"
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; gamingSB/1.0; +https://tourmaker.kr)"}

# Shortlink slug -> audio.ncs.io folder when they differ
ALIASES = {
  "on-and-on": "onandon",
  "firefly": "jyfirefly",
  "hayid": "hay",
  "skyhigh": "skyhigh",
  "tlost": "tlost",
  "visionid": "visionid",
  "needyou": "needyou",
}


def fetch(url: str) -> str:
  req = urllib.request.Request(url, headers=HEADERS)
  with urllib.request.urlopen(req, timeout=25) as r:
    return r.read().decode("utf-8", "replace")


def norm(s: str) -> str:
  return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def pick_audio(html: str, slug: str):
  by_folder = {}
  for u in sorted(set(re.findall(r"https://audio\.ncs\.io/[^\s\"'\\]+/original-[0-9a-f]+\.mp3", html, flags=re.I))):
    m = re.search(r"audio\.ncs\.io/([^/]+)/original", u, flags=re.I)
    if m:
      by_folder[m.group(1).lower()] = u

  candidates = []
  slug_l = slug.lower()
  if slug_l in ALIASES:
    candidates.append(ALIASES[slug_l])
  candidates.append(slug_l)
  candidates.append(slug_l.replace("-", ""))
  candidates.append(norm(slug))

  for key in candidates:
    if key in by_folder:
      return by_folder[key]

  # fuzzy: folder equals normalized slug, or slug contained in folder / vice versa
  nslug = norm(slug)
  for folder, url in by_folder.items():
    nf = norm(folder)
    if nf == nslug or nf.endswith(nslug) or nslug.endswith(nf):
      return url
  return None


def main():
  tracks = json.loads(TRACKS.read_text(encoding="utf-8"))
  resolved = []
  for t in tracks:
    page = (t.get("ncs") or "").rstrip("/")
    slug = page.rsplit("/", 1)[-1] if page else ""
    item = {
      "title": t["title"],
      "artist": t["artist"],
      "ncs": page,
      "credit": " · ".join(str(t.get("credit", "")).splitlines()),
      "youtubeId": t.get("youtubeId", ""),
      "audioUrl": None,
    }
    if not page:
      resolved.append(item)
      continue
    try:
      html = fetch(page)
      audio = pick_audio(html, slug)
      item["audioUrl"] = audio
      print("OK" if audio else "NOMP3", t["title"], audio or page)
    except Exception as e:
      print("FAIL", t["title"], type(e).__name__, e)
    resolved.append(item)
    time.sleep(0.2)

  # de-dupe audio urls while keeping first title occurrence order
  seen = set()
  uniq = []
  for x in resolved:
    if not x["audioUrl"] or x["audioUrl"] in seen:
      if x["audioUrl"] in seen:
        print("DUP skip", x["title"], x["audioUrl"])
      continue
    seen.add(x["audioUrl"])
    uniq.append(x)

  OUT.write_text(json.dumps(uniq, ensure_ascii=False, indent=2), encoding="utf-8")
  print("unique tracks with audio", len(uniq), "->", OUT)


if __name__ == "__main__":
  main()
