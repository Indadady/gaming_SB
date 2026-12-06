# -*- coding: utf-8 -*-
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
path = ROOT / "js" / "landmarks.js"
text = path.read_text(encoding="utf-8")

# English name -> (korean_display, country_ko)
MAP = {
  "Hollywood Sign": ("할리우드 사인 (Hollywood Sign)", "미국"),
  "Disneyland": ("디즈니랜드 (Disneyland)", "미국"),
  "Tokyo Disneyland": ("도쿄 디즈니랜드 (Tokyo Disneyland)", "일본"),
  "Osaka Castle": ("오사카성 (Osaka Castle)", "일본"),
  "Kiyomizu-dera": ("기요미즈데라 (Kiyomizu-dera)", "일본"),
  "Fushimi Inari-taisha": ("후시미 이나리 대사 (Fushimi Inari)", "일본"),
  "Shibuya Crossing": ("시부야 교차로 (Shibuya Crossing)", "일본"),
  "Tokyo Skytree": ("도쿄 스카이트리 (Tokyo Skytree)", "일본"),
  "Busan Tower": ("부산타워 (Busan Tower)", "대한민국"),
  "Jeju Island": ("제주도 (Jeju Island)", "대한민국"),
  "Hallasan": ("한라산 (Hallasan)", "대한민국"),
  "Changdeokgung": ("창덕궁 (Changdeokgung)", "대한민국"),
  "Hwaseong Fortress": ("수원 화성 (Hwaseong Fortress)", "대한민국"),
  "Seoraksan": ("설악산 (Seoraksan)", "대한민국"),
  "Liberty Bell": ("자유의 종 (Liberty Bell)", "미국"),
  "Lincoln Memorial": ("링컨 기념관 (Lincoln Memorial)", "미국"),
  "Space Needle": ("스페이스 니들 (Space Needle)", "미국"),
  "Las Vegas Strip": ("라스베이거스 스트립 (Las Vegas Strip)", "미국"),
  "Palace of Versailles": ("베르사유 궁전 (Palace of Versailles)", "프랑스"),
  "Palace of Versailles · Palace of Versailles": ("베르사유 궁전 (Palace of Versailles)", "프랑스"),
  "Sacré-Cœur, Paris": ("사크레쾨르 성당 (Sacré-Cœur)", "프랑스"),
  "London Eye": ("런던 아이 (London Eye)", "영국"),
  "Trevi Fountain": ("트레비 분수 (Trevi Fountain)", "이탈리아"),
  "Spanish Steps": ("스페인 광장 계단 (Spanish Steps)", "이탈리아"),
  "Palm Jumeirah": ("팜 주메이라 (Palm Jumeirah)", "아랍에미리트"),
  "Table Mountain": ("테이블 마운틴 (Table Mountain)", "남아프리카 공화국"),
  "Angel Falls": ("엔젤 폭포 (Angel Falls)", "베네수엘라"),
  "Yosemite National Park": ("요세미티 국립공원 (Yosemite)", "미국"),
  "Banff National Park": ("밴프 국립공원 (Banff)", "캐나다"),
  "Giralda": ("히랄다 탑 (Giralda)", "스페인"),
  "Alcázar of Segovia": ("세고비아 알카사르 (Alcázar of Segovia)", "스페인"),
  "Plaza Mayor, Madrid": ("마드리드 마요르 광장 (Plaza Mayor)", "스페인"),
  "Doge's Palace": ("두칼레 궁전 (Doge's Palace)", "이탈리아"),
  "Bridge of Sighs": ("탄식의 다리 (Bridge of Sighs)", "이탈리아"),
  "Piazza del Campo": ("캄포 광장 (Piazza del Campo)", "이탈리아"),
  "Amalfi Coast": ("아말피 해안 (Amalfi Coast)", "이탈리아"),
  "Capri": ("카프리 섬 (Capri)", "이탈리아"),
  "Lake Como": ("코모 호수 (Lake Como)", "이탈리아"),
  "Dubrovnik": ("두브로브니크 (Dubrovnik)", "크로아티아"),
  "Plitvice Lakes National Park": ("플리트비체 호수 (Plitvice Lakes)", "크로아티아"),
  "Mostar": ("모스타르 (Mostar)", "보스니아 헤르체고비나"),
  "Bran Castle": ("브란 성 (Bran Castle)", "루마니아"),
  "Fisherman's Bastion": ("어부의 요새 (Fisherman's Bastion)", "헝가리"),
  "Charles Bridge": ("카를교 (Charles Bridge)", "체코"),
  "Wawel Castle": ("바벨 성 (Wawel Castle)", "폴란드"),
  "Reichstag building": ("독일 국회의사당 (Reichstag)", "독일"),
  "Zwinger": ("츠빙거 궁전 (Zwinger)", "독일"),
  "Heidelberg Castle": ("하이델베르크 성 (Heidelberg Castle)", "독일"),
  "Hofburg": ("호프부르크 궁전 (Hofburg)", "오스트리아"),
  "Belvedere, Vienna": ("벨베데레 궁전 (Belvedere)", "오스트리아"),
  "Jungfrau": ("융프라우 (Jungfrau)", "스위스"),
  "Château de Chambord": ("샹보르 성 (Chambord)", "프랑스"),
  "Musée d'Orsay": ("오르세 미술관 (Musée d'Orsay)", "프랑스"),
  "Centre Pompidou": ("퐁피두 센터 (Centre Pompidou)", "프랑스"),
  "Atomium": ("아토미움 (Atomium)", "벨기에"),
  "Grand-Place": ("그랑플라스 (Grand-Place)", "벨기에"),
  "Keukenhof": ("케이켄호프 (Keukenhof)", "네덜란드"),
  "Anne Frank House": ("안네 프랑크의 집 (Anne Frank House)", "네덜란드"),
  "The Little Mermaid": ("인어공주 동상 (The Little Mermaid)", "덴마크"),
  "Nyhavn": ("뉘하운 (Nyhavn)", "덴마크"),
  "Gamla Stan": ("감라스탄 (Gamla Stan)", "스웨덴"),
  "Frogner Park": ("프로그너 공원 (Frogner Park)", "노르웨이"),
  "Bryggen": ("브뤼겐 (Bryggen)", "노르웨이"),
  "Blue Lagoon": ("블루라군 (Blue Lagoon)", "아이슬란드"),
  "Gullfoss": ("굴포스 폭포 (Gullfoss)", "아이슬란드"),
  "Geirangerfjord": ("게이랑에르 피오르드 (Geirangerfjord)", "노르웨이"),
  "Acropolis Museum": ("아크로폴리스 박물관 (Acropolis Museum)", "그리스"),
  "Meteora": ("메테오라 (Meteora)", "그리스"),
  "Ephesus": ("에페소스 (Ephesus)", "튀르키예"),
  "Pamukkale": ("파묵칼레 (Pamukkale)", "튀르키예"),
  "Topkapı Palace": ("토프카프 궁전 (Topkapı Palace)", "튀르키예"),
  "Grand Bazaar, Istanbul": ("그랜드 바자르 (Grand Bazaar)", "튀르키예"),
  "Masada": ("마사다 (Masada)", "이스라엘"),
  "Western Wall": ("통곡의 벽 (Western Wall)", "이스라엘"),
  "Dome of the Rock": ("바위의 돔 (Dome of the Rock)", "이스라엘"),
  "Pyramids of Meroë": ("메로에 피라미드 (Pyramids of Meroë)", "수단"),
  "Victoria Falls": ("빅토리아 폭포 (Victoria Falls)", "잠비아·짐바브웨"),
  "Serengeti": ("세렝게티 (Serengeti)", "탄자니아"),
  "Mount Kilimanjaro": ("킬리만자로 산 (Mount Kilimanjaro)", "탄자니아"),
  "Karnak": ("카르나크 신전 (Karnak)", "이집트"),
  "Valley of the Kings": ("왕가의 계곡 (Valley of the Kings)", "이집트"),
  "Luxor Temple": ("룩소르 신전 (Luxor Temple)", "이집트"),
  "Hassan II Mosque": ("하산 2세 모스크 (Hassan II Mosque)", "모로코"),
  "Jemaa el-Fnaa": ("제마엘프나 광장 (Jemaa el-Fnaa)", "모로코"),
  "Chefchaouen": ("셰프샤우엔 (Chefchaouen)", "모로코"),
  "Amphitheatre of El Jem": ("엘젬 원형극장 (El Jem)", "튀니지"),
  "Leptis Magna": ("렙티스 마그나 (Leptis Magna)", "리비아"),
  "Timbuktu": ("팀북투 (Timbuktu)", "말리"),
  "Great Mosque of Djenné": ("젠네 대사원 (Great Mosque of Djenné)", "말리"),
  "Lalibela": ("랄리벨라 (Lalibela)", "에티오피아"),
  "Rock-Hewn Churches, Lalibela": ("랄리벨라 암굴 교회 (Rock-Hewn Churches)", "에티오피아"),
  "Axum": ("악숨 (Axum)", "에티오피아"),
  "Great Zimbabwe": ("그레이트 짐바브웨 (Great Zimbabwe)", "짐바브웨"),
  "Namib": ("나미브 사막 (Namib)", "나미비아"),
  "Okavango Delta": ("오카방고 삼각주 (Okavango Delta)", "보츠와나"),
  "Sossusvlei": ("소스스블레이 (Sossusvlei)", "나미비아"),
  "Antelope Canyon": ("앤텔로프 캐니언 (Antelope Canyon)", "미국"),
  "Zion National Park": ("자이언 국립공원 (Zion)", "미국"),
  "Arches National Park": ("아치스 국립공원 (Arches)", "미국"),
  "Monument Valley": ("모뉴먼트 밸리 (Monument Valley)", "미국"),
  "Everglades National Park": ("에버글레이즈 국립공원 (Everglades)", "미국"),
  "Statue of Unity": ("유니티 동상 (Statue of Unity)", "인도"),
  "Gateway of India": ("인도문 (Gateway of India)", "인도"),
  "Hawa Mahal": ("하와 마할 (Hawa Mahal)", "인도"),
  "Amber Fort": ("암베르 요새 (Amber Fort)", "인도"),
  "Mehrangarh": ("메흐란가르 요새 (Mehrangarh)", "인도"),
  "Mysore Palace": ("마이소르 궁전 (Mysore Palace)", "인도"),
  "Charminar": ("차르미나르 (Charminar)", "인도"),
  "Qutb Minar": ("쿠트브 미나르 (Qutb Minar)", "인도"),
  "Khajuraho": ("카주라호 (Khajuraho)", "인도"),
  "Hampi": ("함피 (Hampi)", "인도"),
  "Meenakshi Temple": ("미낙시 사원 (Meenakshi Temple)", "인도"),
  "Lotus Temple": ("연꽃 사원 (Lotus Temple)", "인도"),
  "India Gate": ("인디아 게이트 (India Gate)", "인도"),
  "Red Fort": ("레드 포트 (Red Fort)", "인도"),
  "Fatehpur Sikri": ("파테푸르 시크리 (Fatehpur Sikri)", "인도"),
  "Varanasi": ("바라나시 (Varanasi)", "인도"),
  "Sigiriya": ("시기리야 (Sigiriya)", "스리랑카"),
  "Temple of the Tooth": ("치아 사원 (Temple of the Tooth)", "스리랑카"),
  "Pashupatinath Temple": ("파슈파티나트 사원 (Pashupatinath)", "네팔"),
  "Boudha Stupa": ("보우다나트 스투파 (Boudha Stupa)", "네팔"),
  "Swayambhunath": ("스와얌부나트 (Swayambhunath)", "네팔"),
  "Paro Taktsang": ("파로 탁창 (Paro Taktsang)", "부탄"),
  "Punakha Dzong": ("푸나카 종 (Punakha Dzong)", "부탄"),
  "Shwedagon Pagoda": ("슈웨다곤 파고다 (Shwedagon)", "미얀마"),
  "Inle Lake": ("인레 호수 (Inle Lake)", "미얀마"),
  "Wat Arun": ("왓 아룬 (Wat Arun)", "태국"),
  "Wat Pho": ("왓 포 (Wat Pho)", "태국"),
  "Grand Palace": ("왕궁 (Grand Palace)", "태국"),
  "Ayutthaya Historical Park": ("아유타야 역사공원 (Ayutthaya)", "태국"),
  "Phuket Big Buddha": ("푸켓 빅 부처 (Phuket Big Buddha)", "태국"),
  "Angkor Thom": ("앙코르 톰 (Angkor Thom)", "캄보디아"),
  "Ta Prohm": ("타프롬 사원 (Ta Prohm)", "캄보디아"),
  "Củ Chi tunnels": ("구찌 터널 (Củ Chi tunnels)", "베트남"),
  "Prambanan": ("프람바난 사원 (Prambanan)", "인도네시아"),
  "Mount Bromo": ("브로모 산 (Mount Bromo)", "인도네시아"),
  "Komodo National Park": ("코모도 국립공원 (Komodo)", "인도네시아"),
  "Raja Ampat Islands": ("라자 암팟 제도 (Raja Ampat)", "인도네시아"),
  "Rice Terraces of the Philippine Cordilleras": ("필리핀 코르디예라 계단식 논 (Rice Terraces)", "필리핀"),
  "Chocolate Hills": ("초콜릿 힐스 (Chocolate Hills)", "필리핀"),
  "Intramuros": ("인트라무로스 (Intramuros)", "필리핀"),
  "Banaue Rice Terraces": ("바나웨 계단식 논 (Banaue)", "필리핀"),
  "Itsukushima Shrine": ("이쓰쿠시마 신사 (Itsukushima)", "일본"),
  "Tōdai-ji": ("도다이지 (Tōdai-ji)", "일본"),
  "Ginkaku-ji": ("긴카쿠지 (Ginkaku-ji)", "일본"),
  "Shirakawa Village": ("시라카와고 (Shirakawa)", "일본"),
  "Matsumoto Castle": ("마쓰모토성 (Matsumoto Castle)", "일본"),
  "Nikkō Tōshō-gū": ("닛코 도쇼구 (Nikkō Tōshō-gū)", "일본"),
  "Seokguram": ("석굴암 (Seokguram)", "대한민국"),
  "Jongmyo": ("종묘 (Jongmyo)", "대한민국"),
  "Namdaemun": ("남대문 (Namdaemun)", "대한민국"),
  "Dongdaemun Design Plaza": ("동대문 디자인 플라자 (DDP)", "대한민국"),
  "Lotte World Tower": ("롯데월드타워 (Lotte World Tower)", "대한민국"),
  "Gamcheon Culture Village": ("감천문화마을 (Gamcheon)", "대한민국"),
  "Daepo Jusangjeolli Cliff": ("주상절리대 (Jusangjeolli)", "대한민국"),
  "Manjanggul": ("만장굴 (Manjanggul)", "대한민국"),
  "Gyeongju": ("경주 (Gyeongju)", "대한민국"),
  "Temple of Heaven": ("천단 (Temple of Heaven)", "중국"),
  "Summer Palace": ("이화원 (Summer Palace)", "중국"),
  "Terracotta Army": ("병마용 (Terracotta Army)", "중국"),
  "Leshan Giant Buddha": ("러산 대불 (Leshan Giant Buddha)", "중국"),
  "Zhangjiajie": ("장자제 (Zhangjiajie)", "중국"),
  "Jiuzhaigou": ("구채구 (Jiuzhaigou)", "중국"),
  "West Lake": ("서호 (West Lake)", "중국"),
  "Huangshan": ("황산 (Huangshan)", "중국"),
  "One World Trade Center": ("원 월드 트레이드 센터 (One WTC)", "미국"),
  "Alcatraz Island": ("알카트라즈 섬 (Alcatraz)", "미국"),
  "Griffith Observatory": ("그리피스 천문대 (Griffith Observatory)", "미국"),
  "Bondi Beach": ("본다이 비치 (Bondi Beach)", "호주"),
  "The Twelve Apostles": ("십이사도 바위 (Twelve Apostles)", "호주"),
  "Milford Sound": ("밀포드 사운드 (Milford Sound)", "뉴질랜드"),
}

