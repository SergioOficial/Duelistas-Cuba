/* Música ambiental original de Duelistas de Cuba.
   Sintetizada localmente: no descarga canciones ni necesita Internet. */
(() => {
  "use strict";
  const BPM = 82;
  const STEP = 60 / BPM / 2;
  const CHORDS = [
    [60,64,67,71,74], [57,60,64,67], [53,57,60,64,69], [55,59,62,65,69],
    [52,55,59,62], [45,49,52,55], [50,53,57,60,64], [55,59,62,65,69]
  ];
  let context = null, master = null, timer = null, step = 0;
  let started = false, suspendedForBackground = false;

  function note(freq, start, duration, volume, type = "sine", filter = 3200) {
    if (!context || !master) return;
    const osc = context.createOscillator();
    const gain = context.createGain();
    const low = context.createBiquadFilter();
    osc.type = type;
    osc.frequency.setValueAtTime(freq, start);
    low.type = "lowpass";
    low.frequency.setValueAtTime(filter, start);
    gain.gain.setValueAtTime(0.0001, start);
    gain.gain.exponentialRampToValueAtTime(Math.max(0.0002, volume), start + 0.025);
    gain.gain.exponentialRampToValueAtTime(0.0001, start + duration);
    osc.connect(low);
    low.connect(gain);
    gain.connect(master);
    osc.start(start);
    osc.stop(start + duration + 0.04);
  }

  function midi(n) { return 440 * Math.pow(2, (n - 69) / 12); }

  function playStep() {
    if (!context || context.state !== "running") return;
    const now = context.currentTime + 0.035;
    const bar = Math.floor(step / 8) % CHORDS.length;
    const beat = step % 8;
    const chord = CHORDS[bar];
    if (beat === 0 || beat === 4) {
      note(midi(chord[0] - 12), now, STEP * 1.7, 0.12, "triangle", 900);
      note(midi(chord[0] - 24), now, STEP * 0.8, 0.07, "sine", 500);
    }
    if (beat === 0 || beat === 2 || beat === 4 || beat === 6) {
      chord.slice(1, 4).forEach((n, i) => {
        note(midi(n), now + i * 0.009, STEP * 1.65, 0.026, "sine", 2400);
      });
    }
    if (beat === 1 || beat === 5 || (beat === 7 && Math.random() > 0.45)) {
      const melody = [chord[4] || chord[2] + 12, chord[2] + 12, chord[1] + 12, chord[3] + 12];
      const pick = melody[(Math.floor(step / 2) + bar) % melody.length];
      note(midi(pick), now, STEP * 1.25, 0.035, "triangle", 3000);
    }
    step++;
  }

  async function start() {
    if (!started) {
      const Audio = window.AudioContext || window.webkitAudioContext;
      if (!Audio) return;
      context = new Audio();
      master = context.createGain();
      const filter = context.createBiquadFilter();
      filter.type = "lowpass";
      filter.frequency.value = 3200;
      master.gain.value = 0.50;
      master.connect(filter);
      filter.connect(context.destination);
      started = true;
    }
    try {
      await context.resume();
      if (context.state === "running" && timer === null) {
        playStep();
        timer = window.setInterval(playStep, STEP * 1000);
      }
    } catch (_) {}
  }

  function pause() {
    if (timer !== null) window.clearInterval(timer);
    timer = null;
    if (context && context.state === "running") context.suspend().catch(() => {});
  }

  function stop() {
    if (timer !== null) window.clearInterval(timer);
    timer = null;
    if (context) {
      try { master.gain.setTargetAtTime(0.0001, context.currentTime, 0.08); } catch (_) {}
      context.close().catch(() => {});
    }
    context = null;
    master = null;
    started = false;
  }

  const beginOnGesture = () => {
    if (!started) start();
  };
  ["pointerdown", "touchstart", "keydown"].forEach(type => {
    document.addEventListener(type, beginOnGesture, { passive: true });
  });

  document.addEventListener("visibilitychange", () => {
    if (document.hidden) {
      suspendedForBackground = started;
      pause();
    } else if (suspendedForBackground && started) {
      suspendedForBackground = false;
      start();
    }
  });
  window.addEventListener("pagehide", stop);
  window.addEventListener("pageshow", () => {
    if (!document.hidden && suspendedForBackground) start();
  });
})();
