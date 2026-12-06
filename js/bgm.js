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
      credit: "Song: Janji feat. Johnning - Heroes Tonight [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/ht · Watch: https://youtu.be/3nQNiWdeH2Q"
    },
    {
      title: "On & On",
      artist: "Cartoon, Jéja feat. Daniel Levi",
      youtubeId: "K4DyBUG242c",
      ncs: "https://ncs.io/on-and-on",
      credit: "Song: Cartoon, Jéja feat. Daniel Levi - On & On [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/on-and-on · Watch: https://youtu.be/K4DyBUG242c"
    },
    {
      title: "Invincible",
      artist: "DEAF KEV",
      youtubeId: "J2X5mJ3HDYE",
      ncs: "https://ncs.io/invincible",
      credit: "Song: DEAF KEV - Invincible [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/invincible · Watch: https://youtu.be/J2X5mJ3HDYE"
    },
    {
      title: "Mortals",
      artist: "Warriyo feat. Laura Brehm",
      youtubeId: "yJg-Y5byMMw",
      ncs: "https://ncs.io/mortals",
      credit: "Song: Warriyo feat. Laura Brehm - Mortals [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/mortals · Watch: https://youtu.be/yJg-Y5byMMw"
    },
    {
      title: "Blank",
      artist: "Disfigure",
      youtubeId: "p7ZsBPK656s",
      ncs: "https://ncs.io/blank",
      credit: "Song: Disfigure - Blank [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/blank · Watch: https://youtu.be/p7ZsBPK656s"
    },
    {
      title: "Fearless",
      artist: "Lost Sky",
      youtubeId: "9rujCfYXhQc",
      ncs: "https://ncs.io/fearless",
      credit: "Song: Lost Sky - Fearless [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/fearless · Watch: https://youtu.be/9rujCfYXhQc"
    },
    {
      title: "Royalty",
      artist: "Egzod, Maestro Chives, Neoni",
      youtubeId: "C5fLxtJH2Qs",
      ncs: "https://ncs.io/royalty",
      credit: "Song: Egzod, Maestro Chives, Neoni - Royalty [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/royalty · Watch: https://youtu.be/C5fLxtJH2Qs"
    },
    {
      title: "Sky High",
      artist: "Elektronomia",
      youtubeId: "TW9d8vYrVFQ",
      ncs: "https://ncs.io/skyhigh",
      credit: "Song: Elektronomia - Sky High [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/skyhigh · Watch: https://youtu.be/TW9d8vYrVFQ"
    },
    {
      title: "Firefly",
      artist: "Jim Yosef",
      youtubeId: "x_OwcYTNbHs",
      ncs: "https://ncs.io/firefly",
      credit: "Song: Jim Yosef - Firefly [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/firefly · Watch: https://youtu.be/x_OwcYTNbHs"
    },
    {
      title: "Why We Lose",
      artist: "Cartoon, Jéja feat. Coleman Trapp",
      youtubeId: "zyXmsVwZqX4",
      ncs: "https://ncs.io/whywelose",
      credit: "Song: Cartoon, Jéja feat. Coleman Trapp - Why We Lose [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/whywelose · Watch: https://youtu.be/zyXmsVwZqX4"
    },
    {
      title: "Heaven",
      artist: "Elektronomia",
      youtubeId: "uDmgZlkOQ5w",
      ncs: "https://ncs.io/eheaven",
      credit: "Song: Elektronomia - Heaven [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/eheaven · Watch: https://youtu.be/uDmgZlkOQ5w"
    },
    {
      title: "Lost",
      artist: "Tobu",
      youtubeId: "G6Tv8eFu7zA",
      ncs: "https://ncs.io/TLost",
      credit: "Song: Tobu - Lost [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/TLost · Watch: https://youtu.be/G6Tv8eFu7zA"
    },
    {
      title: "Royalty (Remix)",
      artist: "Egzod & Maestro Chives",
      youtubeId: "OhX8GC3mm74",
      ncs: "https://ncs.io/royalty",
      credit: "Song: Egzod & Maestro Chives - Royalty (Remix) [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/royalty · Watch: https://youtu.be/OhX8GC3mm74"
    },
    {
      title: "Vision",
      artist: "Lost Sky",
      youtubeId: "7RU1l8GtGOc",
      ncs: "https://ncs.io/VisionID",
      credit: "Song: Lost Sky - Vision [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/VisionID · Watch: https://youtu.be/7RU1l8GtGOc"
    },
    {
      title: "Need You",
      artist: "Lost Sky",
      youtubeId: "ZpsV5SGa5R4",
      ncs: "https://ncs.io/NeedYou",
      credit: "Song: Lost Sky - Need You [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/NeedYou · Watch: https://youtu.be/ZpsV5SGa5R4"
    },
    {
      title: "H.A.Y",
      artist: "Clarx",
      youtubeId: "mj9KRKSvdbk",
      ncs: "https://ncs.io/HAYID",
      credit: "Song: Clarx - H.A.Y [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/HAYID · Watch: https://youtu.be/mj9KRKSvdbk"
    },
    {
      title: "Shine",
      artist: "Spektrem",
      youtubeId: "n4tK7LYFxI0",
      ncs: "https://ncs.io/shine",
      credit: "Song: Spektrem - Shine [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/shine · Watch: https://youtu.be/n4tK7LYFxI0"
    },
    {
      title: "Limitless",
      artist: "Elektronomia",
      youtubeId: "cNcy3J4x62M",
      ncs: "https://ncs.io/limitless",
      credit: "Song: Elektronomia - Limitless [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/limitless · Watch: https://youtu.be/cNcy3J4x62M"
    },
    {
      title: "Feel Good",
      artist: "Syn Cole",
      youtubeId: "q1ULJ92aldE",
      ncs: "https://ncs.io/feelgood",
      credit: "Song: Syn Cole - Feel Good [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/feelgood · Watch: https://youtu.be/q1ULJ92aldE"
    },
    {
      title: "Destiny",
      artist: "Jim Yosef, Electro-Light, Anna Yvette, DEAF KEV & Tobu",
      youtubeId: "-mMmOKHzuWc",
      ncs: "https://ncs.io/destiny",
      credit: "Song: Jim Yosef, Electro-Light, Anna Yvette, DEAF KEV & Tobu - Destiny [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/destiny · Watch: https://youtu.be/-mMmOKHzuWc"
    },
    {
      title: "Nekozilla",
      artist: "Different Heaven",
      youtubeId: "6FNHe3kf8_s",
      ncs: "https://ncs.io/nekozilla",
      credit: "Song: Different Heaven - Nekozilla [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/nekozilla · Watch: https://youtu.be/6FNHe3kf8_s"
    },
    {
      title: "Symbolism",
      artist: "Electro-Light",
      youtubeId: "__CRWE-L45k",
      ncs: "https://ncs.io/symbolism",
      credit: "Song: Electro-Light - Symbolism [NCS Release] · Music provided by NoCopyrightSounds · Free Download/Stream: https://ncs.io/symbolism · Watch: https://youtu.be/__CRWE-L45k"
    }
  ];

  let track = 0;
  let playing = false;
  let ready = false;
  let player = null;
  let loadPromise = null;
  let playerPromise = null;
  let wantPlay = false;
  let errorSkips = 0;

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
    if (dock) dock.textContent = wantPlay ? (playing ? `▶ ${label}` : `불러오는 중 · ${label}`) : label;
    if (credit) credit.textContent = t.credit;
  };

  const wait = (ms) => new Promise((r) => setTimeout(r, ms));

  const ensureApi = () => {
    if (loadPromise) return loadPromise;
    loadPromise = new Promise((resolve, reject) => {
      if (window.YT && window.YT.Player) {
        resolve();
        return;
      }
      const prev = window.onYouTubeIframeAPIReady;
      let settled = false;
      const done = () => {
        if (settled) return;
        settled = true;
        resolve();
      };
      window.onYouTubeIframeAPIReady = () => {
        try { if (typeof prev === "function") prev(); } catch (_) {}
        done();
      };
      const tag = document.createElement("script");
      tag.src = "https://www.youtube.com/iframe_api";
      tag.onerror = () => {
        if (!settled) {
          settled = true;
          reject(new Error("YouTube API load failed"));
        }
      };
      document.head.appendChild(tag);
      // API script may have already fired before our handler
      let tries = 0;
      const poll = () => {
        if (window.YT && window.YT.Player) {
          done();
          return;
        }
        tries += 1;
        if (tries < 80) setTimeout(poll, 100);
        else if (!settled) {
          settled = true;
          reject(new Error("YouTube API timeout"));
        }
      };
      setTimeout(poll, 120);
    });
    return loadPromise;
  };

  const forcePlay = () => {
    if (!player || !wantPlay) return;
    try {
      // 브라우저 자동재생 정책: 음소거 재생 후 즉시 해제
      player.mute();
      player.playVideo();
      player.unMute();
      player.setVolume(55);
    } catch (_) {}
  };

  const ensurePlayer = async () => {
    await ensureApi();
    if (player && ready) return player;
    if (playerPromise) return playerPromise;

    let host = document.getElementById("ncs-player");
    if (!host) {
      const wrap = document.getElementById("ncs-player-wrap") || document.body;
      host = document.createElement("div");
      host.id = "ncs-player";
      wrap.appendChild(host);
    }

    playerPromise = new Promise((resolve, reject) => {
      let settled = false;
      const finish = () => {
        if (settled) return;
        settled = true;
        ready = true;
        resolve(player);
      };
      try {
        player = new YT.Player("ncs-player", {
          width: 200,
          height: 113,
          videoId: tracks[track % tracks.length].youtubeId,
          host: "https://www.youtube-nocookie.com",
          playerVars: {
            autoplay: 0,
            controls: 1,
            disablekb: 0,
            fs: 0,
            modestbranding: 1,
            playsinline: 1,
            rel: 0,
            origin: window.location.origin
          },
          events: {
            onReady: () => {
              try { player.setVolume(55); } catch (_) {}
              updateCreditUI();
              if (wantPlay) forcePlay();
              finish();
            },
            onStateChange: (e) => {
              if (e.data === YT.PlayerState.PLAYING) {
                playing = true;
                errorSkips = 0;
                updateCreditUI();
              }
              if (e.data === YT.PlayerState.PAUSED) {
                playing = false;
                updateCreditUI();
              }
              if (e.data === YT.PlayerState.ENDED) {
                playing = false;
                track = (track + 1) % tracks.length;
                updateCreditUI();
                try { player.loadVideoById(tracks[track].youtubeId); } catch (_) {}
                if (wantPlay) setTimeout(forcePlay, 250);
              }
            },
            onError: () => {
              errorSkips += 1;
              if (errorSkips > tracks.length) {
                playing = false;
                updateCreditUI();
                return;
              }
              track = (track + 1) % tracks.length;
              updateCreditUI();
              try { player.loadVideoById(tracks[track].youtubeId); } catch (_) {}
              if (wantPlay) setTimeout(forcePlay, 350);
            }
          }
        });
      } catch (err) {
        playerPromise = null;
        reject(err);
        return;
      }
      setTimeout(() => {
        if (!settled) {
          // onReady가 늦어도 플레이어 객체는 사용 시도
          ready = !!player;
          finish();
        }
      }, 6000);
    });

    return playerPromise;
  };

  const playCurrent = async () => {
    const t = tracks[track % tracks.length];
    updateCreditUI();
    try {
      const cur = player.getVideoData && player.getVideoData();
      if (!cur || cur.video_id !== t.youtubeId) {
        player.loadVideoById(t.youtubeId);
        await wait(200);
      }
      forcePlay();
      // 재생 확인 재시도
      for (let i = 0; i < 5; i += 1) {
        await wait(350);
        try {
          const st = player.getPlayerState && player.getPlayerState();
          if (st === YT.PlayerState.PLAYING || st === YT.PlayerState.BUFFERING) {
            playing = true;
            updateCreditUI();
            return true;
          }
          forcePlay();
        } catch (_) {}
      }
    } catch (_) {}
    return false;
  };

  return {
    list: tracks,
    current() {
      return tracks[track % tracks.length];
    },
    async start() {
      wantPlay = true;
      updateCreditUI();
      await ensurePlayer();
      await playCurrent();
      return this.current();
    },
    stop() {
      wantPlay = false;
      playing = false;
      try { if (player && player.pauseVideo) player.pauseVideo(); } catch (_) {}
      updateCreditUI();
    },
    async next() {
      track = (track + 1) % tracks.length;
      updateCreditUI();
      if (wantPlay) {
        await ensurePlayer();
        await playCurrent();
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
    },
    warmup() {
      // 첫 터치 전에 API만 미리 로드
      ensureApi().catch(() => {});
    }
  };
})();
