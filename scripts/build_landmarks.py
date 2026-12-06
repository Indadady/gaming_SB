# -*- coding: utf-8 -*-
"""MediaWiki pageimages 배치 조회로 랜드마크 100곳 이미지 확정 매칭."""
import json, time, urllib.request, urllib.parse, ssl, pathlib, re

LANDMARKS = [
  ("에펠탑", ["eiffel tower", "에펠 탑"], "프랑스 · 파리", "easy", "Eiffel_Tower"),
  ("자유의 여신상", ["statue of liberty", "자유의여신상"], "미국 · 뉴욕", "easy", "Statue_of_Liberty"),
  ("타지마할", ["taj mahal", "타지 마할"], "인도 · 아그라", "easy", "Taj_Mahal"),
  ("피사의 사탑", ["leaning tower of pisa", "피사 사탑"], "이탈리아 · 피사", "easy", "Leaning_Tower_of_Pisa"),
  ("만리장성", ["great wall", "great wall of china"], "중국", "easy", "Great_Wall_of_China"),
  ("콜로세움", ["colosseum", "콜로세오"], "이탈리아 · 로마", "easy", "Colosseum"),
  ("기자 피라미드", ["giza pyramids", "피라미드"], "이집트 · 기자", "easy", "Giza_pyramid_complex"),
  ("빅벤", ["big ben", "엘리자베스 타워"], "영국 · 런던", "easy", "Big_Ben"),
  ("타워브리지", ["tower bridge"], "영국 · 런던", "easy", "Tower_Bridge"),
  ("버킹엄 궁전", ["buckingham palace"], "영국 · 런던", "easy", "Buckingham_Palace"),
  ("시드니 오페라 하우스", ["sydney opera house"], "호주 · 시드니", "easy", "Sydney_Opera_House"),
  ("그리스도상", ["christ the redeemer", "리우 그리스도상"], "브라질 · 리우", "easy", "Christ_the_Redeemer_(statue)"),
  ("금문교", ["golden gate bridge"], "미국 · 샌프란시스코", "easy", "Golden_Gate_Bridge"),
  ("나이아가라 폭포", ["niagara falls"], "캐나다/미국", "easy", "Niagara_Falls"),
  ("그랜드캐년", ["grand canyon"], "미국 · 애리조나", "easy", "Grand_Canyon"),
  ("후지산", ["mount fuji", "마운트 후지"], "일본", "easy", "Mount_Fuji"),
  ("도쿄 타워", ["tokyo tower"], "일본 · 도쿄", "easy", "Tokyo_Tower"),
  ("N서울타워", ["n seoul tower", "남산타워", "서울타워"], "한국 · 서울", "easy", "N_Seoul_Tower"),
  ("경복궁", ["gyeongbokgung"], "한국 · 서울", "easy", "Gyeongbokgung"),
  ("불국사", ["bulguksa"], "한국 · 경주", "easy", "Bulguksa"),
  ("성산일출봉", ["seongsan ilchulbong"], "한국 · 제주", "easy", "Seongsan_Ilchulbong"),
  ("스핑크스", ["great sphinx"], "이집트 · 기자", "easy", "Great_Sphinx_of_Giza"),
  ("아부심벨 신전", ["abu simbel"], "이집트", "easy", "Abu_Simbel"),
  ("성 바실리 대성당", ["saint basil's cathedral", "성바실리"], "러시아 · 모스크바", "easy", "Saint_Basil's_Cathedral"),
  ("붉은 광장", ["red square"], "러시아 · 모스크바", "easy", "Red_Square"),
  ("개선문", ["arc de triomphe"], "프랑스 · 파리", "easy", "Arc_de_Triomphe"),
  ("루브르 박물관", ["louvre", "루브르"], "프랑스 · 파리", "easy", "Louvre"),
  ("노트르담 대성당", ["notre-dame", "노트르담"], "프랑스 · 파리", "easy", "Notre-Dame_de_Paris"),
  ("브란덴부르크 문", ["brandenburg gate"], "독일 · 베를린", "easy", "Brandenburg_Gate"),
  ("파르테논 신전", ["parthenon"], "그리스 · 아테네", "easy", "Parthenon"),
  ("산마르코 광장", ["piazza san marco"], "이탈리아 · 베네치아", "easy", "Piazza_San_Marco"),
  ("리알토 다리", ["rialto bridge"], "이탈리아 · 베네치아", "easy", "Rialto_Bridge"),
  ("판테온", ["pantheon"], "이탈리아 · 로마", "easy", "Pantheon,_Rome"),
  ("포로 로마노", ["roman forum"], "이탈리아 · 로마", "easy", "Roman_Forum"),
  ("화이트하우스", ["white house", "백악관"], "미국 · 워싱턴 D.C.", "easy", "White_House"),
  ("마추픽추", ["machu picchu"], "페루", "medium", "Machu_Picchu"),
  ("부르즈 할리파", ["burj khalifa"], "UAE · 두바이", "medium", "Burj_Khalifa"),
  ("사그라다 파밀리아", ["sagrada familia"], "스페인 · 바르셀로나", "medium", "Sagrada_Família"),
  ("알함브라", ["alhambra"], "스페인 · 그라나다", "medium", "Alhambra"),
  ("구엘 공원", ["park guell", "park güell"], "스페인 · 바르셀로나", "medium", "Park_Güell"),
  ("페트라", ["petra"], "요르단", "medium", "Petra"),
  ("앙코르와트", ["angkor wat"], "캄보디아", "medium", "Angkor_Wat"),
  ("치첸이트사", ["chichen itza"], "멕시코", "medium", "Chichen_Itza"),
  ("테오티우아칸", ["teotihuacan"], "멕시코", "medium", "Teotihuacan"),
  ("스톤헨지", ["stonehenge"], "영국", "medium", "Stonehenge"),
  ("런던탑", ["tower of london"], "영국 · 런던", "medium", "Tower_of_London"),
  ("에든버러 성", ["edinburgh castle"], "영국 · 스코틀랜드", "medium", "Edinburgh_Castle"),
  ("피렌체 두오모", ["florence cathedral"], "이탈리아 · 피렌체", "medium", "Florence_Cathedral"),
  ("밀라노 대성당", ["milan cathedral"], "이탈리아 · 밀라노", "medium", "Milan_Cathedral"),
  ("폼페이", ["pompeii"], "이탈리아", "medium", "Pompeii"),
  ("산토리니", ["santorini"], "그리스", "medium", "Santorini"),
  ("아크로폴리스", ["acropolis of athens"], "그리스 · 아테네", "medium", "Acropolis_of_Athens"),
  ("블루 모스크", ["blue mosque"], "튀르키예 · 이스탄불", "medium", "Blue_Mosque,_Istanbul"),
  ("하기아 소피아", ["hagia sophia"], "튀르키예 · 이스탄불", "medium", "Hagia_Sophia"),
  ("카파도키아", ["cappadocia"], "튀르키예", "medium", "Cappadocia"),
  ("페트로나스 트윈타워", ["petronas towers"], "말레이시아 · 쿠알라룸푸르", "medium", "Petronas_Towers"),
  ("마리나 베이 샌즈", ["marina bay sands"], "싱가포르", "medium", "Marina_Bay_Sands"),
  ("머라이언", ["merlion"], "싱가포르", "medium", "Merlion"),
  ("타이베이 101", ["taipei 101"], "대만 · 타이베이", "medium", "Taipei_101"),
  ("자금성", ["forbidden city", "고궁"], "중국 · 베이징", "medium", "Forbidden_City"),
  ("톈안먼", ["tiananmen", "천안문"], "중국 · 베이징", "medium", "Tiananmen"),
  ("동방명주", ["oriental pearl tower"], "중국 · 상하이", "medium", "Oriental_Pearl_Tower"),
  ("홍콩 빅토리아 하버", ["victoria harbour", "홍콩"], "홍콩", "medium", "Victoria_Harbour"),
  ("할슈타트", ["hallstatt"], "오스트리아", "medium", "Hallstatt"),
  ("프라하 성", ["prague castle"], "체코 · 프라하", "medium", "Prague_Castle"),
  ("호비튼", ["hobbiton"], "뉴질랜드", "medium", "Hobbiton_Movie_Set"),
  ("엠파이어스테이트 빌딩", ["empire state building"], "미국 · 뉴욕", "medium", "Empire_State_Building"),
  ("타임스스퀘어", ["times square"], "미국 · 뉴욕", "medium", "Times_Square"),
  ("러시모어산", ["mount rushmore"], "미국", "medium", "Mount_Rushmore"),
  ("몽생미셸", ["mont-saint-michel", "mont saint michel"], "프랑스", "hard", "Mont-Saint-Michel"),
  ("노이슈반슈타인 성", ["neuschwanstein"], "독일", "hard", "Neuschwanstein_Castle"),
  ("쾰른 대성당", ["cologne cathedral"], "독일 · 쾰른", "hard", "Cologne_Cathedral"),
  ("체스키크룸로프", ["cesky krumlov"], "체코", "hard", "Český_Krumlov"),
  ("헝가리 국회의사당", ["hungarian parliament building"], "헝가리 · 부다페스트", "hard", "Hungarian_Parliament_Building"),
  ("쇤브룬 궁전", ["schoenbrunn", "schönbrunn palace"], "오스트리아 · 빈", "hard", "Schönbrunn_Palace"),
  ("마테호른", ["matterhorn"], "스위스/이탈리아", "hard", "Matterhorn"),
  ("성 베드로 대성당", ["st. peter's basilica"], "바티칸", "hard", "St._Peter's_Basilica"),
  ("시스티나 성당", ["sistine chapel"], "바티칸", "hard", "Sistine_Chapel"),
  ("베수비오 화산", ["mount vesuvius"], "이탈리아", "hard", "Mount_Vesuvius"),
  ("셰이크 자예드 모스크", ["sheikh zayed grand mosque"], "UAE · 아부다비", "hard", "Sheikh_Zayed_Grand_Mosque"),
  ("황금사원", ["golden temple"], "인도 · 암리차르", "hard", "Golden_Temple"),
  ("보로부두르", ["borobudur"], "인도네시아", "hard", "Borobudur"),
  ("따나롯 사원", ["tanah lot"], "인도네시아 · 발리", "hard", "Tanah_Lot"),
  ("바이욘 사원", ["bayon"], "캄보디아", "hard", "Bayon"),
  ("바간", ["bagan"], "미얀마", "hard", "Bagan"),
  ("하롱베이", ["ha long bay"], "베트남", "hard", "Ha_Long_Bay"),
  ("울루루", ["uluru", "ayers rock"], "호주", "hard", "Uluru"),
  ("그레이트 배리어 리프", ["great barrier reef"], "호주", "hard", "Great_Barrier_Reef"),
  ("모아이", ["moai", "이스터섬"], "칠레 · 이스터섬", "hard", "Moai"),
  ("이과수 폭포", ["iguazu falls"], "아르헨티나/브라질", "hard", "Iguazu_Falls"),
  ("토레스델파이네", ["torres del paine"], "칠레", "hard", "Torres_del_Paine_National_Park"),
  ("갈라파고스 제도", ["galapagos"], "에콰도르", "hard", "Galápagos_Islands"),
  ("오로라", ["aurora", "northern lights"], "아이슬란드/북극", "hard", "Aurora"),
  ("포탈라궁", ["potala palace", "포탈라 궁"], "중국 · 라사", "hard", "Potala_Palace"),
  ("메사버드", ["mesa verde"], "미국", "hard", "Mesa_Verde_National_Park"),
  ("우슈말", ["uxmal"], "멕시코", "hard", "Uxmal"),
  ("팔렌케", ["palenque"], "멕시코", "hard", "Palenque"),
  ("트로이 유적", ["troy"], "튀르키예", "hard", "Troy"),
  ("페르세폴리스", ["persepolis"], "이란", "hard", "Persepolis"),
  ("레기스탄", ["registan", "samarkand"], "우즈베키스탄 · 사마르칸트", "hard", "Registan"),
]

