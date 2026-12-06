# -*- coding: utf-8 -*-
import re
from pathlib import Path
text = Path("js/landmarks.js").read_text(encoding="utf-8")
names = re.findall(r'name:\s*"([^"]+)"', text)
print("count", len(names))
no_h = [n for n in names if not re.search(r"[가-힣]", n)]
print("no hangul", len(no_h))
for n in no_h:
  print(n)
