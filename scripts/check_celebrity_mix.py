# -*- coding: utf-8 -*-
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

t = Path("js/celebrities.js").read_text(encoding="utf-8")
d = json.loads(re.search(r"celebrities = (\[.*\]);", t, re.S).group(1))

rules = [
    ("youtuber", ["유튜버", "유튜브", "mrbeast", "미스터비스트", "허팝", "도티", "잠뜰", "침착", "스트리머", "피디파이", "퓨디", "잭셉", "아이쇼스", "흔한남매", "보겸", "영국남자", "마크플러"]),
    ("sports", ["축구", "농구", "야구", "테니스", "수영", "육상", "골프", "F1", "복싱", "배구", "피겨", "양궁", "바둑", "프로게이머", "LoL", "NBA", "MLB", "올림픽", "투수", "타자", "선수", "스프린터", "드라이버", "UFC", "숏트랙", "체조"]),
    ("music", ["가수", "그룹", "걸그룹", "보이그룹", "아이돌", "래퍼", "팝", "디바", "밴드", "보컬", "K-pop", "트로트", "멤버", "뮤지션", "싱어", "프로듀서"]),
    ("history_science", ["왕", "장군", "독립", "과학자", "발명가", "물리학", "작곡가", "화가", "시인", "철학", "대통령", "인권", "황제", "여왕", "천재", "노벨", "한글", "거북선", "상대성", "만유인력", "우주비행사"]),
    ("film", ["배우", "감독", "영화", "드라마", "애니메이션", "디즈니", "캐릭터", "히어로", "포켓몬", "마블", "닌텐도", "주인공", "모델", "지브리"]),
    ("tech", ["창업", "사업가", "CEO", "테슬라", "애플", "마이크로소프트", "아마존", "메타", "페이스북", "엔비디아", "기업인", "스페이스X"]),
]


def cat(item):
    blob = " ".join([item.get("name", ""), item.get("hint", ""), " ".join(item.get("aliases") or [])])
    low = blob.lower()
    for key, kws in rules:
        if any(k.lower() in low for k in kws):
            return key
    return "other"


counts = Counter()
by = defaultdict(list)
for x in d:
    c = cat(x)
    counts[c] += 1
    by[c].append(x["name"])

target = {
    "youtuber": 150,
    "sports": 200,
    "music": 200,
    "history_science": 150,
    "film": 150,
    "tech": 150,
}
labels = {
    "youtuber": "유튜버",
    "sports": "스포츠",
    "music": "K-POP/팝",
    "history_science": "역사·위인·과학",
    "film": "영화·애니·게임",
    "tech": "IT·기업가",
    "other": "기타",
}

total = len(d)
print("TOTAL", total)
print("")
print(f"{'cat':<16} {'now':>5} {'target':>7} {'now%':>7} {'tgt%':>7} {'gap':>7}")
for k in ["youtuber", "sports", "music", "history_science", "film", "tech", "other"]:
    cur = counts.get(k, 0)
    tgt = target.get(k)
    curp = cur / total * 100 if total else 0
    tgtp = (tgt / 1000 * 100) if tgt else 0
    gap = (cur - tgt) if tgt is not None else cur
    print(f"{labels[k]:<16} {cur:>5} {str(tgt) if tgt is not None else '-':>7} {curp:>6.1f}% {tgtp:>6.1f}% {gap:>7}")

print("")
for k in ["youtuber", "sports", "music", "history_science", "film", "tech", "other"]:
    names = by[k]
    preview = ", ".join(names[:15])
    more = f" ...(+{len(names)-15})" if len(names) > 15 else ""
    print(f"[{labels[k]}] {len(names)}명")
    print(" ", preview + more)
    print("")
