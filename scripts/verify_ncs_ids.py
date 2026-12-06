# -*- coding: utf-8 -*-
"""Verify NCS YouTube IDs via oEmbed and keep only official NCS channel uploads."""
import json, urllib.request, ssl, pathlib, re

CANDIDATES = [
  ("3nQNiWdeH2Q", "Heroes Tonight", "Janji feat. Johnning", "https://ncs.io/ht"),
  ("K4DyBUG242c", "On & On", "Cartoon, Jéja feat. Daniel Levi", "https://ncs.io/on-and-on"),
  ("J2X5mJ3HDYE", "Invincible", "DEAF KEV", "https://ncs.io/invincible"),
  ("yJg-Y5byMMw", "Mortals", "Warriyo feat. Laura Brehm", "https://ncs.io/mortals"),
  ("p7ZsBPK656s", "Blank", "Disfigure", "https://ncs.io/blank"),
  ("9rujCfYXhQc", "Fearless", "Lost Sky", "https://ncs.io/fearless"),
  ("C5fLxtJH2Qs", "Royalty", "Egzod, Maestro Chives, Neoni", "https://ncs.io/royalty"),
  ("TW9d8vYrVFQ", "Sky High", "Elektronomia", "https://ncs.io/skyhigh"),
  ("x_OwcYTNbHs", "Firefly", "Jim Yosef", "https://ncs.io/firefly"),
  ("zyXmsVwZqX4", "Why We Lose", "Cartoon, Jéja feat. Coleman Trapp", "https://ncs.io/whywelose"),
  ("uDmgZlkOQ5w", "Heaven", "Elektronomia", "https://ncs.io/eheaven"),
  ("G6Tv8eFu7zA", "Lost", "Tobu", "https://ncs.io/TLost"),
  ("1lWJXDG2i0A", "Cradles", "Sub Urban", "https://ncs.io/cradles"),
  ("lTRiuFIWV54", "Superhero", "Unknown Brain feat. Chris Linton", "https://ncs.io/superhero"),
  ("uT3SBzmDxWk", "Symbolism", "Electro-Light", "https://ncs.io/symbolism"),
  ("60VodPDkE5A", "Feel Good", "Syn Cole", "https://ncs.io/feelgood"),
  ("3uNCViYw1fs", "Linked", "Jim Yosef & Anna Yvette", "https://ncs.io/linked"),
  ("m3onxnTFEBU", "Howling", "Cartoon feat. Asena", "https://ncs.io/howling"),
  ("vXH3zOSt4xE", "Nekozilla", "Different Heaven", "https://ncs.io/nekozilla"),
  ("1vrEljMfXYo", "Energy", "Elektronomia", "https://ncs.io/energy"),
  ("i4gu8s3lB8Y", "Limitless", "Elektronomia", "https://ncs.io/limitless"),
  ("IIrCDAV3EgI", "Candyland", "Tobu", "https://ncs.io/candyland"),
  ("jK2hYIlK-rM", "My Heart", "Different Heaven & EH!DE", "https://ncs.io/myheart"),
  ("h--P8HzIZOY", "Shine", "Spektrem", "https://ncs.io/shine"),
  ("UyyjU8fzEYU", "Infinite", "Valence", "https://ncs.io/infinite"),
  ("QzsPT1EqaQY", "Endless", "Tobu", "https://ncs.io/endless"),
  ("3jWRtf7p_yg", "Dreams", "Lost Sky", "https://ncs.io/dreams"),
  ("PTsSTm9EI2c", "Hometown", "Mendum", "https://ncs.io/hometown"),
  ("qJxUx-z8s6I", "Castle", "Clarx", "https://ncs.io/castle"),
  ("b4ozdiGyn5I", "Pill", "Clarx", "https://ncs.io/pill"),
  ("3O1_3zPtnb0", "Stronger", "Unknown Brain", "https://ncs.io/stronger"),
  ("yNaO_1b9k2g", "Adventure", "JJD", "https://ncs.io/adventure"),
  ("vn9mMeWcsm8", "Safe & Sound", "Different Heaven", "https://ncs.io/safeandsound"),
  ("f2ZWTlPAy1s", "Hellcat", "Desmeon", "https://ncs.io/hellcat"),
  ("iY5Aqhq0Sdw", "Glitch", "Aero Chord", "https://ncs.io/glitch"),
  ("ru0K8R9AnE0", "Light It Up", "Robin Hustin x Tobi Bonito", "https://ncs.io/lightitup"),
  ("2fDt7Q0k5rQ", "Ark", "Ship Wrek & Zookeepers", "https://ncs.io/ark"),
  ("CYf0jHmQKeA", "Invisible", "Julius Dreisig & Zeus X Crona", "https://ncs.io/invisible"),
  ("vJ4s_c7s8fY", "Devil", "Barren Gates", "https://ncs.io/devil"),
  ("OhX8GC3mm74", "Royalty (Remix)", "Egzod & Maestro Chives", "https://ncs.io/royalty"),
  # Extra popular NCS IDs (to be filtered by oEmbed + channel)
  ("Qq5k5Y0zqG0", "Cloud 9", "Itro & Tobu", "https://ncs.io/cloud9"),
  ("PLnsO1aVkMw", "Hope", "Tobu", "https://ncs.io/hope"),
  ("0KSOMA3QBU0", "Bad", "PSY", "https://ncs.io/x"),
  ("bM7SZ5SBzyc", "Force", "Alan Walker", "https://ncs.io/force"),
  ("60RoM0hQz3w", "Fade", "Alan Walker", "https://ncs.io/fade"),
  ("7bxFEZyW7EI", "Spectre", "Alan Walker", "https://ncs.io/spectre"),
  ("wJnBTPUQS5A", "The Spectre", "Alan Walker", "https://ncs.io/x"),
  ("nfSLIKQHXFc", "Invincible (alt)", "DEAF KEV", "https://ncs.io/invincible"),
  ("mYdF6Lvv81c", "Invincible (alt2)", "DEAF KEV", "https://ncs.io/invincible"),
  # more found / common
  ("t2NgsJrrAyM", "Vision", "Lost Sky", "https://ncs.io/vision"),
  ("5qap5aO4i9A", "lofi", "Lofi Girl", "https://ncs.io/x"),
  ("D4hAVemu5A0", "Stars", "Elektronomia", "https://ncs.io/stars"),
  ("3nQNiWdeH2Q", "dup", "dup", "https://ncs.io/ht"),
  ("8ZZbAkKNx7Y", "Earthquake", "Droptek", "https://ncs.io/earthquake"),
  ("h7ArUgTx5yo", "Horizon", "Jim Yosef", "https://ncs.io/horizon"),
  ("p7nIEJ1vpFM", "Spectre AW", "Alan Walker", "https://ncs.io/x"),
  ("2GiJYjpDd-0", "Fabulous", "Mendum", "https://ncs.io/fabulous"),
  ("1lWJXDG2i0A", "Cradles", "Sub Urban", "https://ncs.io/cradles"),
  ("6XJqXUYX8zY", "Ignite", "Heuse & Zeus X Crona", "https://ncs.io/ignite"),
  ("v7eW0W0k8fM", "Away", "Mendum", "https://ncs.io/away"),
  ("Qq5k5Y0zqG0", "Cloud9", "Itro & Tobu", "https://ncs.io/cloud9"),
  ("kJQP7kiw5Fk", "Despacito", "Luis Fonsi", "https://ncs.io/x"),
  ("9bZkp7q19f0", "Gangnam", "PSY", "https://ncs.io/x"),
  ("fKopy74weus", "Alone", "Marshmello", "https://ncs.io/x"),
  ("60VodPDkE5A", "Feel Good", "Syn Cole", "https://ncs.io/feelgood"),
  ("3uNCViYw1fs", "Linked", "Jim Yosef & Anna Yvette", "https://ncs.io/linked"),
  ("m3onxnTFEBU", "Howling", "Cartoon feat. Asena", "https://ncs.io/howling"),
  ("vXH3zOSt4xE", "Nekozilla", "Different Heaven", "https://ncs.io/nekozilla"),
  ("1vrEljMfXYo", "Energy", "Elektronomia", "https://ncs.io/energy"),
  ("i4gu8s3lB8Y", "Limitless", "Elektronomia", "https://ncs.io/limitless"),
  ("uDmgZlkOQ5w", "Heaven", "Elektronomia", "https://ncs.io/eheaven"),
  ("G6Tv8eFu7zA", "Lost", "Tobu", "https://ncs.io/TLost"),
  ("zyXmsVwZqX4", "Why We Lose", "Cartoon, Jéja feat. Coleman Trapp", "https://ncs.io/whywelose"),
  ("x_OwcYTNbHs", "Firefly", "Jim Yosef", "https://ncs.io/firefly"),
  ("TW9d8vYrVFQ", "Sky High", "Elektronomia", "https://ncs.io/skyhigh"),
  # even more NCS classics / popular
  ("B7xaiABdj-M", "Fever", "Netrum & Halvorsen", "https://ncs.io/fever"),
  ("t2NgsJrrAyM", "Vision", "Lost Sky", "https://ncs.io/vision"),
  ("D4hAVemu5A0", "Stars", "Elektronomia", "https://ncs.io/stars"),
  ("8ZZbAkKNx7Y", "Earthquake", "Droptek", "https://ncs.io/earthquake"),
  ("h7ArUgTx5yo", "Horizon", "Jim Yosef", "https://ncs.io/horizon"),
  ("2GiJYjpDd-0", "Fabulous", "Mendum", "https://ncs.io/fabulous"),
  ("6XJqXUYX8zY", "Ignite", "Heuse & Zeus X Crona", "https://ncs.io/ignite"),
  ("v7eW0W0k8fM", "Away", "Mendum", "https://ncs.io/away"),
  ("B7xaiABdj-M", "Fever", "Netrum & Halvorsen", "https://ncs.io/fever"),
  ("3nQNiWdeH2Q", "Heroes Tonight", "Janji feat. Johnning", "https://ncs.io/ht"),
  ("K4DyBUG242c", "On & On", "Cartoon, Jéja feat. Daniel Levi", "https://ncs.io/on-and-on"),
  ("J2X5mJ3HDYE", "Invincible", "DEAF KEV", "https://ncs.io/invincible"),
  ("yJg-Y5byMMw", "Mortals", "Warriyo feat. Laura Brehm", "https://ncs.io/mortals"),
  ("p7ZsBPK656s", "Blank", "Disfigure", "https://ncs.io/blank"),
  ("9rujCfYXhQc", "Fearless", "Lost Sky", "https://ncs.io/fearless"),
  ("C5fLxtJH2Qs", "Royalty", "Egzod, Maestro Chives, Neoni", "https://ncs.io/royalty"),
  ("OhX8GC3mm74", "Royalty Remix", "Wiguez & Alltair", "https://ncs.io/royalty"),
]

