/**
 * 교실 랭킹 배틀 — Tourmaker 설문 Firebase(tourmaker-survey) 연동
 * 경로: artifacts/tourmaker-survey-gform/public/data/gaming_sb_rooms/{room}
 */
window.SB_RANK = (() => {
  const APP_ID = "tourmaker-survey-gform";
  const FIREBASE_CONFIG = {
    apiKey: "AIzaSyDgEdSvSoByc3W2jR9LA7Ww6_QR_XmT0go",
    authDomain: "tourmaker-survey.firebaseapp.com",
    projectId: "tourmaker-survey",
    storageBucket: "tourmaker-survey.firebasestorage.app",
    messagingSenderId: "261580642469",
    appId: "1:261580642469:web:25b37070c76ab57aa2d54c",
    measurementId: "G-1XNBKXBZ0P"
  };

  let ready = null;
  let unsubRoom = null;
  let unsubPlayers = null;
  let tickTimer = null;
  let endingLock = false;

  const session = {
    roomCode: "",
    uid: "",
    isHost: false,
    battleScore: 0,
    endsAt: 0,
    roundId: "",
    status: "idle", // idle | waiting | live | ended
    players: [],
    resultShownForRound: ""
  };

  const roomRef = (code) =>
    firebase.firestore().doc(`artifacts/${APP_ID}/public/data/gaming_sb_rooms/${code}`);

  const playersCol = (code) =>
    firebase.firestore().collection(`artifacts/${APP_ID}/public/data/gaming_sb_rooms/${code}/players`);

  const normalizeCode = (raw) =>
    String(raw || "")
      .trim()
      .toUpperCase()
      .replace(/[^A-Z0-9]/g, "")
      .slice(0, 6);

  const makeCode = () => {
    const chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
    let out = "SB";
    for (let i = 0; i < 4; i += 1) out += chars[Math.floor(Math.random() * chars.length)];
    return out;
  };

  const ensureFirebase = async () => {
    if (ready) return ready;
    ready = (async () => {
      if (!window.firebase) throw new Error("Firebase SDK가 없습니다.");
      if (!firebase.apps.length) firebase.initializeApp(FIREBASE_CONFIG);
      const auth = firebase.auth();
      if (!auth.currentUser) await auth.signInAnonymously();
      session.uid = auth.currentUser.uid;
      return true;
    })();
    return ready;
  };

  const stopListen = () => {
    if (unsubRoom) { unsubRoom(); unsubRoom = null; }
    if (unsubPlayers) { unsubPlayers(); unsubPlayers = null; }
    if (tickTimer) { clearInterval(tickTimer); tickTimer = null; }
  };

  const rankByScore = (list) =>
    [...list].sort((a, b) => (b.score || 0) - (a.score || 0) || String(a.name).localeCompare(String(b.name)));

  const emit = (extra = {}) => {
    document.dispatchEvent(new CustomEvent("sb-rank-update", {
      detail: {
        ...session,
        players: rankByScore(session.players),
        ...extra
      }
    }));
  };

  const finishBattle = async (code) => {
    if (endingLock || session.status === "ended") {
      session.status = "ended";
      emit({ justEnded: session.resultShownForRound !== session.roundId });
      return;
    }
    endingLock = true;
    session.status = "ended";
    try {
      if (session.isHost) {
        await roomRef(code).set({ status: "ended", endedAt: Date.now() }, { merge: true });
      }
    } catch (_) {}
    const shouldPopup = session.roundId && session.resultShownForRound !== session.roundId;
    if (shouldPopup) session.resultShownForRound = session.roundId;
    emit({ justEnded: shouldPopup });
    endingLock = false;
  };

  const listen = (code) => {
    stopListen();
    endingLock = false;
    unsubRoom = roomRef(code).onSnapshot((snap) => {
      if (!snap.exists) return;
      const data = snap.data() || {};
      const nextRound = String(data.roundId || "");
      // 새 라운드 시작 시 로컬 배틀 점수 강제 리셋
      if (nextRound && nextRound !== session.roundId) {
        session.roundId = nextRound;
        session.battleScore = 0;
        session.resultShownForRound = "";
      }
      session.endsAt = Number(data.endsAt || 0);
      const prevStatus = session.status;
      let status = data.status || "waiting";
      if (status === "live" && session.endsAt && Date.now() >= session.endsAt) {
        finishBattle(code);
        return;
      }
      session.status = status;
      if (status === "ended" && prevStatus === "live") {
        const shouldPopup = session.roundId && session.resultShownForRound !== session.roundId;
        if (shouldPopup) session.resultShownForRound = session.roundId;
        emit({ justEnded: shouldPopup });
        return;
      }
      emit();
    }, () => {
      emit();
    });

    unsubPlayers = playersCol(code).onSnapshot((snap) => {
      session.players = snap.docs.map((d) => ({ id: d.id, ...(d.data() || {}) }));
      // 내 문서 점수를 로컬과 맞추되, 새 라운드 직후 0 유지
      const me = session.players.find((p) => p.id === session.uid);
      if (me && session.status === "live" && me.roundId === session.roundId) {
        session.battleScore = Number(me.score || 0);
      }
      emit();
    }, () => {
      emit();
    });

    tickTimer = setInterval(() => {
      if (session.status === "live" && session.endsAt && Date.now() >= session.endsAt) {
        finishBattle(code);
      } else if (session.status === "live") {
        emit();
      }
    }, 400);
  };

  const upsertMe = async (patch = {}) => {
    if (!session.roomCode || !session.uid) return;
    const payload = {
      name: patch.name || "Player",
      avatar: patch.avatar || "🎮",
      score: Number(patch.score != null ? patch.score : session.battleScore) || 0,
      roundId: session.roundId || "",
      updatedAt: Date.now()
    };
    await playersCol(session.roomCode).doc(session.uid).set(payload, { merge: true });
  };

  const resetAllPlayerScores = async (code, roundId) => {
    const snap = await playersCol(code).get();
    const batch = firebase.firestore().batch();
    snap.docs.forEach((d) => {
      batch.set(d.ref, {
        score: 0,
        roundId,
        updatedAt: Date.now()
      }, { merge: true });
    });
    await batch.commit();
  };

  return {
    session,
    normalizeCode,
    remainingMs() {
      if (session.status !== "live" || !session.endsAt) return 0;
      return Math.max(0, session.endsAt - Date.now());
    },
    isActive() {
      return session.status === "live" && this.remainingMs() > 0;
    },
    rankedPlayers() {
      return rankByScore(session.players);
    },
    async createRoom({ name, avatar, durationSec = 300 } = {}) {
      await ensureFirebase();
      const code = makeCode();
      const now = Date.now();
      const dur = [120, 300, 600].includes(Number(durationSec)) ? Number(durationSec) : 300;
      await roomRef(code).set({
        code,
        createdAt: now,
        durationSec: dur,
        endsAt: 0,
        status: "waiting",
        hostId: session.uid,
        roundId: "",
        app: "gaming_SB"
      });
      session.roomCode = code;
      session.isHost = true;
      session.battleScore = 0;
      session.status = "waiting";
      session.endsAt = 0;
      session.roundId = "";
      session.resultShownForRound = "";
      await upsertMe({ name, avatar, score: 0 });
      listen(code);
      emit();
      return code;
    },
    async joinRoom({ code, name, avatar } = {}) {
      await ensureFirebase();
      const roomCode = normalizeCode(code);
      if (roomCode.length < 4) throw new Error("방 코드가 짧아요.");
      const snap = await roomRef(roomCode).get();
      if (!snap.exists) throw new Error("방을 찾을 수 없어요. 코드를 확인해 주세요.");
      const data = snap.data() || {};
      if (data.status === "ended") throw new Error("이미 끝난 배틀이에요. 새 방을 만들어 주세요.");
      session.roomCode = roomCode;
      session.isHost = data.hostId === session.uid;
      session.status = data.status || "waiting";
      session.endsAt = Number(data.endsAt || 0);
      session.roundId = String(data.roundId || "");
      session.resultShownForRound = "";

      // 대기 중 참가: 0점 / 진행 중 재입장: 기존 점수 유지
      const mine = await playersCol(roomCode).doc(session.uid).get();
      if (session.status === "live" && mine.exists) {
        const prev = mine.data() || {};
        session.battleScore = Number(prev.score || 0);
        await upsertMe({ name, avatar, score: session.battleScore });
      } else {
        session.battleScore = 0;
        await upsertMe({ name, avatar, score: 0 });
      }
      listen(roomCode);
      emit();
      return roomCode;
    },
    async startBattle() {
      if (!session.roomCode) throw new Error("방이 없어요.");
      await ensureFirebase();
      const snap = await roomRef(session.roomCode).get();
      const data = snap.data() || {};
      const durationSec = [120, 300, 600].includes(Number(data.durationSec))
        ? Number(data.durationSec)
        : 300;
      const roundId = String(Date.now());
      const endsAt = Date.now() + durationSec * 1000;

      // 배틀 시작과 동시에 전원 점수 0으로 리셋
      await resetAllPlayerScores(session.roomCode, roundId);
      await roomRef(session.roomCode).set({
        status: "live",
        endsAt,
        startedAt: Date.now(),
        roundId
      }, { merge: true });

      session.status = "live";
      session.endsAt = endsAt;
      session.roundId = roundId;
      session.battleScore = 0;
      session.resultShownForRound = "";
      endingLock = false;
      emit();
    },
    async addBattlePoints(n, profile = {}) {
      if (!this.isActive()) return session.battleScore;
      session.battleScore = Math.max(0, session.battleScore + Number(n || 0));
      await upsertMe({
        name: profile.name,
        avatar: profile.avatar,
        score: session.battleScore
      });
      emit();
      return session.battleScore;
    },
    async leave() {
      stopListen();
      session.roomCode = "";
      session.isHost = false;
      session.battleScore = 0;
      session.endsAt = 0;
      session.roundId = "";
      session.status = "idle";
      session.players = [];
      session.resultShownForRound = "";
      endingLock = false;
      emit();
    },
    shareUrl(code) {
      const base = `${location.origin}${location.pathname}`;
      return `${base}?room=${encodeURIComponent(code || session.roomCode)}`;
    }
  };
})();
