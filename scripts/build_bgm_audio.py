# -*- coding: utf-8 -*-
"""Generate js/bgm.js HTML5 audio player from ncs-audio.json."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
tracks = json.loads((ROOT / "scripts" / "ncs-audio.json").read_text(encoding="utf-8"))
tracks = [t for t in tracks if t.get("audioUrl")]

def js_str(s):
  return json.dumps(s, ensure_ascii=False)

lines = []
for t in tracks:
  credit = t.get("credit") or (
    f"Song: {t['artist']} - {t['title']} [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: {t.get('ncs','https://ncs.io')}"
  )
  lines.append("    {")
  lines.append(f"      title: {js_str(t['title'])},")
  lines.append(f"      artist: {js_str(t['artist'])},")
  lines.append(f"      ncs: {js_str(t.get('ncs') or 'https://ncs.io')},")
  lines.append(f"      audioUrl: {js_str(t['audioUrl'])},")
  lines.append(f"      credit: {js_str(credit)}")
  lines.append("    },")
tracks_js = "\n".join(lines)

out = f'''/**
 * NCS (NoCopyrightSounds) EDM BGM
 * NCS 공식 MP3(audio.ncs.io)를 HTML5 Audio로 재생합니다. (YouTube 광고 없음)
 * 크레딧 필수 · 상업용 배포 시 ncs.io/licensing 확인
 */
window.SB_BGM = (() => {{
  const tracks = [
{tracks_js}
  ];

  let track = 0;
  let playing = false;
  let wantPlay = false;
  let audio = null;

  const creditEl = () => document.getElementById("ncs-credit");
  const nowEl = () => document.getElementById("ncs-now");
  const nowDockEl = () => document.getElementById("ncs-now-dock");

  const updateCreditUI = () => {{
    const t = tracks[track % tracks.length];
    const label = `${{t.artist}} — ${{t.title}}`;
    const now = nowEl();
    const dock = nowDockEl();
    const credit = creditEl();
    if (now) now.textContent = `🎵 NCS · ${{label}}`;
    if (dock) {{
      if (!wantPlay) dock.textContent = label;
      else dock.textContent = playing ? `▶ ${{label}}` : `불러오는 중 · ${{label}}`;
    }}
    if (credit) credit.textContent = t.credit;
  }};

  const ensureAudio = () => {{
    if (audio) return audio;
    audio = new Audio();
    audio.preload = "metadata";
    audio.volume = 0.55;
    audio.addEventListener("playing", () => {{
      playing = true;
      updateCreditUI();
    }});
    audio.addEventListener("pause", () => {{
      playing = false;
      updateCreditUI();
    }});
    audio.addEventListener("ended", () => {{
      playing = false;
      track = (track + 1) % tracks.length;
      updateCreditUI();
      if (wantPlay) playCurrent().catch(() => {{}});
    }});
    audio.addEventListener("error", () => {{
      playing = false;
      // skip broken file
      track = (track + 1) % tracks.length;
      updateCreditUI();
      if (wantPlay) {{
        setTimeout(() => {{ playCurrent().catch(() => {{}}); }}, 250);
      }}
    }});
    return audio;
  }};

  const playCurrent = async () => {{
    const a = ensureAudio();
    const t = tracks[track % tracks.length];
    updateCreditUI();
    const nextSrc = t.audioUrl;
    if (!a.src || !a.src.includes(nextSrc.split("/").pop())) {{
      a.src = nextSrc;
      try {{ a.load(); }} catch (_) {{}}
    }}
    try {{
      a.muted = false;
      a.volume = 0.55;
      await a.play();
      playing = true;
      updateCreditUI();
      return true;
    }} catch (_) {{
      // autoplay blocked — keep wantPlay so next gesture retries
      playing = false;
      updateCreditUI();
      return false;
    }}
  }};

  return {{
    list: tracks,
    current() {{
      return tracks[track % tracks.length];
    }},
    async start() {{
      wantPlay = true;
      updateCreditUI();
      await playCurrent();
      return this.current();
    }},
    stop() {{
      wantPlay = false;
      playing = false;
      try {{ if (audio) audio.pause(); }} catch (_) {{}}
      updateCreditUI();
    }},
    async next() {{
      track = (track + 1) % tracks.length;
      updateCreditUI();
      if (wantPlay) await playCurrent();
      return this.current();
    }},
    setTrack(i) {{
      track = ((i % tracks.length) + tracks.length) % tracks.length;
      updateCreditUI();
    }},
    getTrackIndex() {{
      return track % tracks.length;
    }},
    isPlaying() {{
      return playing;
    }},
    warmup() {{
      ensureAudio();
      updateCreditUI();
    }}
  }};
}})();
'''

(ROOT / "js" / "bgm.js").write_text(out, encoding="utf-8")
print("wrote js/bgm.js with", len(tracks), "audio tracks")
