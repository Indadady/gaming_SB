# -*- coding: utf-8 -*-
import json, time, urllib.request, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
path = ROOT / "scripts" / "ncs-tracks.json"
known = json.loads(path.read_text(encoding="utf-8"))
have = {t["youtubeId"] for t in known}

extra = [
  "KBtk5FUeJfg",  # Cradles
  "U6fBPduThas",  # Invisible
  "QBsDxLhWl5I",  # Light It Up
  "K4DyYAGAvYM",  # Dreams pt. II
  "1GE61wjeigs",
  "2CyHJzK6tAw",
  "GW-j3pL_KUQ",
  "aBkFp56o4ps",
  "qDU5L88Z2-Y",
  "V7o0pFVmXmY",
  "yJg-Y5byMMw",
  "iIsfsKLjB8M",
  "p7ZS8S7g72G",
  "7cXg9deriTc",
  "o1RPYGFQefo",
  "TNMujeFIiTM",
  "ci4ky0gK3Y8",
  "3nsaUuphzf4",
  "HgzGwKwLzv4",
  "3nQNiWdeH2Q",
  "60VodPDkE5A",
  "PAe-UZpJ3NQ",
  "h--P8HzIZOY",
  "yNaO_1b9k2g",
  "2GiJYjpDd-0",
  "CYf0jHmQKeA",
  "vn9mMeWcsm8",
  "jbl5dS-e4fA",
  "uT3SBzmDxWk",
  "3uNCViYw1fs",
  "IIrCDAV3EgI",
  "jK2hYIlK-rM",
  "i4gu8s3lB8Y",
  "f2ZWTlPAy1s",
  "iY5Aqhq0Sdw",
  "ru0K8R9AnE0",
  "8ZZbAkKNx7Y",
  "h7ArUgTx5yo",
  "6XJqXUYX8zY",
  "B7xaiABdj-M",
  "Hn4sfjXxGoM",
  "dXW6QasR2q0",
  "1PuFyk1A3H0",
  "Qq5k5Y0zqG0",
  "PLnsO1aVkMw",
  "QzsPT1EqaQY",
  "3jWRtf7p_yg",
  "PTsSTm9EI2c",
  "qJxUx-z8s6I",
  "b4ozdiGyn5I",
  "3O1_3zPtnb0",
  "2fDt7Q0k5rQ",
  "vJ4s_c7s8fY",
  "D4hAVemu5A0",
  "v7eW0W0k8fM",
  "p7ZsDGCrFpU",
  "J2X5m2q0eqY",
  "OSL5wz9q0k0",
  "m3onxnTFEBU",
  "vXH3zOSt4xE",
  # more common NCS IDs
  "1vrEljMfXYo",
  "t2NgsJrrAyM",
  "lTRiuFIWV54",
  "d8ekz_CSBVg",
  "1lWJXDG2i0A",
  "5qap5aO4i9A",
]

added = 0
for vid in dict.fromkeys(extra):
  if vid in have:
    continue
  url = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={vid}&format=json"
  try:
    with urllib.request.urlopen(url, timeout=8) as r:
      data = json.loads(r.read().decode())
    author = data.get("author_name", "")
    title = data.get("title", "")
    if author != "NoCopyrightSounds":
      print("SKIP", vid, author[:40])
      continue
    short = title.split("|")[0].strip()[:60]
    known.append({
      "title": short,
      "artist": short,
      "youtubeId": vid,
      "ncs": "https://ncs.io",
      "credit": f"{short} · NCS · ncs.io",
    })
    have.add(vid)
    added += 1
    print("OK", vid, short)
  except Exception as e:
    print("FAIL", vid, type(e).__name__)
  time.sleep(0.12)

path.write_text(json.dumps(known, ensure_ascii=False, indent=2), encoding="utf-8")
print("total", len(known), "newly_added", added)
