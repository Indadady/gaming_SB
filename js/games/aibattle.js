window.Games = window.Games || {};

Games.aibattle = {
  title: "AI 제시어 배틀",
  emoji: "🤖",

  mount(root, ctx) {
    const prompts = [...SB_DATA.aiPrompts].sort(() => Math.random() - 0.5);
    let round = 0;
    let playerPts = 0;
    let aiPts = 0;
    let locked = false;

    root.innerHTML = `
      <div class="ai-layout">
        <div class="ai-vs">
          <div class="ai-side">
            <div class="face" id="ai-player-face">${ctx.state.avatar}</div>
            <div>${ctx.state.name}</div>
            <div class="pts" id="ai-player-pts">0</div>
          </div>
          <div class="vs">VS</div>
          <div class="ai-side">
            <div class="face">🤖</div>
            <div>SB-AI</div>
            <div class="pts" id="ai-bot-pts">0</div>
          </div>
        </div>
        <div class="prompt-box">
          <small>ROUND <span id="ai-round">1</span> · RANDOM PROMPT</small>
          <h3 id="ai-prompt">...</h3>
        </div>
        <div class="ai-answers" id="ai-answers"></div>
        <div class="round-result" id="ai-result">가장 센스 있는 답을 고르세요. 빠르고 창의적일수록 유리!</div>
        <div style="display:flex;gap:8px;justify-content:center;">
          <button class="btn ghost" id="ai-next" type="button" hidden>다음 라운드</button>
        </div>
      </div>
    `;

    const promptEl = root.querySelector("#ai-prompt");
    const answersEl = root.querySelector("#ai-answers");
    const resultEl = root.querySelector("#ai-result");
    const nextBtn = root.querySelector("#ai-next");
    const playerPtsEl = root.querySelector("#ai-player-pts");
    const botPtsEl = root.querySelector("#ai-bot-pts");
    const roundEl = root.querySelector("#ai-round");

    const renderRound = () => {
      locked = false;
      nextBtn.hidden = true;
      const item = prompts[round % prompts.length];
      roundEl.textContent = String(round + 1);
      promptEl.textContent = item.prompt;
      resultEl.textContent = "가장 센스 있는 답을 고르세요. 빠르고 창의적일수록 유리!";
      answersEl.innerHTML = "";

      const shuffled = [...item.answers].sort(() => Math.random() - 0.5);
      shuffled.forEach((ans) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.textContent = ans.text;
        btn.addEventListener("click", () => pick(ans, item));
        answersEl.appendChild(btn);
      });
    };

    const pick = (ans, item) => {
      if (locked) return;
      locked = true;
      [...answersEl.querySelectorAll("button")].forEach((b) => { b.disabled = true; });

      // AI picks with slight bias to high points, but random
      const aiChoice = [...item.answers].sort((a, b) => {
        const jitter = Math.random() * 20 - 10;
        return (b.points + jitter) - (a.points + jitter);
      })[0];

      const playerGain = ans.points;
      const aiGain = aiChoice.points;
      playerPts += playerGain;
      aiPts += aiGain;
      playerPtsEl.textContent = String(playerPts);
      botPtsEl.textContent = String(aiPts);
      ctx.addScore(playerGain);

      let verdict;
      if (playerGain > aiGain) verdict = `당신이 이김! ${ans.text} (+${playerGain}) vs AI ${aiChoice.text} (+${aiGain})`;
      else if (playerGain < aiGain) verdict = `AI 한 수 위… ${ans.text} (+${playerGain}) vs AI ${aiChoice.text} (+${aiGain})`;
      else verdict = `무승부! 둘 다 +${playerGain} · AI도 ${aiChoice.text}`;
      resultEl.textContent = verdict;
      ctx.toast(playerGain >= aiGain ? "🔥 포인트 획득!" : "🤖 AI가 앞섰어요");

      nextBtn.hidden = false;
      nextBtn.textContent = round >= 7 ? "최종 결과 보기" : "다음 라운드";
    };

    nextBtn.addEventListener("click", () => {
      round += 1;
      if (round >= 8) {
        answersEl.innerHTML = "";
        nextBtn.hidden = true;
        const win = playerPts >= aiPts;
        resultEl.textContent = win
          ? `🏆 승리! ${ctx.state.name} ${playerPts} vs AI ${aiPts}`
          : `🤖 AI 승… ${ctx.state.name} ${playerPts} vs AI ${aiPts} · 다시 도전해보세요!`;
        if (win) ctx.addScore(100);
        ctx.toast(win ? "🏆 AI 배틀 승리 보너스 +100" : "다시 도전!");
        return;
      }
      renderRound();
    });

    renderRound();
  },

  unmount() {}
};