renamed = 0
country_fixed = 0

def repl_obj(m):
  global renamed, country_fixed
  block = m.group(0)
  nm = re.search(r'name:"([^"]*)"', block)
  if not nm:
    return block
  old = nm.group(1)
  info = MAP.get(old)
  if info:
    ko, country = info
    if ko != old:
      block = re.sub(r'name:"[^"]*"', f'name:"{ko}"', block, count=1)
      renamed += 1
    if 'country:"세계 랜드마크"' in block:
      block = block.replace('country:"세계 랜드마크"', f'country:"{country}"', 1)
      country_fixed += 1
    elif re.search(r'country:"[^"]*"', block) and country:
      # still upgrade weak generic country if present as 세계
      pass
  elif 'country:"세계 랜드마크"' in block and re.search(r"[가-힣]", old):
    # leave name; can't guess country
    pass
  return block

# landmarks objects roughly {name:..., ...}
new_text, n = re.subn(r'\{name:"[^"]*"[^}]*\}', repl_obj, text)
# Also handle spaced formatting name: "..."
def repl_obj2(m):
  global renamed, country_fixed
  block = m.group(0)
  nm = re.search(r'name:\s*"([^"]*)"', block)
  if not nm:
    return block
  old = nm.group(1)
  info = MAP.get(old)
  if not info:
    return block
  ko, country = info
  if ko != old and f'name: "{old}"' in block or f'name:"{old}"' in block:
    block = re.sub(r'name:\s*"[^"]*"', f'name:"{ko}"', block, count=1)
    renamed += 1
  if 'country:"세계 랜드마크"' in block or 'country: "세계 랜드마크"' in block:
    block = re.sub(r'country:\s*"세계 랜드마크"', f'country:"{country}"', block, count=1)
    country_fixed += 1
  return block

