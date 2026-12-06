window.Games = window.Games || {};

Games.celebrity = {
  title: "유명인 타자",
  emoji: "⌨️",

  mount(root, ctx) {
    const pool = [...SB_DATA.celebrities].sort(() => Math.random() - 0.5);
    let index = 0;
    let streak = 0;
    let locked = false;

    root.innerHTML = `
      <div class="celeb-layout">
        <div class="celeb-meta">
          <span class="badge" id="celeb-diff">쉬움</span>
          <span>문제 <strong id="celeb-qnum">1</strong> / ${pool.length}</span>
          <span class="streak">🔥 연속 <span id="celeb-streak">0</span></span>
        </div>
        <div class="celeb-hint" id="celeb-hint"></div>
        <div class="celeb-input-row">
          <input id="celeb-input" type="text" autocomplete="off" placeholder="이름을 타자로 입력..." />
          <button class="btn" id="celeb-submit" type="button">확인</button>
          <button class="btn ghost" id="celeb-skip" type="button">넘어가기</button>
        </div>
        <p class="blocks-tip" id="celeb-feedback">힌트를 보고 유명인 이름을 맞춰보세요!</p>
      </div>
    `;

    const hintEl = root.querySelector("#celeb-hint");
    const input = root.querySelector("#celeb-input");
    const diffEl = root.querySelector("#celeb-diff");
    const qnum = root.querySelector("#celeb-qnum");
    const streakEl = root.querySelector("#celeb-streak");
    const feedback = root.querySelector("#celeb-feedback");

    const normalize = (s) => s.toLowerCase().replace(/\s+/g, "").replace(/[._-]/g, "");

    const show = () => {
      locked = false;
      const item = pool[index];
      hintEl.textContent = item.hint;
      qnum.textContent = String(index + 1);
      diffEl.textContent = item.difficulty === "easy" ? "쉬움" : item.difficulty === "medium" ? "보통" : "도전";
      diffEl.className = "badge" + (item.difficulty === "hard" ? " hard" : "");
      input.value = "";
      input.focus();
      feedback.textContent = "힌트를 보고 유명인 이름을 맞춰보세요!";
    };

    const scoreFor = (diff, st) => {
      const base = diff === "easy" ? 40 : diff === "medium" ? 70 : 100;
      return base + Math.min(st, 5) * 10;
    };

    const next = () => {
      index += 1;
      if (index >= pool.length) {
        feedback.textContent = "🎉 모든 유명인을 클리어! 홈에서 다른 게임도 도전하세요.";
        input.disabled = true;
        return;
      }
      show();
    };

    const check = () => {
      if (locked || index >= pool.length) return;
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

    root.querySelector("#celeb-submit").addEventListener("click", check);
    root.querySelector("#celeb-skip").addEventListener("click", () => {
      if (locked || index >= pool.length) return;
      streak = 0;
      streakEl.textContent = "0";
      feedback.textContent = `스킵 · 정답은 「${pool[index].name}」`;
      locked = true;
      setTimeout(next, 800);
    });
    input.addEventListener("keydown", (e) => {
      if (e.key === "Enter") check();
    });

    show();
  },

  unmount() {}
};
