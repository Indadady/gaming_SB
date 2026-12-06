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

  const session = {
    roomCode: "",
    uid: "",
    isHost: false,
    battleScore: 0,
    endsAt: 0,
    status: "idle", // idle | waiting | live | ended
    players: []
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

  const emit = () => {
    document.dispatchEvent(new CustomEvent("sb-rank-update", { detail: { ...session, players: rankByScore(session.players) } }));
  };

  const listen = (code) => {
    stopListen();
    unsubRoom = roomRef(code).onSnapshot((snap) => {
      if (!snap.exists) return;
      const data = snap.data() || {};
      session.endsAt = Number(data.endsAt || 0);
      session.status = data.status || "waiting";
      if (session.status === "live" && session.endsAt && Date.now() >= session.endsAt) {
        session.status = "ended";
      }
      emit();
    }, () => {
      emit();
    });

    unsubPlayers = playersCol(code).onSnapshot((snap) => {
      session.players = snap.docs.map((d) => ({ id: d.id, ...(d.data() || {}) }));
      emit();
    }, () => {
      emit();
    });

    tickTimer = setInterval(() => {
      if (session.status === "live" && session.endsAt && Date.now() >= session.endsAt) {
        session.status = "ended";
        // host soft-close
        if (session.isHost) {
          roomRef(code).set({ status: "ended" }, { merge: true }).catch(() => {});
        }
        emit();
      } else if (session.status === "live") {
        emit();
      }
    }, 1000);
  };

  const upsertMe = async (patch = {}) => {
    if (!session.roomCode || !session.uid) return;
    const payload = {
      name: patch.name || "Player",
      avatar: patch.avatar || "🎮",
      score: Number(patch.score != null ? patch.score : session.battleScore) || 0,
      updatedAt: Date.now()
    };
    await playersCol(session.roomCode).doc(session.uid).set(payload, { merge: true });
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
    async createRoom({ name, avatar, durationSec = 300 } = {}) {
      await ensureFirebase();
      const code = makeCode();
      const now = Date.now();
      await roomRef(code).set({
        code,
        createdAt: now,
        durationSec: Number(durationSec) || 300,
        endsAt: 0,
        status: "waiting",
        hostId: session.uid,
        app: "gaming_SB"
      });
      session.roomCode = code;
      session.isHost = true;
      session.battleScore = 0;
      session.status = "waiting";
      session.endsAt = 0;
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
      if (data.status === "ended") throw new Error("이미 끝난 배틀이에요.");
      session.roomCode = roomCode;
      session.isHost = data.hostId === session.uid;
      session.battleScore = 0;
      session.status = data.status || "waiting";
      session.endsAt = Number(data.endsAt || 0);
      await upsertMe({ name, avatar, score: 0 });
      listen(roomCode);
      emit();
      return roomCode;
    },
    async startBattle() {
      if (!session.roomCode) throw new Error("방이 없어요.");
      await ensureFirebase();
      const snap = await roomRef(session.roomCode).get();
      const data = snap.data() || {};
      const durationSec = Number(data.durationSec || 300);
      const endsAt = Date.now() + durationSec * 1000;
      await roomRef(session.roomCode).set({
        status: "live",
        endsAt,
        startedAt: Date.now()
      }, { merge: true });
      session.status = "live";
      session.endsAt = endsAt;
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
      session.status = "idle";
      session.players = [];
      emit();
    },
    shareUrl(code) {
      const base = `${location.origin}${location.pathname}`;
      return `${base}?room=${encodeURIComponent(code || session.roomCode)}`;
    }
  };
})();
