# -*- coding: utf-8 -*-
import json
import random
import re
from collections import Counter
from pathlib import Path

data = json.loads(
    re.search(r"celebrities = (\[.*\]);", Path("js/celebrities.js").read_text(encoding="utf-8"), re.S).group(1)
)
print("total", len(data))
print("mix", dict(Counter(x["category"] for x in data)))
assert len(data) == 1000
assert all(x.get("image") and x.get("hint") and "무엇일까요" in x["hint"] for x in data)
random.seed(42)
print("samples:")
for cat in ["youtuber", "sports", "music", "history", "film", "tech"]:
    xs = [x for x in data if x["category"] == cat]
    for x in random.sample(xs, 3):
        print(" ", cat, x["name"], "=>", x["wiki"], "|", x["hint"][:42])
print("OK")
