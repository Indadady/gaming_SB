# -*- coding: utf-8 -*-
import re
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "js" / "flags.js"
t = p.read_text(encoding="utf-8")
extra = {
    "gy": "남아메리카 북부의 나라로, 열대우림과 다양한 문화가 있어요.",
    "sr": "남아메리카 북부의 작은 나라로, 열대 자연과 강이 많아요.",
    "pr": "카리브해의 섬으로, 해변과 스페인·미국 문화가 섞여 있어요.",
    "bs": "카리브해의 섬나라로, 맑은 바다와 산호초로 유명해요.",
    "bb": "카리브해의 섬나라로, 설탕과 해변 휴양으로 알려져 있어요.",
    "tt": "카리브해의 섬나라로, 카니발과 음악으로 유명해요.",
    "fo": "북대서양의 섬으로, 절벽과 양 목장 풍경이 유명해요.",
    "gl": "세계 큰 섬 중 하나로, 빙하와 피오르드가 장관이에요.",
    "gu": "태평양의 섬으로, 열대 해변과 여행지로 알려져 있어요.",
    "mp": "태평양의 섬들로, 맑은 바다와 산호초가 유명해요.",
    "as": "남태평양의 섬으로, 폴리네시아 문화가 남아 있어요.",
    "ck": "남태평양의 섬들로, 산호초와 휴양지로 유명해요.",
    "pf": "남태평양의 섬들로, 보라보라 같은 환초로 세계적으로 유명해요.",
    "nc": "남태평양의 섬으로, 산호초와 독특한 자연이 있어요.",
}
for code, blurb in extra.items():
    pat = re.compile(rf'(code: "{code}",[\s\S]*?blurb: ")([^"]*)(")')
    t2, n = pat.subn(rf"\1{blurb}\3", t, count=1)
    print(code, n)
    t = t2
p.write_text(t, encoding="utf-8")
print("done")
