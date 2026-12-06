# -*- coding: utf-8 -*-
import json, urllib.request, ssl, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
existing = json.loads((ROOT / "scripts" / "ncs-tracks.json").read_text(encoding="utf-8"))
seen = {t["youtubeId"] for t in existing}

MORE = [
  ("7RU1l8GtGOc", "Vision", "Lost Sky", "https://ncs.io/VisionID"),
  ("ZpsV5SGa5R4", "Need You", "Lost Sky", "https://ncs.io/NeedYou"),
  ("mj9KRKSvdbk", "H.A.Y", "Clarx", "https://ncs.io/HAYID"),
  ("PAe-UZpJ3NQ", "Vision (Official)", "Lost Sky", "https://ncs.io/VisionID"),
  ("uDmgZlkOQ5w", "Heaven", "Elektronomia", "https://ncs.io/eheaven"),
  ("G6Tv8eFu7zA", "Lost", "Tobu", "https://ncs.io/TLost"),
  ("zyXmsVwZqX4", "Why We Lose", "Cartoon, Jéja feat. Coleman Trapp", "https://ncs.io/whywelose"),
  ("x_OwcYTNbHs", "Firefly", "Jim Yosef", "https://ncs.io/firefly"),
  ("OhX8GC3mm74", "Royalty Remix", "Wiguez & Alltair", "https://ncs.io/royalty"),
  # additional popular NCS (channel-verified later)
  ("3nQNiWdeH2Q", "Heroes Tonight", "Janji feat. Johnning", "https://ncs.io/ht"),
  ("K4DyBUG242c", "On & On", "Cartoon, Jéja feat. Daniel Levi", "https://ncs.io/on-and-on"),
  ("J2X5mJ3HDYE", "Invincible", "DEAF KEV", "https://ncs.io/invincible"),
  ("yJg-Y5byMMw", "Mortals", "Warriyo feat. Laura Brehm", "https://ncs.io/mortals"),
  ("p7ZsBPK656s", "Blank", "Disfigure", "https://ncs.io/blank"),
  ("9rujCfYXhQc", "Fearless", "Lost Sky", "https://ncs.io/fearless"),
  ("C5fLxtJH2Qs", "Royalty", "Egzod, Maestro Chives, Neoni", "https://ncs.io/royalty"),
  ("TW9d8vYrVFQ", "Sky High", "Elektronomia", "https://ncs.io/skyhigh"),
  # more researched IDs
  ("1PuFyk1A3H0", "Safe & Sound", "Different Heaven", "https://ncs.io/safeandsound"),
  ("Qq5k5Y0zqG0", "Cloud 9", "Itro & Tobu", "https://ncs.io/cloud9"),
  ("60VodPDkE5A", "Feel Good", "Syn Cole", "https://ncs.io/feelgood"),
  ("h--P8HzIZOY", "Shine", "Spektrem", "https://ncs.io/shine"),
  ("uT3SBzmDxWk", "Symbolism", "Electro-Light", "https://ncs.io/symbolism"),
  ("lTRiuFIWV54", "Superhero", "Unknown Brain", "https://ncs.io/superhero"),
  ("1lWJXDG2i0A", "Cradles", "Sub Urban", "https://ncs.io/cradles"),
  ("vXH3zOSt4xE", "Nekozilla", "Different Heaven", "https://ncs.io/nekozilla"),
  ("m3onxnTFEBU", "Howling", "Cartoon", "https://ncs.io/howling"),
  ("3uNCViYw1fs", "Linked", "Jim Yosef", "https://ncs.io/linked"),
  ("1vrEljMfXYo", "Energy", "Elektronomia", "https://ncs.io/energy"),
  ("i4gu8s3lB8Y", "Limitless", "Elektronomia", "https://ncs.io/limitless"),
  ("jK2hYIlK-rM", "My Heart", "Different Heaven & EH!DE", "https://ncs.io/myheart"),
  ("IIrCDAV3EgI", "Candyland", "Tobu", "https://ncs.io/candyland"),
  # more from NCS channel discoveries
  ("d8ekz_CSBVg", "Hope", "Tobu", "https://ncs.io/hope"),
  ("PLnsO1aVkMw", "Hope2", "Tobu", "https://ncs.io/hope"),
  ("QzsPT1EqaQY", "Endless", "Tobu", "https://ncs.io/endless"),
  ("3jWRtf7p_yg", "Dreams", "Lost Sky", "https://ncs.io/dreams"),
  ("PTsSTm9EI2c", "Hometown", "Mendum", "https://ncs.io/hometown"),
  ("qJxUx-z8s6I", "Castle", "Clarx", "https://ncs.io/castle"),
  ("b4ozdiGyn5I", "Pill", "Clarx", "https://ncs.io/pill"),
  ("3O1_3zPtnb0", "Stronger", "Unknown Brain", "https://ncs.io/stronger"),
  ("yNaO_1b9k2g", "Adventure", "JJD", "https://ncs.io/adventure"),
  ("vn9mMeWcsm8", "SafeSound2", "Different Heaven", "https://ncs.io/safeandsound"),
  ("f2ZWTlPAy1s", "Hellcat", "Desmeon", "https://ncs.io/hellcat"),
  ("iY5Aqhq0Sdw", "Glitch", "Aero Chord", "https://ncs.io/glitch"),
  ("ru0K8R9AnE0", "Light It Up", "Robin Hustin", "https://ncs.io/lightitup"),
  ("2fDt7Q0k5rQ", "Ark", "Ship Wrek", "https://ncs.io/ark"),
  ("CYf0jHmQKeA", "Invisible", "Julius Dreisig", "https://ncs.io/invisible"),
  ("vJ4s_c7s8fY", "Devil", "Barren Gates", "https://ncs.io/devil"),
  ("D4hAVemu5A0", "Stars", "Elektronomia", "https://ncs.io/stars"),
  ("8ZZbAkKNx7Y", "Earthquake", "Droptek", "https://ncs.io/earthquake"),
  ("h7ArUgTx5yo", "Horizon", "Jim Yosef", "https://ncs.io/horizon"),
  ("2GiJYjpDd-0", "Fabulous", "Mendum", "https://ncs.io/fabulous"),
  ("6XJqXUYX8zY", "Ignite", "Heuse", "https://ncs.io/ignite"),
  ("v7eW0W0k8fM", "Away", "Mendum", "https://ncs.io/away"),
  ("B7xaiABdj-M", "Fever", "Netrum", "https://ncs.io/fever"),
  ("t2NgsJrrAyM", "Vision2", "Lost Sky", "https://ncs.io/vision"),
  # freshly searched / common NCS uploads
  ("1PuFyk1A3H0", "Safe & Sound", "Different Heaven", "https://ncs.io/safeandsound"),
  ("dXW6QasR2q0", "On & On alt", "Cartoon", "https://ncs.io/on-and-on"),
  ("Hn4sfjXxGoM", "On & On alt2", "Cartoon", "https://ncs.io/on-and-on"),
  ("p7ZsDGCrFpU", "Blank alt", "Disfigure", "https://ncs.io/blank"),
  ("J2X5m2q0eqY", "Invincible alt", "DEAF KEV", "https://ncs.io/invincible"),
  ("OSL5wz9q0k0", "Fearless alt", "Lost Sky", "https://ncs.io/fearless"),
  ("jbl5dS-e4fA", "Royalty alt", "Egzod", "https://ncs.io/royalty"),
]