assert len(LANDMARKS) == 100, len(LANDMARKS)

ctx = ssl.create_default_context()
UA = {"User-Agent": "gaming_SB/1.0 (educational; Father-Son Sebastian)"}

def fetch_json(url, retries=5):
  for i in range(retries):
    try:
      req = urllib.request.Request(url, headers=UA)
      with urllib.request.urlopen(req, context=ctx, timeout=40) as r:
        return json.loads(r.read().decode("utf-8"))
    except Exception as e:
      wait = 2 + i * 2
      print("retry", i + 1, e, "sleep", wait)
      time.sleep(wait)
  raise RuntimeError("failed after retries: " + url)

def batch_thumbs(titles):
  # MediaWiki allows up to 50 titles
  joined = "|".join(titles)
  qs = urllib.parse.urlencode({
    "action": "query",
    "format": "json",
    "prop": "pageimages|info",
    "inprop": "url",
    "piprop": "thumbnail|name",
    "pithumbsize": "960",
    "titles": joined,
    "redirects": "1",
  })
  data = fetch_json("https://en.wikipedia.org/w/api.php?" + qs)
  pages = data.get("query", {}).get("pages", {})
  # normalize redirects map
  redirects = {r["from"]: r["to"] for r in data.get("query", {}).get("redirects", [])}
  normalized = {n["from"]: n["to"] for n in data.get("query", {}).get("normalized", [])}
  by_title = {}
  for p in pages.values():
    by_title[p.get("title")] = p
  return by_title, redirects, normalized