# Additional IDs discovered via NCS channel popular videos
EXTRA = [
  ("Qq5k5Y0zqG0", "Cloud 9", "Itro & Tobu", "https://ncs.io/cloud9"),
  ("jK2hYIlK-rM", "My Heart", "Different Heaven & EH!DE", "https://ncs.io/myheart"),
  ("IIrCDAV3EgI", "Candyland", "Tobu", "https://ncs.io/candyland"),
  ("h--P8HzIZOY", "Shine", "Spektrem", "https://ncs.io/shine"),
  ("UyyjU8fzEYU", "Infinite", "Valence", "https://ncs.io/infinite"),
  ("QzsPT1EqaQY", "Endless", "Tobu", "https://ncs.io/endless"),
  ("3jWRtf7p_yg", "Dreams", "Lost Sky", "https://ncs.io/dreams"),
  ("PTsSTm9EI2c", "Hometown", "Mendum", "https://ncs.io/hometown"),
  ("qJxUx-z8s6I", "Castle", "Clarx", "https://ncs.io/castle"),
  ("b4ozdiGyn5I", "Pill", "Clarx", "https://ncs.io/pill"),
  ("3O1_3zPtnb0", "Stronger", "Unknown Brain", "https://ncs.io/stronger"),
  ("yNaO_1b9k2g", "Adventure", "JJD", "https://ncs.io/adventure"),
  ("vn9mMeWcsm8", "Safe & Sound", "Different Heaven", "https://ncs.io/safeandsound"),
  ("f2ZWTlPAy1s", "Hellcat", "Desmeon", "https://ncs.io/hellcat"),
  ("iY5Aqhq0Sdw", "Glitch", "Aero Chord", "https://ncs.io/glitch"),
  ("ru0K8R9AnE0", "Light It Up", "Robin Hustin x Tobi Bonito", "https://ncs.io/lightitup"),
  ("2fDt7Q0k5rQ", "Ark", "Ship Wrek & Zookeepers", "https://ncs.io/ark"),
  ("CYf0jHmQKeA", "Invisible", "Julius Dreisig & Zeus X Crona", "https://ncs.io/invisible"),
  ("vJ4s_c7s8fY", "Devil", "Barren Gates", "https://ncs.io/devil"),
  ("lTRiuFIWV54", "Superhero", "Unknown Brain feat. Chris Linton", "https://ncs.io/superhero"),
  ("uT3SBzmDxWk", "Symbolism", "Electro-Light", "https://ncs.io/symbolism"),
  ("1lWJXDG2i0A", "Cradles", "Sub Urban", "https://ncs.io/cradles"),
]

