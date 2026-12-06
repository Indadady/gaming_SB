/**
 * NCS (NoCopyrightSounds) EDM BGM
 * NCS 공식 MP3(audio.ncs.io)를 HTML5 Audio로 재생합니다. (YouTube 광고 없음)
 * 크레딧 필수 · 상업용 배포 시 ncs.io/licensing 확인
 */
window.SB_BGM = (() => {
  const tracks = [
    {
      title: "Heroes Tonight",
      artist: "Janji feat. Johnning",
      ncs: "https://ncs.io/ht",
      audioUrl: "https://audio.ncs.io/ht/original-b3d52bae.mp3",
      credit: "Song: Janji feat. Johnning - Heroes Tonight [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/ht · Watch: https://youtu.be/3nQNiWdeH2Q"
    },
    {
      title: "On & On",
      artist: "Cartoon, Jéja feat. Daniel Levi",
      ncs: "https://ncs.io/on-and-on",
      audioUrl: "https://audio.ncs.io/onandon/original-a5ee15a1.mp3",
      credit: "Song: Cartoon, Jéja feat. Daniel Levi - On & On [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/on-and-on · Watch: https://youtu.be/K4DyBUG242c"
    },
    {
      title: "Invincible",
      artist: "DEAF KEV",
      ncs: "https://ncs.io/invincible",
      audioUrl: "https://audio.ncs.io/invincible/original-4719a409.mp3",
      credit: "Song: DEAF KEV - Invincible [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/invincible · Watch: https://youtu.be/J2X5mJ3HDYE"
    },
    {
      title: "Mortals",
      artist: "Warriyo feat. Laura Brehm",
      ncs: "https://ncs.io/mortals",
      audioUrl: "https://audio.ncs.io/mortals/original-1bcab384.mp3",
      credit: "Song: Warriyo feat. Laura Brehm - Mortals [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/mortals · Watch: https://youtu.be/yJg-Y5byMMw"
    },
    {
      title: "Blank",
      artist: "Disfigure",
      ncs: "https://ncs.io/blank",
      audioUrl: "https://audio.ncs.io/blank/original-d80f006c.mp3",
      credit: "Song: Disfigure - Blank [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/blank · Watch: https://youtu.be/p7ZsBPK656s"
    },
    {
      title: "Fearless",
      artist: "Lost Sky",
      ncs: "https://ncs.io/fearless",
      audioUrl: "https://audio.ncs.io/fearless/original-394d60f9.mp3",
      credit: "Song: Lost Sky - Fearless [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/fearless · Watch: https://youtu.be/9rujCfYXhQc"
    },
    {
      title: "Royalty",
      artist: "Egzod, Maestro Chives, Neoni",
      ncs: "https://ncs.io/royalty",
      audioUrl: "https://audio.ncs.io/royalty/original-34b6a41e.mp3",
      credit: "Song: Egzod, Maestro Chives, Neoni - Royalty [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/royalty · Watch: https://youtu.be/C5fLxtJH2Qs"
    },
    {
      title: "Sky High",
      artist: "Elektronomia",
      ncs: "https://ncs.io/skyhigh",
      audioUrl: "https://audio.ncs.io/skyhigh/original-2f69e00c.mp3",
      credit: "Song: Elektronomia - Sky High [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/skyhigh · Watch: https://youtu.be/TW9d8vYrVFQ"
    },
    {
      title: "Firefly",
      artist: "Jim Yosef",
      ncs: "https://ncs.io/jyfirefly",
      audioUrl: "https://audio.ncs.io/jyfirefly/original-835942d6.mp3",
      credit: "Song: Jim Yosef - Firefly [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/firefly · Watch: https://youtu.be/x_OwcYTNbHs"
    },
    {
      title: "Why We Lose",
      artist: "Cartoon, Jéja feat. Coleman Trapp",
      ncs: "https://ncs.io/whywelose",
      audioUrl: "https://audio.ncs.io/whywelose/original-c74297e4.mp3",
      credit: "Song: Cartoon, Jéja feat. Coleman Trapp - Why We Lose [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/whywelose · Watch: https://youtu.be/zyXmsVwZqX4"
    },
    {
      title: "Heaven",
      artist: "Elektronomia",
      ncs: "https://ncs.io/eheaven",
      audioUrl: "https://audio.ncs.io/eheaven/original-7f6e24fa.mp3",
      credit: "Song: Elektronomia - Heaven [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/eheaven · Watch: https://youtu.be/uDmgZlkOQ5w"
    },
    {
      title: "Lost",
      artist: "Tobu",
      ncs: "https://ncs.io/TLost",
      audioUrl: "https://audio.ncs.io/tlost/original-37e7eafa.mp3",
      credit: "Song: Tobu - Lost [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/TLost · Watch: https://youtu.be/G6Tv8eFu7zA"
    },
    {
      title: "Vision",
      artist: "Lost Sky",
      ncs: "https://ncs.io/VisionID",
      audioUrl: "https://audio.ncs.io/visionid/original-3ea5b8c0.mp3",
      credit: "Song: Lost Sky - Vision [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/VisionID · Watch: https://youtu.be/7RU1l8GtGOc"
    },
    {
      title: "Need You",
      artist: "Lost Sky",
      ncs: "https://ncs.io/NeedYou",
      audioUrl: "https://audio.ncs.io/needyou/original-caa52f02.mp3",
      credit: "Song: Lost Sky - Need You [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/NeedYou · Watch: https://youtu.be/ZpsV5SGa5R4"
    },
    {
      title: "H.A.Y",
      artist: "Clarx",
      ncs: "https://ncs.io/HAYID",
      audioUrl: "https://audio.ncs.io/hay/original-1ca4dc12.mp3",
      credit: "Song: Clarx - H.A.Y [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/HAYID · Watch: https://youtu.be/mj9KRKSvdbk"
    },
    {
      title: "Shine",
      artist: "Spektrem",
      ncs: "https://ncs.io/shine",
      audioUrl: "https://audio.ncs.io/shine/original-09e1f713.mp3",
      credit: "Song: Spektrem - Shine [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/shine · Watch: https://youtu.be/n4tK7LYFxI0"
    },
    {
      title: "Limitless",
      artist: "Elektronomia",
      ncs: "https://ncs.io/limitless",
      audioUrl: "https://audio.ncs.io/limitless/original-f1575695.mp3",
      credit: "Song: Elektronomia - Limitless [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/limitless · Watch: https://youtu.be/cNcy3J4x62M"
    },
    {
      title: "Feel Good",
      artist: "Syn Cole",
      ncs: "https://ncs.io/feelgood",
      audioUrl: "https://audio.ncs.io/feelgood/original-6fc042b1.mp3",
      credit: "Song: Syn Cole - Feel Good [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/feelgood · Watch: https://youtu.be/q1ULJ92aldE"
    },
    {
      title: "Destiny",
      artist: "Jim Yosef, Electro-Light, Anna Yvette, DEAF KEV & Tobu",
      ncs: "https://ncs.io/destiny",
      audioUrl: "https://audio.ncs.io/destiny/original-f50dff2d.mp3",
      credit: "Song: Jim Yosef, Electro-Light, Anna Yvette, DEAF KEV & Tobu - Destiny [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/destiny · Watch: https://youtu.be/-mMmOKHzuWc"
    },
    {
      title: "Nekozilla",
      artist: "Different Heaven",
      ncs: "https://ncs.io/nekozilla",
      audioUrl: "https://audio.ncs.io/nekozilla/original-e8b884ab.mp3",
      credit: "Song: Different Heaven - Nekozilla [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/nekozilla · Watch: https://youtu.be/6FNHe3kf8_s"
    },
    {
      title: "Symbolism",
      artist: "Electro-Light",
      ncs: "https://ncs.io/symbolism",
      audioUrl: "https://audio.ncs.io/symbolism/original-07c20c3e.mp3",
      credit: "Song: Electro-Light - Symbolism [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/symbolism · Watch: https://youtu.be/__CRWE-L45k"
    },
  ];

  let track = 0;
  let playing = false;
  let wantPlay = false;
  let audio = null;

  const creditEl = () => document.getElementById("ncs-credit");
  const nowEl = () => document.getElementById("ncs-now");
  const nowDockEl = () => document.getElementById("ncs-now-dock");

  const updateCreditUI = () => {
    const t = tracks[track % tracks.length];
    const label = `${t.artist} — ${t.title}`;
    const now = nowEl();
    const dock = nowDockEl();
    const credit = creditEl();
    if (now) now.textContent = `🎵 NCS · ${label}`;
    if (dock) {
      if (!wantPlay) dock.textContent = label;
      else dock.textContent = playing ? `▶ ${label}` : `불러오는 중 · ${label}`;
    }
    if (credit) credit.textContent = t.credit;
  };

  const ensureAudio = () => {
    if (audio) return audio;
    audio = new Audio();
    audio.preload = "metadata";
    audio.volume = 0.55;
    audio.addEventListener("playing", () => {
      playing = true;
      updateCreditUI();
    });
    audio.addEventListener("pause", () => {
      playing = false;
      updateCreditUI();
    });
    audio.addEventListener("ended", () => {
      playing = false;
      track = (track + 1) % tracks.length;
      updateCreditUI();
      if (wantPlay) playCurrent().catch(() => {});
    });
    audio.addEventListener("error", () => {
      playing = false;
      // skip broken file
      track = (track + 1) % tracks.length;
      updateCreditUI();
      if (wantPlay) {
        setTimeout(() => { playCurrent().catch(() => {}); }, 250);
      }
    });
    return audio;
  };

  const playCurrent = async () => {
    const a = ensureAudio();
    const t = tracks[track % tracks.length];
    updateCreditUI();
    const nextSrc = t.audioUrl;
    if (!a.src || !a.src.includes(nextSrc.split("/").pop())) {
      a.src = nextSrc;
      try { a.load(); } catch (_) {}
    }
    try {
      a.muted = false;
      a.volume = 0.55;
      await a.play();
      playing = true;
      updateCreditUI();
      return true;
    } catch (_) {
      // autoplay blocked — keep wantPlay so next gesture retries
      playing = false;
      updateCreditUI();
      return false;
    }
  };

  return {
    list: tracks,
    current() {
      return tracks[track % tracks.length];
    },
    async start() {
      wantPlay = true;
      updateCreditUI();
      await playCurrent();
      return this.current();
    },
    stop() {
      wantPlay = false;
      playing = false;
      try { if (audio) audio.pause(); } catch (_) {}
      updateCreditUI();
    },
    async next() {
      track = (track + 1) % tracks.length;
      updateCreditUI();
      if (wantPlay) await playCurrent();
      return this.current();
    },
    setTrack(i) {
      track = ((i % tracks.length) + tracks.length) % tracks.length;
      updateCreditUI();
    },
    getTrackIndex() {
      return track % tracks.length;
    },
    isPlaying() {
      return playing;
    },
    warmup() {
      ensureAudio();
      updateCreditUI();
    }
  };
})();
