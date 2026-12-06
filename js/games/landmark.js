window.Games = window.Games || {};

Games.landmark = {
  title: "랜드마크 추리",
  emoji: "🌍",

  mount(root, ctx) {
    const bank = SB_DATA.landmarks || [];
    if (!bank.length) {
      root.innerHTML = `<p class="blocks-tip">랜드마크 데이터를 불러오지 못했어요.</p>`;
      return;
    }

    let pool = [];
    let index = 0;
    let locked = false;
    let correctCount = 0;
    let hintUsed = false;
    let sessionSize = 10;
    let started = false;

    const cho = (str) => {
      const CHO = ["ㄱ","ㄲ","ㄴ","ㄷ","ㄸ","ㄹ","ㅁ","ㅂ","ㅃ","ㅅ","ㅆ","ㅇ","ㅈ","ㅉ","ㅊ","ㅋ","ㅌ","ㅍ","ㅎ"];
      return String(str || "").replace(/[()（）].*$/, "").split("").map((ch) => {
        const code = ch.charCodeAt(0);
        if (code < 0xac00 || code > 0xd7a3) return /[A-Za-z0-9]/.test(ch) ? ch : (ch === " " ? " " : "");
        return CHO[Math.floor((code - 0xac00) / 588)] || "";
      }).join("");
    };

    const diffKo = (d) => (d === "easy" ? "쉬움" : d === "medium" ? "보통" : "도전");

    root.innerHTML = `
      <div class="landmark-layout" id="lm-root">
        <div class="quiz-setup" id="lm-setup">
          <h3>랜드마크 추리 준비</h3>
          <p>난이도는 그대로 도전 모드(8지선다)입니다. 몇 문제를 한 번에 할지 고르세요.</p>
          <div class="quiz-session-toggles" id="lm-session">
            <button type="button" class="rank-dur-btn active" data-n="10">10문제</button>
            <button type="button" class="rank-dur-btn" data-n="20">20문제</button>
            <button type="button" class="rank-dur-btn" data-n="0">전체 ${bank.length}곳</button>
          </div>
          <button type="button" class="btn-primary" id="lm-start">시작하기</button>
        </div>
        <div id="lm-play" hidden>
          <div class="landmark-progress">
            <span>문제 <strong id="lm-round">1</strong> / <span id="lm-total">10</span></span>
            <span>8지선다 · 도전</span>
            <span class="badge" id="lm-diff">도전</span>
          </div>
          <div class="landmark-photo-wrap">
            <div id="lm-loading" class="lm-loading" hidden>사진 불러오는 중...</div>
            <img id="lm-img" alt="세계 유명 랜드마크" referrerpolicy="no-referrer" decoding="async" />
            <div class="landmark-fog"></div>
          </div>
          <p class="blocks-tip" id="lm-feedback">사진을 보고 이름을 맞춰보세요!</p>
          <div class="quiz-hint-row">
            <button type="button" class="btn ghost" id="lm-hint-btn">초성 힌트</button>
            <span id="lm-hint-text" class="quiz-hint-text"></span>
          </div>
          <div class="landmark-options" id="lm-options"></div>
          <div class="lm-gallery-link" id="lm-gallery-link" hidden>
            <div class="lm-gallery-head">
              <strong>내 그림 도감과 연결</strong>
              <span id="lm-gallery-msg">정답을 맞히면 도감 스탬프가 열려요</span>
            </div>
            <div class="lm-gallery-strip" id="lm-gallery-strip"></div>
            <button type="button" class="btn hot" id="lm-gallery-stamp" hidden>🏅 이 랜드마크를 도감에 스탬프</button>
          </div>
        </div>
      </div>
    `;

    const setup = root.querySelector("#lm-setup");
    const play = root.querySelector("#lm-play");
    const img = root.querySelector("#lm-img");
    const loading = root.querySelector("#lm-loading");
    const optionsEl = root.querySelector("#lm-options");
    const feedback = root.querySelector("#lm-feedback");
    const roundEl = root.querySelector("#lm-round");
    const totalEl = root.querySelector("#lm-total");
    const diffEl = root.querySelector("#lm-diff");
    const hintBtn = root.querySelector("#lm-hint-btn");
    const hintText = root.querySelector("#lm-hint-text");
    const sessionBox = root.querySelector("#lm-session");
    const galleryLink = root.querySelector("#lm-gallery-link");
    const galleryStrip = root.querySelector("#lm-gallery-strip");
    const galleryMsg = root.querySelector("#lm-gallery-msg");
    const galleryStampBtn = root.querySelector("#lm-gallery-stamp");

    const GALLERY_KEY = "gaming_SB_gallery_v1";
    const loadGallery = () => {
      try { return JSON.parse(localStorage.getItem(GALLERY_KEY) || "[]"); }
      catch (_) { return []; }
    };
    const saveGallery = (items) => {
      localStorage.setItem(GALLERY_KEY, JSON.stringify(items.slice(0, 24)));
    };

    const refreshGalleryStrip = (item, unlocked) => {
      const items = loadGallery();
      galleryLink.hidden = false;
      galleryStampBtn.hidden = !unlocked;
      galleryStampBtn.dataset.name = item?.name || "";
      galleryStampBtn.dataset.country = item?.country || "";
      if (!items.length) {
        galleryMsg.textContent = unlocked
          ? "도감이 비어 있어요. 그림그리기에서 그리고 도감에 넣어 보세요!"
          : "그림그리기 도감과 연결됩니다";
        galleryStrip.innerHTML = `<p class="blocks-tip">도감 작품이 아직 없어요</p>`;
        return;
      }
      galleryMsg.textContent = unlocked
        ? `정답! 내 도감 ${items.length}작품 · 스탬프를 남겨보세요`
        : `내 도감 ${items.length}작품 · 정답 맞히면 스탬프 가능`;
      galleryStrip.innerHTML = items.slice(0, 6).map((it) => `
        <figure class="lm-gallery-thumb">
          <img src="${it.dataUrl}" alt="${it.title || "도감"}" />
          <figcaption>${it.stamp || "🏅"} ${it.title || "작품"}</figcaption>
        </figure>`).join("");
    };

    sessionBox.querySelectorAll(".rank-dur-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        sessionBox.querySelectorAll(".rank-dur-btn").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        sessionSize = Number(btn.dataset.n) || 0;
      });
    });

    const shuffle = (arr) => [...arr].sort(() => Math.random() - 0.5);
    const scoreFor = (diff) => (diff === "easy" ? 80 : diff === "medium" ? 120 : 160);

    const setImage = (item) => {
      loading.hidden = false;
      loading.textContent = "사진 불러오는 중...";
      img.style.opacity = "0.2";
      const onOk = () => { loading.hidden = true; img.style.opacity = "1"; };
      const onFail = () => {
        if (!img.dataset.fallback && item.image && item.image.includes("wsrv.nl/?url=")) {
          img.dataset.fallback = "1";
          try {
            const raw = decodeURIComponent(item.image.split("wsrv.nl/?url=")[1].split("&")[0]);
            img.src = raw;
            return;
          } catch (_) {}
        }
        loading.hidden = true;
        img.style.opacity = "0";
        feedback.textContent = `나라 힌트: ${item.country || "세계"} (사진 로딩 지연)`;
      };
      img.onload = onOk;
      img.onerror = onFail;
      delete img.dataset.fallback;
      img.alt = "랜드마크 사진";
      img.removeAttribute("src");
      img.src = item.image;
      if (img.complete && img.naturalWidth > 0) onOk();
    };

    const render = () => {
      locked = false;
      hintUsed = false;
      hintText.textContent = "";
      const item = pool[index];
      roundEl.textContent = String(index + 1);
      totalEl.textContent = String(pool.length);
      diffEl.textContent = diffKo(item.difficulty);
      diffEl.className = "badge" + (item.difficulty === "hard" ? " hard" : "");
      setImage(item);
      feedback.textContent = `나라 힌트: ${item.country || "세계"} · 이름을 고르세요`;
      refreshGalleryStrip(item, false);

      const wrong = shuffle(bank.filter((l) => l.name !== item.name)).slice(0, 7).map((l) => l.name);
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
            let gained = scoreFor(item.difficulty);
            if (hintUsed) gained = Math.max(40, Math.floor(gained * 0.7));
            ctx.addScore(gained);
            feedback.textContent = `정답! ${item.name} · +${gained}점`;
            ctx.toast(`🌍 정답! +${gained}`);
            refreshGalleryStrip(item, true);
          } else {
            btn.classList.add("wrong");
            feedback.textContent = `아쉬워요! 정답은 ${item.name}`;
            refreshGalleryStrip(item, false);
          }
          setTimeout(() => {
            index += 1;
            if (index >= pool.length) {
              feedback.textContent = `🏁 세션 완료! ${correctCount}/${pool.length} 맞춤`;
              optionsEl.innerHTML = "";
              loading.hidden = true;
              hintBtn.disabled = true;
              galleryStampBtn.hidden = true;
              return;
            }
            render();
          }, correct ? 1400 : 850);
        });
        optionsEl.appendChild(btn);
      });
    };

    galleryStampBtn.addEventListener("click", () => {
      const name = galleryStampBtn.dataset.name || "랜드마크";
      const country = galleryStampBtn.dataset.country || "";
      const items = loadGallery();
      items.unshift({
        title: name.slice(0, 24),
        stamp: "🌍",
        dataUrl: img.src || "",
        at: Date.now(),
        note: country
      });
      saveGallery(items);
      ctx.addScore(25);
      ctx.toast(`🏅 ${name} 도감 스탬프! +25`);
      refreshGalleryStrip({ name, country }, true);
      galleryStampBtn.hidden = true;
    });

    hintBtn.addEventListener("click", () => {
      if (!started || locked || index >= pool.length) return;
      const item = pool[index];
      hintUsed = true;
      hintText.textContent = `초성: ${cho(item.name)}`;
      hintBtn.disabled = true;
      setTimeout(() => { hintBtn.disabled = false; }, 400);
    });

    root.querySelector("#lm-start").addEventListener("click", () => {
      const shuffled = shuffle(bank);
      pool = sessionSize > 0 ? shuffled.slice(0, Math.min(sessionSize, shuffled.length)) : shuffled;
      index = 0;
      correctCount = 0;
      started = true;
      setup.hidden = true;
      play.hidden = false;
      render();
    });
  },

  unmount() {}
};