ALL = CANDIDATES + EXTRA
ctx = ssl.create_default_context()
seen = set()
ok = []

for youtube_id, title, artist, ncs in ALL:
  if youtube_id in seen:
    continue
  seen.add(youtube_id)
  url = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={youtube_id}&format=json"
  try:
    req = urllib.request.Request(url, headers={"User-Agent": "gaming_SB/1.0"})
    with urllib.request.urlopen(req, context=ctx, timeout=15) as r:
      data = json.loads(r.read().decode("utf-8"))
    yt_title = data.get("title") or ""
    author = data.get("author_name") or ""
    if author != "NoCopyrightSounds":
      print("SKIP", youtube_id, author)
      continue
    if re.search(r"copyrighted|removed", yt_title, re.I):
      print("SKIP-REMOVED", youtube_id, yt_title)
      continue
    # Prefer parsing nicer titles from YT when our labels are weak
    ok.append({
      "title": title,
      "artist": artist,
      "youtubeId": youtube_id,
      "ncs": ncs,
      "ytTitle": yt_title,
      "credit": f"Song: {artist} - {title} [NCS Release]\nMusic provided by NoCopyrightSounds\nFree Download/Stream: {ncs}\nWatch: https://youtu.be/{youtube_id}",
    })
    print("OK", len(ok), youtube_id, yt_title[:65])
  except Exception as e:
    print("FAIL", youtube_id)

root = pathlib.Path(__file__).resolve().parents[1]
out = root / "scripts" / "ncs-tracks.json"
out.write_text(json.dumps(ok, ensure_ascii=False, indent=2), encoding="utf-8")
print("saved", len(ok), str(out))
