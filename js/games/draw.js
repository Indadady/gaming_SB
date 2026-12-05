window.Games = window.Games || {};

Games.draw = {
  title: "그림그리기",
  emoji: "🎨",

  mount(root, ctx) {
    root.innerHTML = `
      <div class="draw-layout">
        <div class="draw-toolbar panel">
          <div class="palette" id="draw-colors"></div>
          <label>굵기 <input id="brush-size" type="range" min="2" max="48" value="8" /></label>
          <button class="btn ghost" id="tool-pen" type="button">펜</button>
          <button class="btn ghost" id="tool-eraser" type="button">지우개</button>
          <button class="btn hot" id="tool-fill" type="button">배경색</button>
          <button class="btn ghost" id="btn-undo" type="button">↩ 되돌리기</button>
          <button class="btn danger" id="btn-clear" type="button">전체 지우기</button>
          <button class="btn" id="btn-save" type="button">💾 저장</button>
          <button class="btn hot" id="btn-finish" type="button">완성 +점수</button>
        </div>
        <canvas id="draw-canvas" width="1000" height="700"></canvas>
        <p class="blocks-tip">마우스·터치로 자유롭게 그려보세요. 뭐든 OK — 낙서, 캐릭터, 맵, 밈까지!</p>
      </div>
    `;

    const canvas = root.querySelector("#draw-canvas");
    const c = canvas.getContext("2d");
    const colors = ["#111827", "#ef4444", "#f59e0b", "#22c55e", "#3b82f6", "#8b5cf6", "#ec4899", "#ffffff", "#06b6d4", "#a3e635"];
    let color = colors[0];
    let size = 8;
    let tool = "pen";
    let drawing = false;
    let last = null;
    const history = [];

    const colorBox = root.querySelector("#draw-colors");
    colors.forEach((hex, i) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "color-swatch" + (i === 0 ? " active" : "");
      b.style.background = hex;
      b.style.boxShadow = hex === "#ffffff" ? "inset 0 0 0 1px #cbd5e1" : "none";
      b.addEventListener("click", () => {
        color = hex;
        tool = "pen";
        colorBox.querySelectorAll(".color-swatch").forEach((el) => el.classList.remove("active"));
        b.classList.add("active");
      });
      colorBox.appendChild(b);
    });

    const snapshot = () => {
      history.push(canvas.toDataURL());
      if (history.length > 30) history.shift();
    };
    snapshot();

    const pos = (e) => {
      const r = canvas.getBoundingClientRect();
      const src = e.touches ? e.touches[0] : e;
      return {
        x: ((src.clientX - r.left) / r.width) * canvas.width,
        y: ((src.clientY - r.top) / r.height) * canvas.height
      };
    };

    const stroke = (from, to) => {
      c.lineCap = "round";
      c.lineJoin = "round";
      c.lineWidth = size;
      if (tool === "eraser") {
        c.globalCompositeOperation = "destination-out";
        c.strokeStyle = "rgba(0,0,0,1)";
      } else {
        c.globalCompositeOperation = "source-over";
        c.strokeStyle = color;
      }
      c.beginPath();
      c.moveTo(from.x, from.y);
      c.lineTo(to.x, to.y);
      c.stroke();
      c.globalCompositeOperation = "source-over";
    };

    const start = (e) => {
      e.preventDefault();
      drawing = true;
      last = pos(e);
      snapshot();
    };
    const move = (e) => {
      if (!drawing) return;
      e.preventDefault();
      const p = pos(e);
      stroke(last, p);
      last = p;
    };
    const end = () => { drawing = false; last = null; };

    canvas.addEventListener("mousedown", start);
    canvas.addEventListener("mousemove", move);
    window.addEventListener("mouseup", end);
    canvas.addEventListener("touchstart", start, { passive: false });
    canvas.addEventListener("touchmove", move, { passive: false });
    canvas.addEventListener("touchend", end);

    root.querySelector("#brush-size").addEventListener("input", (e) => { size = +e.target.value; });
    root.querySelector("#tool-pen").addEventListener("click", () => { tool = "pen"; });
    root.querySelector("#tool-eraser").addEventListener("click", () => { tool = "eraser"; });
    root.querySelector("#tool-fill").addEventListener("click", () => {
      snapshot();
      c.globalCompositeOperation = "source-over";
      c.fillStyle = color;
      c.fillRect(0, 0, canvas.width, canvas.height);
    });
    root.querySelector("#btn-clear").addEventListener("click", () => {
      snapshot();
      c.clearRect(0, 0, canvas.width, canvas.height);
    });
    root.querySelector("#btn-undo").addEventListener("click", () => {
      if (history.length < 2) return;
      history.pop();
      const img = new Image();
      img.onload = () => {
        c.clearRect(0, 0, canvas.width, canvas.height);
        c.drawImage(img, 0, 0);
      };
      img.src = history[history.length - 1];
    });
    root.querySelector("#btn-save").addEventListener("click", () => {
      const a = document.createElement("a");
      a.download = `gaming_SB_art_${Date.now()}.png`;
      a.href = canvas.toDataURL("image/png");
      a.click();
      ctx.toast("작품 저장 완료!");
    });
    root.querySelector("#btn-finish").addEventListener("click", () => {
      const gained = 50 + Math.floor(Math.random() * 30);
      ctx.addScore(gained);
      ctx.toast(`🎨 멋진 작품! +${gained}점`);
    });

    this._cleanup = () => {
      window.removeEventListener("mouseup", end);
    };
  },

  unmount() {
    if (this._cleanup) this._cleanup();
  }
};
