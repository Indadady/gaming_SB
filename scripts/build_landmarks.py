# -*- coding: utf-8 -*-
"""MediaWiki pageimages + ko langlinks로 랜드마크 300곳 생성."""
import json, time, urllib.request, urllib.parse, ssl, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from landmark_titles import LANDMARK_TITLES

MORE = [
  ("Brooklyn_Bridge", "easy"),
  ("Chrysler_Building", "medium"),
  ("One_World_Trade_Center", "medium"),
  ("Cloud_Gate", "medium"),
  ("Willis_Tower", "medium"),
  ("Gateway_Arch", "medium"),
  ("Alcatraz_Island", "medium"),
  ("Griffith_Observatory", "medium"),
  ("Sydney_Harbour_Bridge", "easy"),
  ("Bondi_Beach", "easy"),
  ("Twelve_Apostles_(Victoria)", "medium"),
  ("Milford_Sound", "medium"),
  ("Rotorua", "medium"),
  ("Tulum", "medium"),
  ("Tikal", "hard"),
  ("Nazca_Lines", "hard"),
  ("Salar_de_Uyuni", "hard"),
  ("Perito_Moreno_Glacier", "hard"),
  ("Sugarloaf_Mountain", "medium"),
  ("Copacabana,_Rio_de_Janeiro", "easy"),
  ("Ipanema", "easy"),
  ("Sky_Tower", "medium"),
  ("Waitomo_Caves", "hard"),
  ("Great_Ocean_Road", "medium"),
  ("Kakadu_National_Park", "hard"),
]

TITLES = []
seen = set()
for t, d in list(LANDMARK_TITLES) + MORE:
  if t in seen:
    continue
  seen.add(t)
  TITLES.append((t, d))

ctx = ssl.create_default_context()
UA = {"User-Agent": "gaming_SB/1.0 (educational; Father-Son Sebastian)"}

def fetch_json(url, retries=8):
  last = None
  for i in range(retries):
    try:
      req = urllib.request.Request(url, headers=UA)
      with urllib.request.urlopen(req, context=ctx, timeout=45) as r:
        return json.loads(r.read().decode("utf-8"))
    except Exception as e:
      last = e
      time.sleep(2 + i * 2)
  raise RuntimeError(f"{last} :: {url}")

def batch_query(titles):
  joined = "|".join(titles)
  qs = urllib.parse.urlencode({
    "action": "query",
    "format": "json",
    "prop": "pageimages|langlinks",
    "piprop": "thumbnail",
    "pithumbsize": "960",
    "lllang": "ko",
    "lllimit": "5",
    "titles": joined,
    "redirects": "1",
  })
  return fetch_json("https://en.wikipedia.org/w/api.php?" + qs)

def index_pages(data):
  pages = data.get("query", {}).get("pages", {})
  redirects = {r["from"]: r["to"] for r in data.get("query", {}).get("redirects", [])}
  normalized = {n["from"]: n["to"] for n in data.get("query", {}).get("normalized", [])}
  by_title = {p.get("title"): p for p in pages.values() if "title" in p}
  return by_title, redirects, normalized

def resolve(title, by_title, redirects, normalized):
  t = title.replace("_", " ")
  t = normalized.get(t, t)
  t = redirects.get(t, t)
  for key in (t, title, title.replace("_", " ")):
    if key in by_title:
      return by_title[key]
  low = {k.lower(): v for k, v in by_title.items()}
  return low.get(t.lower()) or low.get(title.replace("_", " ").lower())

def proxy(url):
  url = url.split("?")[0]
  return "https://wsrv.nl/?url=" + urllib.parse.quote(url, safe="") + "&w=960&h=640&fit=cover&output=jpg"

def clean_name(name):
  return re.sub(r"\s*\([^)]*\)\s*$", "", name).strip() or name

# Korean/country overrides from previous curated 100
overrides = {}
old = ROOT / "scripts" / "landmark-build.json"
if old.exists():
  try:
    prev = json.loads(old.read_text(encoding="utf-8"))
    for it in prev.get("items", []):
      if not it.get("wiki"):
        continue
      payload = {
        "name": it["name"],
        "country": it.get("country", "세계 랜드마크"),
        "aliases": it.get("aliases", []),
      }
      overrides[it["wiki"]] = payload
      overrides[it["wiki"].replace("_", " ")] = payload
  except Exception:
    pass

