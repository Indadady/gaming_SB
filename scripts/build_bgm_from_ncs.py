# -*- coding: utf-8 -*-
"""Rebuild js/bgm.js playlist from verified ncs-tracks.json while keeping player logic."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
tracks = json.loads((ROOT / "scripts" / "ncs-tracks.json").read_text(encoding="utf-8"))
# de-dupe by youtubeId preserving order
seen = set()
uniq = []
for t in tracks:
  if t["youtubeId"] in seen:
    continue
  seen.add(t["youtubeId"])
  uniq.append(t)

bgm_path = ROOT / "js" / "bgm.js"
src = bgm_path.read_text(encoding="utf-8")

def js_str(s):
  # Keep credits on one line so the generated JS stays valid
  return json.dumps(" · ".join(str(s).splitlines()), ensure_ascii=False)

lines = ["  const tracks = ["]
for t in uniq:
  lines.append("    {")
  lines.append(f"      title: {js_str(t['title'])},")
  lines.append(f"      artist: {js_str(t['artist'])},")
  lines.append(f"      youtubeId: {js_str(t['youtubeId'])},")
  lines.append(f"      ncs: {js_str(t['ncs'])},")
  lines.append(f"      credit: {js_str(t['credit'])}")
  lines.append("    },")
lines.append("  ];")
tracks_block = "\n".join(lines)

# Replace tracks array between markers
new_src, n = re.subn(
  r"  // Official NCS YouTube uploads only \(verified via oEmbed\)\n  const tracks = \[[\s\S]*?\n  \];",
  "  // Official NCS YouTube uploads only (verified via oEmbed)\n" + tracks_block,
  src,
  count=1,
)
if n != 1:
  raise SystemExit("failed to replace tracks block")

bgm_path.write_text(new_src, encoding="utf-8")
print("wrote", len(uniq), "tracks to js/bgm.js")
