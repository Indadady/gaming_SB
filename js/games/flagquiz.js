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

    let pool = [];
    let index = 0;
    let phase = "country";
    let locked = false;
    let correctCountry = 0;
    let correctCapital = 0;
    let sessionSize = 10;

    const shuffle = (arr) => [...arr].sort(() => Math.random() - 0.5);
    const scoreFor = (diff, kind) => {
      const base = diff === "easy" ? 90 : diff === "medium" ? 130 : 170;
      return kind === "capital" ? base + 50 : base;
    };

    root.innerHTML = `
      <div class="landmark-layout flag-layout">
        <div class="quiz-setup" id="fq-setup">
          <h3>국기·수도 퀴즈 준비</h3>
          <p>8지선다 도전 난이도입니다. 나라 이름 다음에 짧은 국가 설명과 함께 수도까지 맞춰보세요.</p>
          <div class="quiz-session-toggles" id="fq-session">
            <button type="button" class="rank-dur-btn active" data-n="10">10개국</button>
            <button type="button" class="rank-dur-btn" data-n="20">20개국</button>
            <button type="button" class="rank-dur-btn" data-n="0">전체 ${bank.length}국</button>
          </div>
          <button type="button" class="btn-primary" id="fq-start">시작하기</button>
        </div>
        <div id="fq-play" hidden>
          <div class="landmark-progress">
            <span>나라 <strong id="fq-round">1</strong> / <span id="fq-total">10</span></span>
            <span>8지선다 · 도전</span>
            <span class="badge hard" id="fq-phase">나라 이름</span>
          </div>
          <div class="flag-photo-wrap">
            <div id="fq-loading" class="lm-loading" hidden>국기 불러오는 중...</div>
            <img id="fq-img" class="flag-img" alt="세계 국기" referrerpolicy="no-referrer" decoding="async" />
          </div>
          <p class="flag-blurb" id="fq-blurb" hidden></p>
          <p class="blocks-tip" id="fq-feedback">국기를 보고 나라 이름을 맞춰보세요!</p>
          <div class="landmark-options" id="fq-options"></div>
        </div>
      </div>
    `;

    const setup = root.querySelector("#fq-setup");
    const play = root.querySelector("#fq-play");
    const img = root.querySelector("#fq-img");
    const loading = root.querySelector("#fq-loading");
    const optionsEl = root.querySelector("#fq-options");
    const feedback = root.querySelector("#fq-feedback");
    const blurbEl = root.querySelector("#fq-blurb");
    const roundEl = root.querySelector("#fq-round");
    const totalEl = root.querySelector("#fq-total");
    const phaseEl = root.querySelector("#fq-phase");
    const sessionBox = root.querySelector("#fq-session");

    const showBlurb = (item, visible) => {
      const text = (item && item.blurb) ? String(item.blurb).trim() : "";
      if (!visible || !text) {
        blurbEl.hidden = true;
        blurbEl.textContent = "";
        return;
      }
      blurbEl.hidden = false;
      blurbEl.textContent = text;
    };

    sessionBox.querySelectorAll(".rank-dur-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        sessionBox.querySelectorAll(".rank-dur-btn").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        sessionSize = Number(btn.dataset.n) || 0;
      });
    });

    const setFlag = (item) => {
      loading.hidden = false;
      img.style.opacity = "0.25";
      const onOk = () => { loading.hidden = true; img.style.opacity = "1"; };
      const onFail = () => {
        loading.hidden = true;
        img.style.opacity = "0";
        feedback.textContent = `국기 이미지 지연 · 코드 ${item.code.toUpperCase()}`;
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
      totalEl.textContent = String(pool.length);
      setFlag(item);

      if (phase === "country") {
        phaseEl.textContent = "나라 이름";
        phaseEl.className = "badge hard";
        showBlurb(item, false);
        feedback.textContent = "이 국기의 나라는? (8지선다 · 도전)";
        optionsEl.innerHTML = "";
        fillChoices(item, "country").forEach((name) => {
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
              feedback.textContent = `아쉬워요! 나라는 ${item.country} · 수도도 도전!`;
            }
            showBlurb(item, true);
            setTimeout(() => { phase = "capital"; render(); }, 850);
          });
          optionsEl.appendChild(btn);
        });
        return;
      }

      phaseEl.textContent = "수도";
      phaseEl.className = "badge";
      showBlurb(item, true);
      feedback.textContent = `${item.country}의 수도는? (8지선다 · 도전)`;
      optionsEl.innerHTML = "";
      fillChoices(item, "capital").forEach((name) => {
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
            feedback.textContent = `정답! 수도 ${item.capital} · +${gained}점`;
            ctx.toast(`🏛 수도 정답! +${gained}`);
          } else {
            btn.classList.add("wrong");
            feedback.textContent = `아쉬워요! ${item.country}의 수도는 ${item.capital}`;
          }
          showBlurb(item, true);
          setTimeout(() => {
            index += 1;
            phase = "country";
            if (index >= pool.length) {
              feedback.textContent = `🏁 세션 완료! 나라 ${correctCountry}/${pool.length} · 수도 ${correctCapital}/${pool.length}`;
              optionsEl.innerHTML = "";
              loading.hidden = true;
              showBlurb(null, false);
              return;
            }
            render();
          }, 900);
        });
        optionsEl.appendChild(btn);
      });
    };

    root.querySelector("#fq-start").addEventListener("click", () => {
      const weighted = [
        ...bank.filter((x) => x.difficulty === "hard"),
        ...bank.filter((x) => x.difficulty === "hard"),
        ...bank.filter((x) => x.difficulty === "medium"),
        ...bank
      ];
      const uniq = [...new Map(weighted.map((x) => [x.code, x])).values()];
      const shuffled = shuffle(uniq);
      pool = sessionSize > 0 ? shuffled.slice(0, Math.min(sessionSize, shuffled.length)) : shuffled;
      index = 0;
      phase = "country";
      correctCountry = 0;
      correctCapital = 0;
      setup.hidden = true;
      play.hidden = false;
      render();
    });
  },

  unmount() {}
};
