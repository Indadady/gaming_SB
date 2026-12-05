/**
 * Royalty-free procedural EDM BGM (Alan Walker–style energy).
 * No external copyrighted tracks — generated in-browser via Web Audio API.
 */
window.SB_BGM = (() => {
  let ctx = null;
  let master = null;
  let playing = false;
  let timer = null;
  let step = 0;
  let track = 0;

  const tracks = [
    { title: "Faded Night Pulse", bpm: 128, root: 45 },
    { title: "Spectre Run", bpm: 132, root: 48 },
    { title: "Alone Neon", bpm: 126, root: 43 },
    { title: "Darkside Drop", bpm: 134, root: 41 }
  ];

  const ensure = () => {
    if (ctx) return;
    const AC = window.AudioContext || window.webkitAudioContext;
    ctx = new AC();
    master = ctx.createGain();
    master.gain.value = 0.22;
    const lim = ctx.createDynamicsCompressor();
    lim.threshold.value = -18;
    lim.knee.value = 18;
    lim.ratio.value = 8;
    lim.attack.value = 0.003;
    lim.release.value = 0.25;
    master.connect(lim);
    lim.connect(ctx.destination);
  };

  const tone = (freq, type, t0, dur, gain = 0.1, detune = 0) => {
    const o = ctx.createOscillator();
    const g = ctx.createGain();
    o.type = type;
    o.frequency.value = freq;
    o.detune.value = detune;
    g.gain.setValueAtTime(0.0001, t0);
    g.gain.exponentialRampToValueAtTime(gain, t0 + 0.02);
    g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
    o.connect(g);
    g.connect(master);
    o.start(t0);
    o.stop(t0 + dur + 0.02);
  };

  const noiseHit = (t0, dur, gain = 0.08) => {
    const len = Math.floor(ctx.sampleRate * dur);
    const buf = ctx.createBuffer(1, len, ctx.sampleRate);
    const data = buf.getChannelData(0);
    for (let i = 0; i < len; i++) data[i] = (Math.random() * 2 - 1) * (1 - i / len);
    const src = ctx.createBufferSource();
    const g = ctx.createGain();
    const f = ctx.createBiquadFilter();
    f.type = "highpass";
    f.frequency.value = 1800;
    src.buffer = buf;
    g.gain.value = gain;
    src.connect(f);
    f.connect(g);
    g.connect(master);
    src.start(t0);
  };

  const kick = (t0) => {
    const o = ctx.createOscillator();
    const g = ctx.createGain();
    o.type = "sine";
    o.frequency.setValueAtTime(140, t0);
    o.frequency.exponentialRampToValueAtTime(45, t0 + 0.18);
    g.gain.setValueAtTime(0.55, t0);
    g.gain.exponentialRampToValueAtTime(0.0001, t0 + 0.28);
    o.connect(g);
    g.connect(master);
    o.start(t0);
    o.stop(t0 + 0.3);
  };

  const scheduleBar = () => {
    if (!playing || !ctx) return;
    const meta = tracks[track % tracks.length];
    const beat = 60 / meta.bpm;
    const t0 = ctx.currentTime + 0.05;
    const scale = [0, 3, 7, 10, 12, 15, 19, 22]; // minor-ish AW vibe

    for (let i = 0; i < 8; i++) {
      const t = t0 + i * (beat / 2);
      if (i % 2 === 0) kick(t);
      if (i === 2 || i === 6) noiseHit(t, 0.12, 0.1);
      if (i % 2 === 1) {
        const n = scale[(step + i) % scale.length];
        const f = 110 * Math.pow(2, (meta.root + n - 45) / 12);
        tone(f, "sawtooth", t, 0.18, 0.045, -8);
        tone(f * 2, "square", t, 0.14, 0.02, 8);
      }
      // arp sparkles
      if (i === 1 || i === 5) {
        const n = scale[(step * 2 + i) % scale.length];
        const f = 220 * Math.pow(2, (meta.root + n - 45) / 12);
        tone(f, "triangle", t, 0.25, 0.035);
      }
    }

    // pad swell every 2 bars
    if (step % 4 === 0) {
      const base = 55 * Math.pow(2, (meta.root - 45) / 12);
      tone(base, "sawtooth", t0, beat * 3.5, 0.03, -12);
      tone(base * 1.5, "sawtooth", t0, beat * 3.5, 0.02, 12);
    }

    step += 1;
    timer = setTimeout(scheduleBar, beat * 4 * 1000);
  };

  return {
    list: tracks,
    current() {
      return tracks[track % tracks.length];
    },
    async start() {
      ensure();
      if (ctx.state === "suspended") await ctx.resume();
      if (playing) return this.current();
      playing = true;
      step = 0;
      scheduleBar();
      return this.current();
    },
    stop() {
      playing = false;
      clearTimeout(timer);
      timer = null;
    },
    next() {
      track = (track + 1) % tracks.length;
      step = 0;
      return this.current();
    },
    setTrack(i) {
      track = i % tracks.length;
      step = 0;
    },
    getTrackIndex() {
      return track % tracks.length;
    },
    isPlaying() {
      return playing;
    }
  };
})();
