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
    const imgCache = new Map();
    let pool = [];
    let index = 0;
    let streak = 0;
    let locked = false;
    let hintUsed = false;
    let started = false;
    let imgReq = 0;

    const cho = (str) => {
      const CHO = ["ㄱ","ㄲ","ㄴ","ㄷ","ㄸ","ㄹ","ㅁ","ㅂ","ㅃ","ㅅ","ㅆ","ㅇ","ㅈ","ㅉ","ㅊ","ㅋ","ㅌ","ㅍ","ㅎ"];
      return String(str || "").split("").map((ch) => {
        const code = ch.charCodeAt(0);
        if (code < 0xac00 || code > 0xd7a3) return /[A-Za-z0-9]/.test(ch) ? ch : (ch === " " ? " " : "");
        return CHO[Math.floor((code - 0xac00) / 588)] || "";
      }).join("");
    };

    const shuffle = (arr) => [...arr].sort(() => Math.random() - 0.5);

    const isLatin = (s) => /[A-Za-z]/.test(s || "");
    const wikiCandidates = (item) => {
      const out = [];
      const push = (title, lang) => {
        const t = String(title || "").trim();
        if (!t) return;
        out.push({ lang, title: t });
      };
      if (item.wiki) push(item.wiki, item.wikiLang || "en");
      // 한글 이름 → 한국어 위키
      if (/[가-힣]/.test(item.name)) push(item.name, "ko");
      // 영문 별칭 → 영어 위키
      (item.aliases || []).forEach((a) => {
        if (isLatin(a) && a.length >= 2) push(a, "en");
      });
      // 그룹 영문 약어 등
      if (isLatin(item.name)) push(item.name, "en");
      // dedupe
      const seen = new Set();
      return out.filter((x) => {
        const k = `${x.lang}:${x.title.toLowerCase()}`;
        if (seen.has(k)) return false;
        seen.add(k);
        return true;
      });
    };

    const fetchWikiThumb = async (lang, title) => {
      const url = `https://${lang}.wikipedia.org/api/rest_v1/page/summary/${encodeURIComponent(title)}`;
      const res = await fetch(url, { headers: { Accept: "application/json" } });
      if (!res.ok) return "";
      const data = await res.json();
      const src = data?.thumbnail?.source || data?.originalimage?.source || "";
      if (!src) return "";
      // wsrv proxy for stable CORS/resize
      return `https://wsrv.nl/?url=${encodeURIComponent(src)}&w=900&h=560&fit=cover&output=jpg`;
    };

    const resolveImage = async (item) => {
      const key = item.name;
      if (imgCache.has(key)) return imgCache.get(key);
      if (item.image) {
        imgCache.set(key, item.image);
        return item.image;
      }
      const candidates = wikiCandidates(item);
      for (const c of candidates.slice(0, 4)) {
        try {
          const src = await fetchWikiThumb(c.lang, c.title);
          if (src) {
            imgCache.set(key, src);
            return src;
          }
        } catch (_) {}
      }
      imgCache.set(key, "");
      return "";
    };

    root.innerHTML = `
      <div class="celeb-layout">
        <div class="quiz-setup" id="celeb-setup">
          <h3>유명인 타자 준비</h3>
          <p>한국·세계 유명인 DB <strong>${bank.length}</strong>명 중<br>랜덤 <strong>${SESSION}</strong>명이 나옵니다.<br>사진+힌트를 보고 이름을 타자로 입력해요!</p>
          <button type="button" class="btn-primary" id="celeb-start">100문제 시작!</button>
        </div>
        <div id="celeb-play" hidden>
          <div class="celeb-meta">
            <span class="badge" id="celeb-diff">쉬움</span>
            <span>문제 <strong id="celeb-qnum">1</strong> / <span id="celeb-total">${SESSION}</span></span>
            <span class="streak">🔥 연속 <span id="celeb-streak">0</span></span>
          </div>
          <div class="celeb-photo-wrap" id="celeb-photo-wrap">
            <div id="celeb-loading" class="lm-loading">사진 불러오는 중...</div>
            <img id="celeb-img" alt="유명인 힌트 사진" referrerpolicy="no-referrer" decoding="async" hidden />
            <div class="celeb-photo-fallback" id="celeb-fallback" hidden>📷</div>
            <div class="celeb-photo-fog" id="celeb-fog"></div>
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
          <p class="blocks-tip" id="celeb-feedback">사진과 힌트를 보고 유명인 이름을 맞춰보세요! (힌트 쓰면 점수 ↓)</p>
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
    const img = root.querySelector("#celeb-img");
    const loading = root.querySelector("#celeb-loading");
    const fallback = root.querySelector("#celeb-fallback");
    const fog = root.querySelector("#celeb-fog");

    const normalize = (s) => s.toLowerCase().replace(/\s+/g, "").replace(/[._-]/g, "");

    const setBlur = (diff, revealed) => {
      img.classList.remove("blur-easy", "blur-mid", "blur-hard", "blur-off");
      if (revealed) {
        img.classList.add("blur-off");
        fog.style.opacity = "0.15";
        return;
      }
      if (diff === "hard") {
        img.classList.add("blur-hard");
        fog.style.opacity = "0.45";
      } else if (diff === "medium") {
        img.classList.add("blur-mid");
        fog.style.opacity = "0.3";
      } else {
        img.classList.add("blur-easy");
        fog.style.opacity = "0.2";
      }
    };

    const showImage = async (item, revealed = false) => {
      const req = ++imgReq;
      loading.hidden = false;
      loading.textContent = "사진 불러오는 중...";
      img.hidden = true;
      fallback.hidden = true;
      setBlur(item.difficulty, revealed);

      const src = await resolveImage(item);
      if (req !== imgReq) return;

      if (!src) {
        loading.hidden = true;
        fallback.hidden = false;
        fallback.textContent = item.emoji || "📷";
        return;
      }

      const onOk = () => {
        if (req !== imgReq) return;
        loading.hidden = true;
        img.hidden = false;
        fallback.hidden = true;
      };
      const onFail = () => {
        if (req !== imgReq) return;
        loading.hidden = true;
        img.hidden = true;
        fallback.hidden = false;
      };
      img.onload = onOk;
      img.onerror = onFail;
      img.alt = "유명인 힌트 사진";
      img.removeAttribute("src");
      img.src = src;
      if (img.complete && img.naturalWidth > 0) onOk();
    };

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
      feedback.textContent = "사진과 힌트를 보고 유명인 이름을 맞춰보세요! (힌트 쓰면 점수 ↓)";
      showImage(item, false);
      // prefetch next
      if (index + 1 < pool.length) resolveImage(pool[index + 1]);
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

    const revealThenNext = (delay) => {
      const item = pool[index];
      setBlur(item.difficulty, true);
      setTimeout(next, delay);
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
        revealThenNext(850);
      } else {
        streak = 0;
        streakEl.textContent = "0";
        feedback.textContent = `아쉽! 정답은 「${item.name}」`;
        revealThenNext(1200);
      }
    };

    letterHintBtn.addEventListener("click", () => {
      if (!started || locked || index >= pool.length) return;
      const item = pool[index];
      hintUsed = true;
      const first = String(item.name || "").trim().charAt(0);
      hintExtra.textContent = `첫글자 ${first} · 초성 ${cho(item.name)}`;
      // 도전 난이도는 힌트 시 흐림도 조금 완화
      if (item.difficulty === "hard") {
        img.classList.remove("blur-hard");
        img.classList.add("blur-mid");
        fog.style.opacity = "0.3";
      }
    });

    root.querySelector("#celeb-submit").addEventListener("click", check);
    root.querySelector("#celeb-skip").addEventListener("click", () => {
      if (!started || locked || index >= pool.length) return;
      streak = 0;
      streakEl.textContent = "0";
      feedback.textContent = `넘어가기 · 정답은 「${pool[index].name}」`;
      locked = true;
      revealThenNext(900);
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
