window.Games = window.Games || {};

Games.rankbattle = {
  title: "랭킹 배틀",
  emoji: "🏆",
  mount(root, ctx) {
    const { state, toast } = ctx;
    let copyTimer = null;

    root.innerHTML = `
      <div class="rank-wrap">
        <div class="rank-hero">
          <h3>교실 5분 랭킹 배틀</h3>
          <p>같은 방 코드로 들어와 제한 시간 동안 점수를 겨뤄보세요.</p>
        </div>

        <div class="rank-panel" id="rank-lobby">
          <label class="rank-field">
            <span>방 코드</span>
            <input id="rank-code" maxlength="6" placeholder="예: SB3K9A" autocomplete="off" />
          </label>
          <label class="rank-field">
            <span>배틀 시간</span>
            <select id="rank-duration">
              <option value="180">3분</option>
              <option value="300" selected>5분</option>
              <option value="600">10분</option>
            </select>
          </label>
          <div class="rank-actions">
            <button type="button" class="btn-primary" id="rank-create">방 만들기</button>
            <button type="button" class="btn-ghost" id="rank-join">코드로 참가</button>
          </div>
          <p class="rank-hint">친구에게 링크를 보내면 같은 방에 바로 들어올 수 있어요.</p>
        </div>

        <div class="rank-panel rank-room" id="rank-room" hidden>
          <div class="rank-room-head">
            <div>
              <div class="rank-code-chip">ROOM <strong id="rank-code-view">----</strong></div>
              <div class="rank-timer" id="rank-timer">대기 중</div>
            </div>
            <div class="rank-room-actions">
              <button type="button" class="btn-ghost" id="rank-share">링크 복사</button>
              <button type="button" class="btn-primary" id="rank-start" hidden>배틀 시작</button>
              <button type="button" class="btn-ghost" id="rank-leave">나가기</button>
            </div>
          </div>
          <ol class="rank-board" id="rank-board"></ol>
          <div class="rank-play-row" id="rank-play-row" hidden>
            <p>배틀 중에는 홈으로 가서 아무 게임이나 플레이하세요. 점수가 실시간 순위에 반영됩니다.</p>
            <button type="button" class="btn-primary" id="rank-to-home">게임 하러 가기</button>
          </div>
          <p class="rank-my" id="rank-my">내 배틀 점수 0 PTS</p>
        </div>
      </div>
    `;

    const lobby = root.querySelector("#rank-lobby");
    const room = root.querySelector("#rank-room");
    const codeInput = root.querySelector("#rank-code");
    const durationEl = root.querySelector("#rank-duration");
    const board = root.querySelector("#rank-board");
    const timerEl = root.querySelector("#rank-timer");
    const codeView = root.querySelector("#rank-code-view");
    const startBtn = root.querySelector("#rank-start");
    const playRow = root.querySelector("#rank-play-row");
    const myEl = root.querySelector("#rank-my");

    const fmt = (ms) => {
      const s = Math.ceil(ms / 1000);
      const m = Math.floor(s / 60);
      const r = s % 60;
      return `${m}:${String(r).padStart(2, "0")}`;
    };

    const render = (detail) => {
      const s = detail || SB_RANK.session;
      const players = detail?.players || [];
      const active = s.status === "live" || s.status === "waiting" || s.status === "ended";
      lobby.hidden = active && !!s.roomCode;
      room.hidden = !(active && s.roomCode);
      if (!s.roomCode) return;

      codeView.textContent = s.roomCode;
      startBtn.hidden = !(s.isHost && s.status === "waiting");
      playRow.hidden = s.status !== "live";

      if (s.status === "waiting") timerEl.textContent = "호스트가 시작하기를 기다리는 중";
      else if (s.status === "live") timerEl.textContent = `남은 시간 ${fmt(SB_RANK.remainingMs())}`;
      else if (s.status === "ended") timerEl.textContent = "배틀 종료 · 최종 순위";
      else timerEl.textContent = "대기 중";

      myEl.textContent = `내 배틀 점수 ${s.battleScore || 0} PTS`;

      board.innerHTML = players.length
        ? players.map((p, i) => {
            const me = p.id === SB_RANK.session.uid ? " me" : "";
            return `<li class="rank-row${me}">
              <span class="rank-pos">${i + 1}</span>
              <span class="rank-avatar">${p.avatar || "🎮"}</span>
              <span class="rank-name">${p.name || "Player"}</span>
              <span class="rank-score">${Number(p.score || 0)} PTS</span>
            </li>`;
          }).join("")
        : `<li class="rank-empty">아직 참가자가 없어요</li>`;
    };

    const onUpdate = (e) => render(e.detail);
    document.addEventListener("sb-rank-update", onUpdate);

    const profile = () => ({ name: state.name || "Player", avatar: state.avatar || "🎮" });

    root.querySelector("#rank-create").addEventListener("click", async () => {
      try {
        const code = await SB_RANK.createRoom({
          ...profile(),
          durationSec: Number(durationEl.value) || 300
        });
        codeInput.value = code;
        toast(`방 생성 · ${code}`);
        if (typeof gtag === "function") gtag("event", "rank_create", { room: code });
      } catch (err) {
        toast(err.message || "방 생성에 실패했어요.");
      }
    });

    root.querySelector("#rank-join").addEventListener("click", async () => {
      try {
        const code = await SB_RANK.joinRoom({ code: codeInput.value, ...profile() });
        toast(`참가 완료 · ${code}`);
        if (typeof gtag === "function") gtag("event", "rank_join", { room: code });
      } catch (err) {
        toast(err.message || "참가에 실패했어요.");
      }
    });

    startBtn.addEventListener("click", async () => {
      try {
        await SB_RANK.startBattle();
        toast("배틀 시작! 게임을 플레이하세요");
      } catch (err) {
        toast(err.message || "시작에 실패했어요.");
      }
    });

    root.querySelector("#rank-share").addEventListener("click", async () => {
      const url = SB_RANK.shareUrl();
      try {
        await navigator.clipboard.writeText(url);
        toast("참가 링크를 복사했어요");
      } catch (_) {
        toast(url);
      }
      clearTimeout(copyTimer);
      copyTimer = setTimeout(() => {}, 0);
    });

    root.querySelector("#rank-leave").addEventListener("click", async () => {
      await SB_RANK.leave();
      lobby.hidden = false;
      room.hidden = true;
      toast("배틀에서 나왔어요");
    });

    root.querySelector("#rank-to-home").addEventListener("click", () => {
      document.getElementById("btn-back-home")?.click();
    });

    // URL ?room= 자동 참가 지원은 app에서 처리. 여기선 기존 세션 복원 표시
    if (SB_RANK.session.roomCode) render({ ...SB_RANK.session, players: SB_RANK.session.players });
    else render(SB_RANK.session);

    this._cleanup = () => {
      document.removeEventListener("sb-rank-update", onUpdate);
      clearTimeout(copyTimer);
    };
  },
  unmount() {
    if (this._cleanup) this._cleanup();
  }
};
