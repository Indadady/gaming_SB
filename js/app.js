(() => {
  const STORAGE_KEY = "gaming_SB_profile_v1";
  const state = {
    avatar: "",
    name: "",
    totalScore: 0,
    runScore: 0,
    musicOn: true,
    trackIndex: 0,
    bestScores: {
      draw: 0,
      celebrity: 0,
      blocks: 0,
      landmark: 0,
      aibattle: 0,
      flagquiz: 0
    },
    battleByGame: {},
    _battleRoundId: ""
  };

  const GAME_LABELS = {
    draw: "그림",
    celebrity: "타자",
    blocks: "블록",
    landmark: "랜드마크",
    aibattle: "AI배틀",
    flagquiz: "국기"
  };

  const screens = {
    intro: document.getElementById("screen-intro"),
    home: document.getElementById("screen-home"),
    game: document.getElementById("screen-game")
  };
  const avatarGrid = document.getElementById("avatar-grid");
  const nameInput = document.getElementById("player-name");
  const btnEnter = document.getElementById("btn-enter");
  const homeAvatar = document.getElementById("home-avatar");
  const homeName = document.getElementById("home-name");
  const totalScoreEl = document.getElementById("total-score");
  const runAvatar = document.getElementById("run-avatar");
  const runScoreEl = document.getElementById("run-score");
  const gameRoot = document.getElementById("game-root");
  const gameTitle = document.getElementById("game-title");
  const gameEmoji = document.getElementById("game-emoji");
  const toastEl = document.getElementById("toast");
  const musicButtons = [
    document.getElementById("btn-music"),
    document.getElementById("btn-music-game")
  ].filter(Boolean);

  let currentGame = null;
  let currentGameId = null;
  let toastTimer = null;

  const trackEvent = (name, params = {}) => {
    try {
      if (typeof gtag === "function") gtag("event", name, params);
    } catch (_) {}
  };

  const save = () => {
    localStorage.setItem(STORAGE_KEY, JSON.stringify({
      avatar: state.avatar,
      name: state.name,
      totalScore: state.totalScore,
      musicOn: state.musicOn,
      trackIndex: state.trackIndex,
      bestScores: state.bestScores
    }));
  };

  const load = () => {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return;
      const data = JSON.parse(raw);
      Object.assign(state, data);
      state.bestScores = {
        draw: 0,
        celebrity: 0,
        blocks: 0,
        landmark: 0,
        aibattle: 0,
        flagquiz: 0,
        ...(data.bestScores || {})
      };
    } catch (_) {}
  };

  const showScreen = (key) => {
    Object.values(screens).forEach((el) => el.classList.remove("active"));
    screens[key].classList.add("active");
  };

  const toast = (msg) => {
    toastEl.hidden = false;
    toastEl.textContent = msg;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { toastEl.hidden = true; }, 1800);
  };

  const syncMusicButtons = () => {
    const icon = state.musicOn ? "🔊" : "🔇";
    musicButtons.forEach((btn) => { btn.textContent = icon; });
  };

  const refreshBestScores = () => {
    document.querySelectorAll("[data-best-for]").forEach((el) => {
      const id = el.getAttribute("data-best-for");
      const best = Number(state.bestScores?.[id] || 0);
      el.textContent = `최고 ${best}점`;
    });
  };

  const refreshHome = () => {
    homeAvatar.textContent = state.avatar || "🎮";
    homeName.textContent = state.name || "Player";
    totalScoreEl.textContent = String(state.totalScore);
    runAvatar.textContent = state.avatar || "🎮";
    syncMusicButtons();
    refreshBestScores();
  };

  const rememberBest = () => {
    if (!currentGameId || currentGameId === "rankbattle") return;
    const prev = Number(state.bestScores[currentGameId] || 0);
    if (state.runScore > prev) {
      state.bestScores[currentGameId] = state.runScore;
      save();
      refreshBestScores();
    }
  };

  const resetBattleBreakdown = () => {
    state.battleByGame = {};
    state._battleRoundId = window.SB_RANK?.session?.roundId || "";
  };

  const battleBreakdownText = () => {
    const parts = Object.entries(state.battleByGame || {})
      .filter(([, v]) => Number(v) > 0)
      .sort((a, b) => b[1] - a[1])
      .map(([id, v]) => `${GAME_LABELS[id] || id} ${v}`);
    return parts.length ? parts.join(" · ") : "";
  };

  const syncBattleBanner = () => {
    const banner = document.getElementById("battle-banner");
    if (!banner || !window.SB_RANK) return;
    if (SB_RANK.session.roomCode) SB_RANK.ensureEnded();
    const active = SB_RANK.isActive();
    banner.hidden = !active;
    if (!active) return;
    // 새 라운드 시작 시 기여 점수 리셋
    if (SB_RANK.session.roundId && SB_RANK.session.roundId !== state._battleRoundId) {
      resetBattleBreakdown();
    }
    const ms = SB_RANK.remainingMs();
    const s = Math.ceil(ms / 1000);
    const m = Math.floor(s / 60);
    const r = s % 60;
    const timer = document.getElementById("battle-banner-timer");
    const score = document.getElementById("battle-banner-score");
    const breakEl = document.getElementById("battle-banner-break");
    if (timer) timer.textContent = `${m}:${String(r).padStart(2, "0")}`;
    if (score) score.textContent = `배틀 ${SB_RANK.session.battleScore || 0}점`;
    if (breakEl) {
      const t = battleBreakdownText();
      breakEl.textContent = t ? `기여 ${t}` : "기여 집계 중";
      breakEl.hidden = false;
    }
  };

  const addScore = (n) => {
    // 랭킹 배틀 시간이 끝났으면 배틀 점수는 절대 추가하지 않음
    if (window.SB_RANK && SB_RANK.session.roomCode) {
      SB_RANK.ensureEnded();
    }
    const battleLive = window.SB_RANK && SB_RANK.isActive();

    state.runScore += n;
    state.totalScore += n;
    runScoreEl.textContent = String(state.runScore);
    totalScoreEl.textContent = String(state.totalScore);
    rememberBest();
    save();

    if (battleLive) {
      if (SB_RANK.session.roundId && SB_RANK.session.roundId !== state._battleRoundId) {
        resetBattleBreakdown();
      }
      if (currentGameId && currentGameId !== "rankbattle") {
        state.battleByGame[currentGameId] = Number(state.battleByGame[currentGameId] || 0) + Number(n || 0);
      }
      SB_RANK.addBattlePoints(n, { name: state.name, avatar: state.avatar })
        .then(() => syncBattleBanner())
        .catch(() => {});
    } else if (window.SB_RANK && SB_RANK.session.status === "ended" && SB_RANK.session.roomCode) {
      // 종료 후 게임 중이면 한 번만 안내 (로컬 연습 점수는 유지)
      if (!state._battleEndToastShown) {
        state._battleEndToastShown = true;
        toast("배틀 시간이 끝나 랭킹 점수는 마감됐어요");
      }
    }
  };

  const ctx = { state, toast, addScore, battleBreakdownText, GAME_LABELS };

  const tryPlayMusic = async () => {
    if (!state.musicOn) return null;
    if (!window.SB_BGM) {
      toast("음악 모듈을 불러오지 못했어요. 새로고침 해주세요.");
      return null;
    }
    try {
      SB_BGM.setTrack(state.trackIndex || 0);
      const track = await SB_BGM.start();
      state.trackIndex = SB_BGM.getTrackIndex();
      syncMusicButtons();
      save();
      return track;
    } catch (_) {
      toast("음악 재생에 실패했어요. 🔊 버튼을 다시 눌러보세요.");
      return null;
    }
  };

  // Avatar picker
  SB_DATA.avatars.forEach((emoji) => {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "avatar-opt";
    btn.textContent = emoji;
    btn.addEventListener("click", () => {
      state.avatar = emoji;
      avatarGrid.querySelectorAll(".avatar-opt").forEach((el) => el.classList.remove("selected"));
      btn.classList.add("selected");
      btnEnter.disabled = !(state.avatar && nameInput.value.trim());
    });
    avatarGrid.appendChild(btn);
  });

  nameInput.addEventListener("input", () => {
    btnEnter.disabled = !(state.avatar && nameInput.value.trim());
  });

  btnEnter.addEventListener("click", async () => {
    state.name = nameInput.value.trim().slice(0, 12) || "Sebastian";
    save();
    refreshHome();
    showScreen("home");
    trackEvent("enter_home", { player_name: state.name });
    const track = await tryPlayMusic();
    if (track) toast(`🎵 ${track.title}`);
  });

  document.getElementById("btn-avatar-edit").addEventListener("click", () => {
    nameInput.value = state.name;
    avatarGrid.querySelectorAll(".avatar-opt").forEach((el) => {
      el.classList.toggle("selected", el.textContent === state.avatar);
    });
    btnEnter.disabled = !(state.avatar && nameInput.value.trim());
    showScreen("intro");
  });

  const toggleMusic = async () => {
    state.musicOn = !state.musicOn;
    save();
    if (state.musicOn) {
      const track = await tryPlayMusic();
      syncMusicButtons();
      toast(track ? `🎵 ${track.title}` : "BGM ON");
    } else {
      SB_BGM.stop();
      syncMusicButtons();
      toast("BGM OFF");
    }
  };

  const playNextTrack = async () => {
    if (!window.SB_BGM) {
      toast("음악 모듈을 불러오지 못했어요. 새로고침 해주세요.");
      return;
    }
    if (!state.musicOn) {
      state.musicOn = true;
      save();
    }
    try {
      const track = await SB_BGM.next();
      state.trackIndex = SB_BGM.getTrackIndex();
      save();
      syncMusicButtons();
      toast(`⏭ 다음 노래 · ${track.title}`);
    } catch (_) {
      toast("다음 노래 재생에 실패했어요. 다시 눌러보세요.");
    }
  };

  musicButtons.forEach((btn) => btn.addEventListener("click", toggleMusic));
  document.getElementById("btn-music-next")?.addEventListener("click", playNextTrack);
  document.getElementById("btn-music-next-game")?.addEventListener("click", playNextTrack);

  document.querySelectorAll(".game-card").forEach((card) => {
    card.addEventListener("click", async () => {
      const id = card.dataset.game;
      const game = Games[id];
      if (!game) return;
      if (currentGame && currentGame.unmount) currentGame.unmount();
      rememberBest();
      currentGame = game;
      currentGameId = id;
      state.runScore = 0;
      runScoreEl.textContent = "0";
      gameTitle.textContent = game.title;
      gameEmoji.textContent = game.emoji;
      gameRoot.innerHTML = "";
      showScreen("game");
      syncMusicButtons();
      trackEvent("select_game", { game_id: id, game_title: game.title });
      if (window.SB_ANALYTICS) SB_ANALYTICS.bumpPlay(id);
      game.mount(gameRoot, ctx);
      await tryPlayMusic();
    });
  });

  document.getElementById("btn-back-home").addEventListener("click", () => {
    rememberBest();
    if (currentGame && currentGame.unmount) currentGame.unmount();
    currentGame = null;
    currentGameId = null;
    gameRoot.innerHTML = "";
    refreshHome();
    showScreen("home");
    syncBattleBanner();
  });

  document.getElementById("battle-banner-open")?.addEventListener("click", async () => {
    const card = document.querySelector('.game-card[data-game="rankbattle"]');
    card?.click();
  });

  const showRankResultModal = (players) => {
    const modal = document.getElementById("rank-result-modal");
    const board = document.getElementById("rank-result-board");
    if (!modal || !board) return;
    const list = players || (window.SB_RANK ? SB_RANK.rankedPlayers() : []);
    board.innerHTML = list.length
      ? list.map((p, i) => {
          const me = window.SB_RANK && p.id === SB_RANK.session.uid ? " me" : "";
          const medal = i === 0 ? "🥇" : i === 1 ? "🥈" : i === 2 ? "🥉" : `${i + 1}`;
          return `<li class="rank-row${me}">
            <span class="rank-pos">${medal}</span>
            <span class="rank-avatar">${p.avatar || "🎮"}</span>
            <span class="rank-name">${p.name || "Player"}</span>
            <span class="rank-score">${Number(p.score || 0)} PTS</span>
          </li>`;
        }).join("")
      : `<li class="rank-empty">참가자 기록이 없어요</li>`;
    modal.hidden = false;
    // 게임 화면 위에 팝업이 보이도록 맨 앞으로
    modal.style.display = "grid";
    toast("배틀 종료! 최종 랭킹을 확인하세요");
  };

  document.getElementById("rank-result-close")?.addEventListener("click", () => {
    const modal = document.getElementById("rank-result-modal");
    if (modal) {
      modal.hidden = true;
      modal.style.display = "";
    }
  });

  document.addEventListener("sb-rank-update", (e) => {
    syncBattleBanner();
    if (e.detail?.status === "live") state._battleEndToastShown = false;
    if (e.detail?.justEnded) {
      state._battleEndToastShown = true;
      showRankResultModal(e.detail.players || []);
    }
  });

  // 게임 중이어도 250ms마다 종료 시각을 감시해 팝업을 띄움
  setInterval(() => {
    if (!window.SB_RANK || !SB_RANK.session.roomCode) return;
    if (SB_RANK.session.status === "ended") {
      syncBattleBanner();
      return;
    }
    if (SB_RANK.ensureEnded()) {
      syncBattleBanner();
    } else {
      syncBattleBanner();
    }
  }, 250);

  load();
  if (window.SB_BGM) {
    SB_BGM.setTrack(state.trackIndex || 0);
    SB_BGM.warmup();
  }
  if (window.SB_ANALYTICS) {
    SB_ANALYTICS.init().catch(() => {});
  }
  if (state.avatar && state.name) {
    refreshHome();
    showScreen("home");
  } else {
    showScreen("intro");
  }

  // ?room=코드 로 들어오면 프로필 준비 후 랭킹 배틀 참가
  const bootRoom = new URLSearchParams(location.search).get("room");
  if (bootRoom) {
    const tryAutoJoin = async () => {
      if (!(state.avatar && state.name)) {
        toast("캐릭터와 닉네임을 정한 뒤 랭킹 방에 입장해요");
        return;
      }
      try {
        await SB_RANK.joinRoom({
          code: bootRoom,
          name: state.name,
          avatar: state.avatar
        });
        toast(`랭킹 방 참가 · ${SB_RANK.normalizeCode(bootRoom)}`);
        document.querySelector('.game-card[data-game="rankbattle"]')?.click();
      } catch (err) {
        toast(err.message || "방 참가에 실패했어요.");
      }
    };
    if (state.avatar && state.name) tryAutoJoin();
    else {
      const oldEnter = btnEnter.onclick;
      btnEnter.addEventListener("click", () => {
        setTimeout(tryAutoJoin, 50);
      }, { once: true });
      void oldEnter;
    }
  }

  // 모바일/카톡 등: 첫 터치에서 음악 잠금 해제
  let musicGestureBound = false;
  const unlockMusicOnGesture = async () => {
    if (musicGestureBound || !state.musicOn || !window.SB_BGM) return;
    if (SB_BGM.isPlaying()) {
      musicGestureBound = true;
      return;
    }
    musicGestureBound = true;
    const track = await tryPlayMusic();
    if (track) toast(`🎵 ${track.title}`);
  };
  ["pointerdown", "touchstart", "keydown"].forEach((evt) => {
    document.addEventListener(evt, unlockMusicOnGesture, { once: true, passive: true });
  });
})();
