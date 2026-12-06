/**
 * Tourmaker Analytics — GA4(G-JLH9GD9SVR) + 실시간 방문자 + 관리자 조회 패널
 * 수집은 index.html gtag에 이미 연결됨. 이 모듈은 조회(카운터·요약·GA4 바로가기)용.
 */
window.SB_ANALYTICS = (() => {
  const SLUG = "gaming-sb";
  const GA_ID = "G-JLH9GD9SVR";
  const GA_HOME = "https://analytics.google.com/analytics/web/";
  const PLAY_KEY = "gaming_SB_play_stats_v1";
  const HIT_KEY = "tm_hit_" + SLUG;
  const CACHE_KEY = "tm_cnt_" + SLUG;

  const GAME_LABELS = {
    draw: "그림그리기",
    celebrity: "유명인 타자",
    blocks: "블록 건축",
    landmark: "랜드마크 추리",
    aibattle: "AI 제시어 배틀",
    flagquiz: "국기·수도 퀴즈",
    rankbattle: "랭킹 배틀"
  };

  const loadPlay = () => {
    try { return JSON.parse(localStorage.getItem(PLAY_KEY) || "{}"); }
    catch (_) { return {}; }
  };
  const savePlay = (obj) => localStorage.setItem(PLAY_KEY, JSON.stringify(obj));

  const bumpPlay = (gameId) => {
    const stats = loadPlay();
    stats[gameId] = Number(stats[gameId] || 0) + 1;
    stats._total = Number(stats._total || 0) + 1;
    stats._updatedAt = Date.now();
    savePlay(stats);
    renderPlayStats();
    return stats;
  };

  const fetchViews = async () => {
    const alreadyHit = sessionStorage.getItem(HIT_KEY);
    let count = null;
    try {
      const mode = alreadyHit ? "get" : "hit";
      const res = await fetch(`https://abacus.jasoncameron.dev/${mode}/tourmaker.kr/${SLUG}`);
      if (res.ok) {
        const data = await res.json();
        if (typeof data.value === "number") {
          count = data.value;
          sessionStorage.setItem(HIT_KEY, "1");
        }
      }
    } catch (_) {}
    if (count === null) {
      try {
        const res2 = await fetch(`https://tally.yuki.sh/hits/tourmaker/${SLUG}.json${alreadyHit ? "?mode=read" : ""}`);
        if (res2.ok) {
          const data2 = await res2.json();
          if (typeof data2.visit === "number") {
            count = data2.visit;
            sessionStorage.setItem(HIT_KEY, "1");
          }
        }
      } catch (_) {}
    }
    if (count !== null && count > 0) localStorage.setItem(CACHE_KEY, String(count));
    else count = parseInt(localStorage.getItem(CACHE_KEY) || "1", 10) || 1;
    return count;
  };

  const renderViews = (n) => {
    document.querySelectorAll(".tm-view-count-val").forEach((el) => {
      el.textContent = Number(n).toLocaleString();
    });
  };

  const renderPlayStats = () => {
    const box = document.getElementById("tm-analytics-plays");
    if (!box) return;
    const stats = loadPlay();
    const rows = Object.keys(GAME_LABELS).map((id) => {
      const n = Number(stats[id] || 0);
      return `<li><span>${GAME_LABELS[id]}</span><strong>${n.toLocaleString()}회</strong></li>`;
    }).join("");
    box.innerHTML = `
      <ul class="tm-analytics-list">${rows}</ul>
      <p class="tm-analytics-note">이 기기에서 연 게임 횟수 · 합계 <strong>${Number(stats._total || 0).toLocaleString()}</strong>회</p>
    `;
  };

  const openPanel = () => {
    const modal = document.getElementById("tm-analytics-modal");
    if (!modal) return;
    modal.hidden = false;
    renderPlayStats();
    fetchViews().then(renderViews);
    try {
      if (typeof gtag === "function") {
        gtag("event", "tm_analytics_open", {
          event_category: "admin",
          event_label: "gaming_SB"
        });
      }
    } catch (_) {}
  };

  const closePanel = () => {
    const modal = document.getElementById("tm-analytics-modal");
    if (modal) modal.hidden = true;
  };

  const init = async () => {
    // 공개 방문자 수
    const n = await fetchViews();
    renderViews(n);
    renderPlayStats();

    // 브랜드 7연타 또는 ?analytics=1 로 관리자 패널
    let taps = 0;
    let tapTimer = null;
    document.querySelectorAll("[data-tm-analytics-open]").forEach((el) => {
      el.addEventListener("click", (e) => {
        // 링크 기본 동작은 유지하되, 연타로 패널 오픈
        taps += 1;
        clearTimeout(tapTimer);
        tapTimer = setTimeout(() => { taps = 0; }, 1400);
        if (taps >= 5) {
          e.preventDefault();
          taps = 0;
          openPanel();
        }
      });
    });

    document.getElementById("btn-tm-analytics")?.addEventListener("click", openPanel);
    document.getElementById("tm-analytics-close")?.addEventListener("click", closePanel);
    document.getElementById("tm-analytics-backdrop")?.addEventListener("click", closePanel);
    document.getElementById("tm-analytics-ga")?.addEventListener("click", () => {
      window.open(GA_HOME, "_blank", "noopener,noreferrer");
      try {
        if (typeof gtag === "function") {
          gtag("event", "tm_analytics_ga_open", { event_category: "admin", event_label: GA_ID });
        }
      } catch (_) {}
    });

    const params = new URLSearchParams(location.search);
    if (params.get("analytics") === "1" || params.get("tm_analytics") === "1") {
      openPanel();
    }
  };

  return {
    GA_ID,
    SLUG,
    bumpPlay,
    openPanel,
    closePanel,
    init,
    fetchViews
  };
})();