def resolve(title, by_title, redirects, normalized):
  t = title.replace("_", " ")
  t = normalized.get(t, t)
  t = redirects.get(t, t)
  # try exact and common variants
  for key in (t, title, title.replace("_", " ")):
    if key in by_title:
      return by_title[key]
  # fuzzy: case-insensitive
  low = {k.lower(): v for k, v in by_title.items()}
  return low.get(t.lower()) or low.get(title.replace("_", " ").lower())

chunks = [LANDMARKS[i:i+40] for i in range(0, len(LANDMARKS), 40)]
merged_pages = {}
all_redirects = {}
all_normalized = {}
for chunk in chunks:
  titles = [x[4] for x in chunk]
  by_title, redirects, normalized = batch_thumbs(titles)
  merged_pages.update(by_title)
  all_redirects.update(redirects)
  all_normalized.update(normalized)
  print("batch ok", len(by_title))
  time.sleep(1.2)

out = []
failed = []
for name, aliases, country, diff, title in LANDMARKS:
  page = resolve(title, merged_pages, all_redirects, all_normalized)
  thumb = ((page or {}).get("thumbnail") or {}).get("source")
  if not thumb:
    failed.append({"name": name, "wiki": title, "page": (page or {}).get("title")})
    print("FAIL", name, title)
    continue
  thumb = re.sub(r"/\d+px-", "/960px-", thumb)
  out.append({
    "name": name,
    "aliases": aliases,
    "country": country,
    "difficulty": diff,
    "wiki": title,
    "image": thumb,
  })
  print("OK", name)

