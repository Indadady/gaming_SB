window.Games = window.Games || {};

Games.blocks = {
  title: "블록 건축",
  emoji: "🧱",

  mount(root, ctx) {
    const palette = ["#ef4444", "#f59e0b", "#22c55e", "#3b82f6", "#a855f7", "#f8fafc", "#78716c", "#0ea5e9", "#f97316", "#14532d"];
    let color = palette[0];
    let erase = false;
    let placed = 0;

    root.innerHTML = `
      <div class="blocks-layout">
        <div class="blocks-bar panel">
          <div class="palette" id="block-palette"></div>
          <div style="display:flex;gap:8px;flex-wrap:wrap;">
            <button class="btn ghost" id="block-paint" type="button">블록</button>
            <button class="btn ghost" id="block-erase" type="button">제거</button>
            <button class="btn danger" id="block-clear" type="button">리셋</button>
            <button class="btn hot" id="block-score" type="button">건축 완료</button>
          </div>
        </div>
        <canvas id="blocks-canvas" width="980" height="560"></canvas>
        <p class="blocks-tip">클릭/드래그로 블록을 쌓아 건물·캐릭터·무엇이든 만들어보세요. 지은 블록 수에 따라 점수!</p>
      </div>
    `;

    const canvas = root.querySelector("#blocks-canvas");
    const c = canvas.getContext("2d");
    const CELL = 28;
    const cols = Math.floor(canvas.width / CELL);
    const rows = Math.floor(canvas.height / CELL);
    const grid = Array.from({ length: rows }, () => Array(cols).fill(null));

    const pal = root.querySelector("#block-palette");
    palette.forEach((hex, i) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "block-swatch" + (i === 0 ? " active" : "");
      b.style.background = hex;
      b.addEventListener("click", () => {
        color = hex;
        erase = false;
        pal.querySelectorAll(".block-swatch").forEach((el) => el.classList.remove("active"));
        b.classList.add("active");
      });
      pal.appendChild(b);
    });

    const drawGrid = () => {
      c.clearRect(0, 0, canvas.width, canvas.height);
      for (let y = 0; y < rows; y++) {
        for (let x = 0; x < cols; x++) {
          const v = grid[y][x];
          if (!v) continue;
          const px = x * CELL;
          const py = y * CELL;
          c.fillStyle = v;
          c.fillRect(px + 1, py + 1, CELL - 2, CELL - 2);
          c.fillStyle = "rgba(255,255,255,0.22)";
          c.fillRect(px + 1, py + 1, CELL - 2, 6);
          c.fillStyle = "rgba(0,0,0,0.18)";
          c.fillRect(px + 1, py + CELL - 7, CELL - 2, 5);
        }
      }
    };

    const cellFromEvent = (e) => {
      const r = canvas.getBoundingClientRect();
      const src = e.touches ? e.touches[0] : e;
      const x = Math.floor(((src.clientX - r.left) / r.width) * cols);
      const y = Math.floor(((src.clientY - r.top) / r.height) * rows);
      return { x: Math.max(0, Math.min(cols - 1, x)), y: Math.max(0, Math.min(rows - 1, y)) };
    };

    let painting = false;
    const paintAt = (e) => {
      const { x, y } = cellFromEvent(e);
      if (erase) {
        if (grid[y][x]) {
          grid[y][x] = null;
          placed = Math.max(0, placed - 1);
        }
      } else if (!grid[y][x]) {
        grid[y][x] = color;
        placed += 1;
      } else {
        grid[y][x] = color;
      }
      drawGrid();
    };

    const start = (e) => { e.preventDefault(); painting = true; paintAt(e); };
    const move = (e) => { if (!painting) return; e.preventDefault(); paintAt(e); };
    const end = () => { painting = false; };

    canvas.addEventListener("mousedown", start);
    canvas.addEventListener("mousemove", move);
    window.addEventListener("mouseup", end);
    canvas.addEventListener("touchstart", start, { passive: false });
    canvas.addEventListener("touchmove", move, { passive: false });
    canvas.addEventListener("touchend", end);

    root.querySelector("#block-paint").addEventListener("click", () => { erase = false; });
    root.querySelector("#block-erase").addEventListener("click", () => { erase = true; });
    root.querySelector("#block-clear").addEventListener("click", () => {
      for (let y = 0; y < rows; y++) grid[y].fill(null);
      placed = 0;
      drawGrid();
    });
    root.querySelector("#block-score").addEventListener("click", () => {
      const gained = Math.min(200, 20 + placed * 2);
      ctx.addScore(gained);
      ctx.toast(`🧱 건축 완료! 블록 ${placed}개 · +${gained}점`);
    });

    drawGrid();
    this._cleanup = () => window.removeEventListener("mouseup", end);
  },

  unmount() {
    if (this._cleanup) this._cleanup();
  }
};
