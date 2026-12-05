window.Games = window.Games || {};

Games.landmark = {
  title: "랜드마크 추리",
  emoji: "🌍",

  mount(root, ctx) {
    const pool = [...SB_DATA.landmarks].sort(() => Math.random() - 0.5).slice(0, 12);
    let index = 0;
    let locked = false;

    root.innerHTML = `
      <div class="landmark-layout">
        <div class="landmark-progress">
          <span>라운드 <strong id="lm-round">1</strong> / ${pool.length}</span>
          <span class="badge" id="lm-diff">EASY</span>
        </div>
        <div class="landmark-photo-wrap">
          <img id="lm-img" alt="세계 유명 랜드마크" />
          <div class="landmark-fog"></div>
        </div>
        <p class="blocks-tip" id="lm-feedback">사진을 보고 랜드마크 이름을 맞춰보세요. 쉬운 곳부터 어려운 곳까지!</p>
        <div class="landmark-options" id="lm-options"></div>
      </div>
    `;

    const img = root.querySelector("#lm-img");
    const optionsEl = root.querySelector("#lm-options");
    const feedback = root.querySelector("#lm-feedback");
    const roundEl = root.querySelector("#lm-round");
    const diffEl = root.querySelector("#lm-diff");

    const shuffle = (arr) => [...arr].sort(() => Math.random() - 0.5);

    const scoreFor = (diff) => (diff === "easy" ? 50 : diff === "medium" ? 80 : 120);

    const render = () => {
      locked = false;
      const item = pool[index];
      roundEl.textContent = String(index + 1);
      diffEl.textContent = item.difficulty.toUpperCase();
      diffEl.className = "badge" + (item.difficulty === "hard" ? " hard" : "");
      img.src = item.image;
      img.onerror = () => {
        img.alt = item.name;
        img.style.background = "#0b3d91";
      };
      feedback.textContent = `힌트 지역: ${item.country}`;

      const wrong = shuffle(SB_DATA.landmarks.filter((l) => l.name !== item.name)).slice(0, 3).map((l) => l.name);
      const choices = shuffle([item.name, ...wrong]);
      optionsEl.innerHTML = "";
      choices.forEach((name) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "option-btn";
        btn.textContent = name;
        btn.addEventListener("click", () => {
          if (locked) return;
          locked = true;
          const correct = name === item.name;
          [...optionsEl.children].forEach((el) => {
            el.disabled = true;
            if (el.textContent === item.name) el.classList.add("correct");
          });
          if (correct) {
            btn.classList.add("correct");
            const gained = scoreFor(item.difficulty);
            ctx.addScore(gained);
            feedback.textContent = `정답! ${item.name} (${item.country}) · +${gained}점`;
            ctx.toast(`🌍 정답! +${gained}`);
          } else {
            btn.classList.add("wrong");
            feedback.textContent = `아쉬워요! 정답은 ${item.name}`;
          }
          setTimeout(() => {
            index += 1;
            if (index >= pool.length) {
              feedback.textContent = "🏁 랜드마크 투어 완료! 홈으로 돌아가 다른 게임도 즐겨보세요.";
              optionsEl.innerHTML = "";
              return;
            }
            render();
          }, 900);
        });
        optionsEl.appendChild(btn);
      });
    };

    render();
  },

  unmount() {}
};
