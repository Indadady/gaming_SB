window.Games = window.Games || {};

Games.flagquiz = {
  title: "국기·수도 퀴즈",
  emoji: "🚩",

  mount(root, ctx) {
    const bank = SB_DATA.flags || [];
    if (!bank.length) {
      root.innerHTML = `<p class="blocks-tip">국기 데이터를 불러오지 못했어요. 새로고침 해주세요.</p>`;
      return;
    }

    // 난이도 높게: hard 비중을 크게, 전체 셔플 후 플레이
    const weighted = [
      ...bank.filter((x) => x.difficulty === "hard"),
      ...bank.filter((x) => x.difficulty === "hard"),
      ...bank.filter((x) => x.difficulty === "medium"),
      ...bank
    ];
    const pool = [...new Map(weighted.map((x) => [x.code, x])).values()]
      .sort(() => Math.random() - 0.5);

    let index = 0;
    let phase = "country"; // country -> capital
    let locked = false;
    let correctCountry = 0;
    let correctCapital = 0;

    root.innerHTML = `
      <div class="landmark-layout flag-layout">
        <div class="landmark-progress">
          <span>나라 <strong id="fq-round">1</strong> / ${pool.length}</span>
          <span>전 세계 <strong>${bank.length}</strong>국 · 8지선다</span>
          <span class="badge hard" id="fq-phase">나라 이름</span>
        </div>
        <div class="flag-photo-wrap">
          <div id="fq-loading" class="lm-loading" hidden>국기 불러오는 중...</div>
          <img id="fq-img" class="flag-img" alt="세계 국기" referrerpolicy="no-referrer" decoding="async" />
        </div>
        <p class="blocks-tip" id="fq-feedback">국기를 보고 나라 이름을 맞춰보세요. 이어서 수도도 묻습니다!</p>
        <div class="landmark-options" id="fq-options"></div>
      </div>
    `;

    const img = root.querySelector("#fq-img");
    const loading = root.querySelector("#fq-loading");
    const optionsEl = root.querySelector("#fq-options");
    const feedback = root.querySelector("#fq-feedback");
    const roundEl = root.querySelector("#fq-round");
    const phaseEl = root.querySelector("#fq-phase");

    const shuffle = (arr) => [...arr].sort(() => Math.random() - 0.5);
    const scoreFor = (diff, kind) => {
      const base = diff === "easy" ? 80 : diff === "medium" ? 120 : 160;
      return kind === "capital" ? base + 40 : base;
    };

    const setFlag = (item) => {
      loading.hidden = false;
      img.style.opacity = "0.25";
      const onOk = () => {
        loading.hidden = true;
        img.style.opacity = "1";
      };
      const onFail = () => {
        loading.hidden = true;
        img.style.opacity = "0";
        feedback.textContent = `국기 이미지 지연 · 힌트 코드: ${item.code.toUpperCase()}`;
      };
      img.onload = onOk;
      img.onerror = onFail;
      img.alt = "세계 국기";
      img.removeAttribute("src");
      img.src = item.flag;
      if (img.complete && img.naturalWidth > 0) onOk();
    };

    const fillChoices = (correct, kind) => {
      const key = kind === "country" ? "country" : "capital";
      const wrongPool = shuffle(bank.filter((x) => x[key] !== correct[key])).slice(0, 7);
      return shuffle([correct[key], ...wrongPool.map((x) => x[key])]);
    };

    const render = () => {
      locked = false;
      const item = pool[index];
      roundEl.textContent = String(index + 1);
      setFlag(item);

      if (phase === "country") {
        phaseEl.textContent = "나라 이름";
        phaseEl.className = "badge hard";
        feedback.textContent = "이 국기의 나라는 어디일까요? (8지선다 · 고난도)";
        const choices = fillChoices(item, "country");
        optionsEl.innerHTML = "";
        choices.forEach((name) => {
          const btn = document.createElement("button");
          btn.type = "button";
          btn.className = "option-btn";
          btn.textContent = name;
          btn.addEventListener("click", () => {
            if (locked) return;
            locked = true;
            const ok = name === item.country;
            [...optionsEl.children].forEach((el) => {
              el.disabled = true;
              if (el.textContent === item.country) el.classList.add("correct");
            });
            if (ok) {
              btn.classList.add("correct");
              correctCountry += 1;
              const gained = scoreFor(item.difficulty, "country");
              ctx.addScore(gained);
              feedback.textContent = `정답! ${item.country} · +${gained}점 · 이제 수도!`;
              ctx.toast(`🚩 나라 정답! +${gained}`);
            } else {
              btn.classList.add("wrong");
              feedback.textContent = `아쉬워요! 나라는 ${item.country} · 수도도 도전해 볼까요?`;
            }
            setTimeout(() => {
              phase = "capital";
              render();
            }, 850);
          });
          optionsEl.appendChild(btn);
        });
        return;
      }

      // capital phase
      phaseEl.textContent = "수도";
      phaseEl.className = "badge";
      feedback.textContent = `${item.country}의 수도는? (8지선다 · 고난도)`;
      const choices = fillChoices(item, "capital");
      optionsEl.innerHTML = "";
      choices.forEach((name) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "option-btn";
        btn.textContent = name;
        btn.addEventListener("click", () => {
          if (locked) return;
          locked = true;
          const ok = name === item.capital;
          [...optionsEl.children].forEach((el) => {
            el.disabled = true;
            if (el.textContent === item.capital) el.classList.add("correct");
          });
          if (ok) {
            btn.classList.add("correct");
            correctCapital += 1;
            const gained = scoreFor(item.difficulty, "capital");
            ctx.addScore(gained);
            feedback.textContent = `정답! ${item.country}의 수도는 ${item.capital} · +${gained}점`;
            ctx.toast(`🏛 수도 정답! +${gained}`);
          } else {
            btn.classList.add("wrong");
            feedback.textContent = `아쉬워요! ${item.country}의 수도는 ${item.capital}`;
          }
          setTimeout(() => {
            index += 1;
            phase = "country";
            if (index >= pool.length) {
              feedback.textContent = `🏁 완료! 나라 ${correctCountry}/${pool.length} · 수도 ${correctCapital}/${pool.length} · 총 ${bank.length}개국`;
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

    render();
  },

  unmount() {}
};