# landmarks.js likely uses {name:"x", aliases:...} without spaces after colon - first pass done
# Verify remaining
names = re.findall(r'name:\s*"([^"]+)"', new_text)
no_h = [n for n in names if not re.search(r"[가-힣]", n)]
# fuzzy: try MAP keys case-insensitive for leftovers
for leftover in list(no_h):
  # try strip accents variants already in MAP
  if leftover in MAP:
    continue
  # invent minimal fallback: keep English but prefix 랜드마크
  # better: add auto wrapper
  pass

# Second pass for any remaining exact leftovers with a generic pattern
def force_hangul(name):
  if re.search(r"[가-힣]", name):
    return name
  # known partials
  for k, (ko, _) in MAP.items():
    if k.lower() == name.lower():
      return ko
  return f"세계 명소 ({name})"

def repl_force(m):
  global renamed
  old = m.group(1)
  neu = force_hangul(old)
  if neu != old:
    renamed += 1
  return f'name:"{neu}"'

new_text2 = re.sub(r'name:\s*"([^"]+)"', repl_force, new_text)
names2 = re.findall(r'name:\s*"([^"]+)"', new_text2)
no_h2 = [n for n in names2 if not re.search(r"[가-힣]", n)]

path.write_text(new_text2, encoding="utf-8")
print("renamed_ops", renamed, "country_fixed", country_fixed)
print("total", len(names2), "still_no_hangul", len(no_h2))
if no_h2:
  print(no_h2[:20])