# Extra confirmed from web search snippets
MORE2 = [
  ("7RU1l8GtGOc", "Vision", "Lost Sky", "https://ncs.io/VisionID"),
  ("ZpsV5SGa5R4", "Need You", "Lost Sky", "https://ncs.io/NeedYou"),
  ("mj9KRKSvdbk", "H.A.Y", "Clarx", "https://ncs.io/HAYID"),
]

ctx = ssl.create_default_context()
added = []
for youtube_id, title, artist, ncs in MORE + MORE2:
  if youtube_id in seen:
    continue
  seen.add(youtube_id)
  url = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={youtube_id}&format=json"
  try:
    req = urllib.request.Request(url, headers={"User-Agent": "gaming_SB/1.0"})
    with urllib.request.urlopen(req, context=ctx, timeout=15) as r:
      data = json.loads(r.read().decode("utf-8"))
    if data.get("author_name") != "NoCopyrightSounds":
      print("SKIP", youtube_id, data.get("author_name"))
      continue
    item = {
      "title": title,
      "artist": artist,
      "youtubeId": youtube_id,
      "ncs": ncs,
      "ytTitle": data.get("title"),
      "credit": f"Song: {artist} - {title} [NCS Release]\nMusic provided by NoCopyrightSounds\nFree Download/Stream: {ncs}\nWatch: https://youtu.be/{youtube_id}",
    }
    existing.append(item)
    added.append(item)
    print("ADD", youtube_id, data.get("title", "")[:60])
  except Exception:
    print("FAIL", youtube_id)

(ROOT / "scripts" / "ncs-tracks.json").write_text(
  json.dumps(existing, ensure_ascii=False, indent=2), encoding="utf-8"
)
print("total", len(existing), "newly_added", len(added))
