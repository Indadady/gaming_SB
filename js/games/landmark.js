window.Games = window.Games || {};

Games.landmark = {
  title: "랜드마크 추리",
  emoji: "🌍",

  mount(root, ctx) {
    const bank = SB_DATA.landmarks || [];
    const pool = [...bank].sort(() => Math.random() - 0.5);
    let index = 0;
    let locked = false;
    let correctCount = 0;

    root.innerHTML = `
      <div class="landmark-layout">
        <div class="landmark-progress">
          <span>라운드 <strong id="lm-round">1</strong> / ${pool.length}</span>
          <span>전체 랜드마크 <strong>${bank.length}</strong>곳</span>
          <span class="badge" id="lm-diff">EASY</span>
        </div>
        <div class="landmark-photo-wrap">
          <div id="lm-loading" class="lm-loading">사진 불러오는 중...</div>
          <img id="lm-img" alt="세계 유명 랜드마크" referrerpolicy="no-referrer" decoding="async" />
          <div class="landmark-fog"></div>
        </div>
        <p class="blocks-tip" id="lm-feedback">사진을 보고 랜드마크 이름을 맞춰보세요. 쉬운 곳부터 어려운 곳까지!</p>
        <div class="landmark-options" id="lm-options"></div>
      </div>
    `;

    const img = root.querySelector("#lm-img");
    const loading = root.querySelector("#lm-loading");
    const optionsEl = root.querySelector("#lm-options");
    const feedback = root.querySelector("#lm-feedback");
    const roundEl = root.querySelector("#lm-round");
    const diffEl = root.querySelector("#lm-diff");

    const shuffle = (arr) => [...arr].sort(() => Math.random() - 0.5);
    const scoreFor = (diff) => (diff === "easy" ? 50 : diff === "medium" ? 80 : 120);

    const setImage = (item) => {
      loading.hidden = false;
      img.style.opacity = "0.25";
      img.onload = () => {
        loading.hidden = true;
        img.style.opacity = "1";
      };
      img.onerror = () => {
        // wsrv 실패 시 Wikipedia 원본 URL로 1회 폴백
        if (!img.dataset.fallback && item.image && item.image.includes("wsrv.nl/?url=")) {
          img.dataset.fallback = "1";
          try {
            const raw = decodeURIComponent(item.image.split("wsrv.nl/?url=")[1].split("&")[0]);
            img.src = raw;
            return;
          } catch (_) {}
        }
        loading.textContent = `${item.name} 사진 준비 중`;
        loading.hidden = false;
        img.style.opacity = "0";
      };
      delete img.dataset.fallback;
      img.alt = item.name;
      img.src = item.image;
    };

    const render = () => {
      locked = false;
      const item = pool[index];
      roundEl.textContent = String(index + 1);
      diffEl.textContent = item.difficulty.toUpperCase();
      diffEl.className = "badge" + (item.difficulty === "hard" ? " hard" : "");
      loading.textContent = "사진 불러오는 중...";
      setImage(item);
      feedback.textContent = `힌트 지역: ${item.country}`;

      const wrong = shuffle(bank.filter((l) => l.name !== item.name)).slice(0, 3).map((l) => l.name);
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
            correctCount += 1;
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
              feedback.textContent = `🏁 완료! ${correctCount}/${pool.length} 맞춤 · 랜드마크 ${bank.length}곳 투어 끝!`;
              optionsEl.innerHTML = "";
              loading.hidden = true;
              return;
            }
            render();
          }, 900);
        });
        optionsEl.appendChild(btn);
      });
    };

    if (!bank.length) {
      feedback.textContent = "랜드마크 데이터를 불러오지 못했어요.";
      return;
    }
    render();
  },

  unmount() {}
};
