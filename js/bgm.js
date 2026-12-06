/**
 * NCS (NoCopyrightSounds) EDM BGM
 * YouTube 공식 NCS 업로드를 스트리밍 재생합니다.
 * 크레딧: 각 트랙 페이지의 Copy credit 형식 준수
 * 참고: 상업용 게임 배포 시 ncs.io/licensing 확인
 */
window.SB_BGM = (() => {
  // Official NCS YouTube uploads only (verified via oEmbed)
  const tracks = [
    {
      title: "Heroes Tonight",
      artist: "Janji feat. Johnning",
      youtubeId: "3nQNiWdeH2Q",
      ncs: "https://ncs.io/ht",
      credit: "Song: Janji - Heroes Tonight (feat. Johnning) [NCS Release]\nMusic provided by NoCopyrightSounds\nFree Download/Stream: https://ncs.io/ht"
    },
    {
      title: "On & On",
      artist: "Cartoon, Jéja feat. Daniel Levi",
      youtubeId: "K4DyBUG242c",
      ncs: "https://ncs.io/on-and-on",
      credit: "Song: Cartoon, Jéja - On & On (feat. Daniel Levi) [NCS Release]\nMusic provided by NoCopyrightSounds\nFree Download/Stream: https://ncs.io/on-and-on"
    },
    {
      title: "Invincible",
      artist: "DEAF KEV",
      youtubeId: "J2X5mJ3HDYE",
      ncs: "https://ncs.io/invincible",
      credit: "Song: DEAF KEV - Invincible [NCS Release]\nMusic provided by NoCopyrightSounds\nFree Download/Stream: https://ncs.io/invincible"
    },
    {
      title: "Mortals",
      artist: "Warriyo feat. Laura Brehm",
      youtubeId: "yJg-Y5byMMw",
      ncs: "https://ncs.io/mortals",
      credit: "Song: Warriyo - Mortals (feat. Laura Brehm) [NCS Release]\nMusic provided by NoCopyrightSounds\nFree Download/Stream: https://ncs.io/mortals"
    },
    {
      title: "Blank",
      artist: "Disfigure",
      youtubeId: "p7ZsBPK656s",
      ncs: "https://ncs.io/blank",
      credit: "Song: Disfigure - Blank [NCS Release]\nMusic provided by NoCopyrightSounds\nFree Download/Stream: https://ncs.io/blank"
    },
    {
      title: "Fearless",
      artist: "Lost Sky",
      youtubeId: "9rujCfYXhQc",
      ncs: "https://ncs.io/fearless",
      credit: "Song: Lost Sky - Fearless [NCS Release]\nMusic provided by NoCopyrightSounds\nFree Download/Stream: https://ncs.io/fearless"
    },
    {
      title: "Royalty",
      artist: "Egzod, Maestro Chives, Neoni",
      youtubeId: "C5fLxtJH2Qs",
      ncs: "https://ncs.io/royalty",
      credit: "Song: Egzod, Maestro Chives, Neoni - Royalty [NCS Release]\nMusic provided by NoCopyrightSounds\nFree Download/Stream: https://ncs.io/royalty"
    },
    {
      title: "Sky High",
      artist: "Elektronomia",
      youtubeId: "TW9d8vYrVFQ",
      ncs: "https://ncs.io/skyhigh",
      credit: "Song: Elektronomia - Sky High [NCS Release]\nMusic provided by NoCopyrightSounds\nFree Download/Stream: https://ncs.io/skyhigh"
    }
  ];

  let track = 0;
  let playing = false;
  let ready = false;
  let player = null;
  let loadPromise = null;
  let wantPlay = false;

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
    if (dock) dock.textContent = label;
    if (credit) credit.textContent = t.credit.replace(/\n/g, " · ");
  };

  const ensureApi = () => {
    if (loadPromise) return loadPromise;
    loadPromise = new Promise((resolve) => {
      if (window.YT && window.YT.Player) {
        resolve();
        return;
      }
      const prev = window.onYouTubeIframeAPIReady;
      window.onYouTubeIframeAPIReady = () => {
        if (typeof prev === "function") prev();
        resolve();
      };
      const tag = document.createElement("script");
      tag.src = "https://www.youtube.com/iframe_api";
      document.head.appendChild(tag);
    });
    return loadPromise;
  };

  const ensurePlayer = async () => {
    await ensureApi();
    if (player) return player;
    let host = document.getElementById("ncs-player");
    if (!host) {
      host = document.createElement("div");
      host.id = "ncs-player";
      host.setAttribute("aria-hidden", "true");
      document.body.appendChild(host);
    }
    return new Promise((resolve) => {
      player = new YT.Player("ncs-player", {
        width: 200,
        height: 112,
        videoId: tracks[track % tracks.length].youtubeId,
        playerVars: {
          autoplay: 0,
          controls: 0,
          disablekb: 1,
          fs: 0,
          modestbranding: 1,
          playsinline: 1,
          rel: 0,
          origin: window.location.origin
        },
        events: {
          onReady: () => {
            ready = true;
            try { player.setVolume(45); } catch (_) {}
            updateCreditUI();
            if (wantPlay) {
              try { player.playVideo(); } catch (_) {}
            }
            resolve(player);
          },
          onStateChange: (e) => {
            // ended -> next
            if (e.data === YT.PlayerState.ENDED) {
              track = (track + 1) % tracks.length;
              updateCreditUI();
              player.loadVideoById(tracks[track].youtubeId);
            }
            if (e.data === YT.PlayerState.PLAYING) playing = true;
            if (e.data === YT.PlayerState.PAUSED || e.data === YT.PlayerState.ENDED) {
              if (e.data === YT.PlayerState.PAUSED) playing = false;
            }
          },
          onError: () => {
            // skip broken id
            track = (track + 1) % tracks.length;
            updateCreditUI();
            try { player.loadVideoById(tracks[track].youtubeId); } catch (_) {}
          }
        }
      });
    });
  };

  return {
    list: tracks,
    current() {
      return tracks[track % tracks.length];
    },
    async start() {
      wantPlay = true;
      await ensurePlayer();
      updateCreditUI();
      const t = tracks[track % tracks.length];
      try {
        const cur = player.getVideoData && player.getVideoData();
        if (!cur || cur.video_id !== t.youtubeId) {
          player.loadVideoById(t.youtubeId);
        } else {
          player.playVideo();
        }
        playing = true;
      } catch (_) {}
      return this.current();
    },
    stop() {
      wantPlay = false;
      playing = false;
      try { if (player && player.pauseVideo) player.pauseVideo(); } catch (_) {}
    },
    next() {
      track = (track + 1) % tracks.length;
      updateCreditUI();
      if (player && ready && wantPlay) {
        try { player.loadVideoById(tracks[track].youtubeId); } catch (_) {}
      }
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
    }
  };
})();