# hard-coded famous Korean names (fallback if override JSON lacking)
HARD_KO = {
  "Eiffel_Tower": ("에펠탑", "프랑스 · 파리"),
  "Statue_of_Liberty": ("자유의 여신상", "미국 · 뉴욕"),
  "Taj_Mahal": ("타지마할", "인도 · 아그라"),
  "Colosseum": ("콜로세움", "이탈리아 · 로마"),
  "Great_Wall_of_China": ("만리장성", "중국"),
  "Big_Ben": ("빅벤", "영국 · 런던"),
  "Sydney_Opera_House": ("시드니 오페라 하우스", "호주 · 시드니"),
  "Mount_Fuji": ("후지산", "일본"),
  "Gyeongbokgung": ("경복궁", "한국 · 서울"),
  "Burj_Khalifa": ("부르즈 할리파", "UAE · 두바이"),
  "Machu_Picchu": ("마추픽추", "페루"),
  "Petra": ("페트라", "요르단"),
  "Angkor_Wat": ("앙코르와트", "캄보디아"),
  "Sagrada_Família": ("사그라다 파밀리아", "스페인 · 바르셀로나"),
  "Neuschwanstein_Castle": ("노이슈반슈타인 성", "독일"),
  "Mont-Saint-Michel": ("몽생미셸", "프랑스"),
}

merged, redir, norm = {}, {}, {}
chunks = [TITLES[i:i+35] for i in range(0, len(TITLES), 35)]
for idx, chunk in enumerate(chunks, 1):
  data = batch_query([t for t, _ in chunk])
  by_title, redirects, normalized = index_pages(data)
  merged.update(by_title)
  redir.update(redirects)
  norm.update(normalized)
  print(f"batch {idx}/{len(chunks)} pages={len(by_title)}")
  time.sleep(1.1)

out, failed, seen_names = [], [], set()
for wiki, diff in TITLES:
  page = resolve(wiki, merged, redir, norm)
  if not page or page.get("missing") is not None:
    failed.append({"wiki": wiki, "reason": "missing"})
    continue
  thumb = ((page.get("thumbnail") or {}).get("source"))
  if not thumb:
    failed.append({"wiki": wiki, "reason": "no-thumb"})
    continue
  thumb = re.sub(r"/\d+px-", "/960px-", thumb)
  en_title = page.get("title") or wiki.replace("_", " ")

  ov = overrides.get(wiki) or overrides.get(en_title)
  if ov:
    name, country, aliases = ov["name"], ov["country"], list(ov.get("aliases") or [])
  elif wiki in HARD_KO:
    name, country = HARD_KO[wiki]
    aliases = [en_title.lower()]
  else:
    name = en_title
    for ll in page.get("langlinks") or []:
      if ll.get("lang") == "ko":
        name = ll.get("*") or ll.get("title") or name
        break
    name = clean_name(name)
    country = "세계 랜드마크"
    aliases = [en_title.lower(), wiki.replace("_", " ").lower()]

  if name in seen_names:
    name = f"{name} · {clean_name(en_title)}"
  seen_names.add(name)

  out.append({
    "name": name,
    "aliases": aliases,
    "country": country,
    "difficulty": diff,
    "wiki": wiki,
    "image": proxy(thumb),
  })
  print("OK", len(out), name)
  if len(out) >= 300:
    break

print("built", len(out), "failed", len(failed))
(ROOT / "scripts" / "landmark-build.json").write_text(
  json.dumps({"count": len(out), "failed": failed}, ensure_ascii=False, indent=2),
  encoding="utf-8",
)
if len(out) < 300:
  raise SystemExit(f"Need 300, got {len(out)}. failed={len(failed)}")

def js_str(s):
  return json.dumps(s, ensure_ascii=False)

lines = [
  "/**",
  " * 세계 랜드마크 300곳 — Wikipedia 이미지 매칭",
  " * 생성: scripts/build_landmarks.py",
  " */",
  "(function () {",
  "  window.SB_DATA = window.SB_DATA || {};",
  "  window.SB_DATA.landmarks = [",
]
for it in out:
  aliases = ", ".join(js_str(a) for a in it["aliases"])
  lines.append(
    "    {"
    f"name:{js_str(it['name'])}, "
    f"aliases:[{aliases}], "
    f"country:{js_str(it['country'])}, "
    f"difficulty:{js_str(it['difficulty'])}, "
    f"image:{js_str(it['image'])}, "
    f"wiki:{js_str(it['wiki'])}"
    "},"
  )
lines += [
  "  ];",
  "  console.info('[gaming_SB] landmarks loaded:', SB_DATA.landmarks.length);",
  "})();",
  "",
]
(ROOT / "js" / "landmarks.js").write_text("\n".join(lines), encoding="utf-8")
print("wrote landmarks.js", len(out))
