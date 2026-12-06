window.Games = window.Games || {};

Games.celebrity = {
  title: "유명인 타자",
  emoji: "⌨️",

  mount(root, ctx) {
    const bank = SB_DATA.celebrities || [];
    if (!bank.length) {
      root.innerHTML = `<p class="blocks-tip">유명인 데이터를 불러오지 못했어요. 새로고침 해주세요.</p>`;
      return;
    }

    const SESSION = 100;
    let pool = [];
    let index = 0;
    let streak = 0;
    let locked = false;
    let hintUsed = false;
    let started = false;

    const cho = (str) => {
      const CHO = ["ㄱ","ㄲ","ㄴ","ㄷ","ㄸ","ㄹ","ㅁ","ㅂ","ㅃ","ㅅ","ㅆ","ㅇ","ㅈ","ㅉ","ㅊ","ㅋ","ㅌ","ㅍ","ㅎ"];
      return String(str || "").split("").map((ch) => {
        const code = ch.charCodeAt(0);
        if (code < 0xac00 || code > 0xd7a3) return /[A-Za-z0-9]/.test(ch) ? ch : (ch === " " ? " " : "");
        return CHO[Math.floor((code - 0xac00) / 588)] || "";
      }).join("");
    };

    const shuffle = (arr) => [...arr].sort(() => Math.random() - 0.5);

    root.innerHTML = `
      <div class="celeb-layout">
        <div class="quiz-setup" id="celeb-setup">
          <h3>유명인 타자 준비</h3>
          <p>한국·세계 유명인 DB <strong>${bank.length}</strong>명 중<br>랜덤 <strong>${SESSION}</strong>명이 나옵니다.</p>
          <button type="button" class="btn-primary" id="celeb-start">100문제 시작!</button>
        </div>
        <div id="celeb-play" hidden>
          <div class="celeb-meta">
            <span class="badge" id="celeb-diff">쉬움</span>
            <span>문제 <strong id="celeb-qnum">1</strong> / <span id="celeb-total">${SESSION}</span></span>
            <span class="streak">🔥 연속 <span id="celeb-streak">0</span></span>
          </div>
          <div class="celeb-hint" id="celeb-hint"></div>
          <div class="celeb-input-row">
            <input id="celeb-input" type="text" autocomplete="off" placeholder="이름을 타자로 입력..." />
            <button class="btn" id="celeb-submit" type="button">확인</button>
            <button class="btn ghost" id="celeb-skip" type="button">넘어가기</button>
          </div>
          <div class="quiz-hint-row">
            <button type="button" class="btn ghost" id="celeb-letter-hint">첫글자·초성 힌트</button>
            <span id="celeb-hint-extra" class="quiz-hint-text"></span>
          </div>
          <p class="blocks-tip" id="celeb-feedback">힌트를 보고 유명인 이름을 맞춰보세요! (힌트 쓰면 점수 ↓)</p>
        </div>
      </div>
    `;

    const setup = root.querySelector("#celeb-setup");
    const play = root.querySelector("#celeb-play");
    const hintEl = root.querySelector("#celeb-hint");
    const input = root.querySelector("#celeb-input");
    const diffEl = root.querySelector("#celeb-diff");
    const qnum = root.querySelector("#celeb-qnum");
    const totalEl = root.querySelector("#celeb-total");
    const streakEl = root.querySelector("#celeb-streak");
    const feedback = root.querySelector("#celeb-feedback");
    const hintExtra = root.querySelector("#celeb-hint-extra");
    const letterHintBtn = root.querySelector("#celeb-letter-hint");

    const normalize = (s) => s.toLowerCase().replace(/\s+/g, "").replace(/[._-]/g, "");

    const show = () => {
      locked = false;
      hintUsed = false;
      hintExtra.textContent = "";
      const item = pool[index];
      hintEl.textContent = item.hint;
      qnum.textContent = String(index + 1);
      totalEl.textContent = String(pool.length);
      diffEl.textContent = item.difficulty === "easy" ? "쉬움" : item.difficulty === "medium" ? "보통" : "도전";
      diffEl.className = "badge" + (item.difficulty === "hard" ? " hard" : "");
      input.value = "";
      input.disabled = false;
      input.focus();
      feedback.textContent = "힌트를 보고 유명인 이름을 맞춰보세요! (힌트 쓰면 점수 ↓)";
    };

    const scoreFor = (diff, st) => {
      const base = diff === "easy" ? 40 : diff === "medium" ? 70 : 100;
      let pts = base + Math.min(st, 5) * 10;
      if (hintUsed) pts = Math.max(15, Math.floor(pts * 0.6));
      return pts;
    };

    const next = () => {
      index += 1;
      if (index >= pool.length) {
        feedback.textContent = `🎉 ${pool.length}문제 클리어! 다시 시작하면 다른 유명인이 나와요.`;
        input.disabled = true;
        letterHintBtn.disabled = true;
        return;
      }
      show();
    };

    const check = () => {
      if (!started || locked || index >= pool.length) return;
      const item = pool[index];
      const guess = normalize(input.value.trim());
      if (!guess) return;
      locked = true;
      const answers = [item.name, ...(item.aliases || [])].map(normalize);
      if (answers.includes(guess)) {
        streak += 1;
        streakEl.textContent = String(streak);
        const gained = scoreFor(item.difficulty, streak);
        ctx.addScore(gained);
        feedback.textContent = `정답! ${item.name} · +${gained}점`;
        ctx.toast(`⌨️ ${item.name} 정답! +${gained}`);
        setTimeout(next, 700);
      } else {
        streak = 0;
        streakEl.textContent = "0";
        feedback.textContent = `아쉽! 정답은 「${item.name}」`;
        setTimeout(next, 1100);
      }
    };

    letterHintBtn.addEventListener("click", () => {
      if (!started || locked || index >= pool.length) return;
      const item = pool[index];
      hintUsed = true;
      const first = String(item.name || "").trim().charAt(0);
      hintExtra.textContent = `첫글자 ${first} · 초성 ${cho(item.name)}`;
    });

    root.querySelector("#celeb-submit").addEventListener("click", check);
    root.querySelector("#celeb-skip").addEventListener("click", () => {
      if (!started || locked || index >= pool.length) return;
      streak = 0;
      streakEl.textContent = "0";
      feedback.textContent = `넘어가기 · 정답은 「${pool[index].name}」`;
      locked = true;
      setTimeout(next, 800);
    });
    input.addEventListener("keydown", (e) => {
      if (e.key === "Enter") check();
    });

    root.querySelector("#celeb-start").addEventListener("click", () => {
      pool = shuffle(bank).slice(0, Math.min(SESSION, bank.length));
      index = 0;
      streak = 0;
      streakEl.textContent = "0";
      started = true;
      setup.hidden = true;
      play.hidden = false;
      show();
    });
  },

  unmount() {}
};