print("built", len(out), "failed", len(failed))
pathlib.Path("scripts/landmark-build.json").write_text(
  json.dumps({"items": out, "failed": failed}, ensure_ascii=False, indent=2),
  encoding="utf-8",
)

if len(out) < 100:
  # fallback individual summary for failures only
  for f in failed:
    api = "https://en.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(f["wiki"])
    try:
      data = fetch_json(api)
      thumb = (data.get("thumbnail") or {}).get("source") or (data.get("originalimage") or {}).get("source")
      if not thumb:
        continue
      thumb = re.sub(r"/\d+px-", "/960px-", thumb)
      meta = next(x for x in LANDMARKS if x[4] == f["wiki"])
      out.append({
        "name": meta[0],
        "aliases": meta[1],
        "country": meta[2],
        "difficulty": meta[3],
        "wiki": meta[4],
        "image": thumb,
      })
      print("RECOVERED", meta[0])
      time.sleep(0.5)
    except Exception as e:
      print("STILL FAIL", f["name"], e)

# keep order of LANDMARKS
order = {x[4]: i for i, x in enumerate(LANDMARKS)}
out.sort(key=lambda it: order.get(it["wiki"], 999))
out = out[:100]
if len(out) < 100:
  raise SystemExit(f"Need 100, got {len(out)}")

def js_str(s):
  return json.dumps(s, ensure_ascii=False)

lines = [
  "/**",
  " * 세계 랜드마크 100곳 — Wikipedia pageimages와 1:1 매칭",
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
pathlib.Path("js/landmarks.js").write_text("\n".join(lines), encoding="utf-8")
print("wrote js/landmarks.js", len(out))
