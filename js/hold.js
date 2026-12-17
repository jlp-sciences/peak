/* Peak — timed sets: Start → 3 s get ready → hold → (3 s switch side → hold) → set ticked */
const HOLD = { on: false, phase: null, end: 0, len: 0, rowId: null, item: null, iv: null, lastSec: null, t0: 0 };
const PREP = 3, SWITCH = 3;

function tone(freq, len, vol) {
  if (D.settings.sound === false || !audioCtx) return;
  try {
    const v = Math.max(0.0002, ((D.settings.volume != null ? D.settings.volume : 70) / 100) * 0.8 * (vol || 1));
    const o = audioCtx.createOscillator(), g = audioCtx.createGain(); const at = audioCtx.currentTime;
    o.frequency.value = freq; g.gain.setValueAtTime(0.0001, at);
    g.gain.exponentialRampToValueAtTime(v, at + 0.015); g.gain.exponentialRampToValueAtTime(0.0001, at + len);
    o.connect(g); g.connect(audioCtx.destination); o.start(at); o.stop(at + len + 0.02);
  } catch (e) { /* ignore */ }
}
const buzz = (p) => { if (D.settings.vibrate !== false && navigator.vibrate) navigator.vibrate(p); };

/* the button under the time field */
function holdBtn(w, item, ex, row) {
  if (!row || row.done || !['time', 'wt', 'dt'].includes(ex.type) || !(row.t > 0)) return '';
  const rows = ensureRows(w, item); const i = rows.indexOf(row); const nx = rows[i + 1];
  const both = ex.uni && row.side === 'L' && nx && nx.side === 'R' && !nx.done;
  const sp = intervalSpec(item);
  return `<button class="btn primary big hold-go" data-act="hold-start">${svg('play', 18, 2)} Start · ${sp ? sp.n + ' × ' + sp.on + ' s on / ' + sp.off + ' s off' : ex.type === 'dt' ? fmtDur(row.t) : fmtT(row.t)}${both ? ' · L then R' : row.side ? ' · ' + row.side : ''}</button>`;
}

function holdStart() {
  const w = active(); const item = w && w.items[w.cur]; if (!item) return;
  const row = selectedRow(w, item); if (!row || row.done) return;
  unlockAudio(); stopRest(); if (typeof markWork === 'function') markWork(w, item); save(); // rows kept, so a reload finds the same set
  Object.assign(HOLD, { on: true, item, rowId: row.id, lastSec: null, spec: intervalSpec(item), k: 0, tStart: 0 });
  holdPhase('prep', PREP);
  clearInterval(HOLD.iv); HOLD.iv = setInterval(holdTick, 100);
}
const HOLD_KEY = 'peak.hold.v1';
/* "8 × (10 s on / 20 s off)" in the cue → an interval timer */
function intervalSpec(item) {
  const m = /(\d+)\s*[×x]\s*\(\s*(\d+)\s*s\s*on\s*\/\s*(\d+)\s*s\s*off\s*\)/i.exec((item && item.presc && item.presc.cue) || '');
  return m ? { n: +m[1], on: +m[2], off: +m[3] } : null;
}
function holdSave() {
  try {
    const w = active();
    if (HOLD.on && w) localStorage.setItem(HOLD_KEY, JSON.stringify({ wid: w.id, idx: w.items.indexOf(HOLD.item), rowId: HOLD.rowId, phase: HOLD.phase, end: HOLD.end, len: HOLD.len, t0: HOLD.t0, spec: HOLD.spec, k: HOLD.k, tStart: HOLD.tStart, paused: !!HOLD.paused, pausedAt: HOLD.pausedAt || 0 }));
    else localStorage.removeItem(HOLD_KEY);
  } catch (e) { /* ignore */ }
}
/* after a reload: pick the countdown up where it was (transitions that happened meanwhile are caught up by holdTick) */
function restoreHold() {
  try {
    const h = JSON.parse(localStorage.getItem(HOLD_KEY) || 'null'); const w = active();
    if (!h || !w || h.wid !== w.id || !w.items[h.idx]) { localStorage.removeItem(HOLD_KEY); return; }
    Object.assign(HOLD, { on: true, item: w.items[h.idx], rowId: h.rowId, phase: h.phase, end: h.end, len: h.len, t0: h.t0, spec: h.spec || null, k: h.k || 0, tStart: h.tStart || h.t0, paused: !!h.paused, pausedAt: h.pausedAt || 0, lastSec: null });
    const row = holdRow(); if (!row || row.done) { holdStop(true); return; }
    clearInterval(HOLD.iv); HOLD.iv = setInterval(holdTick, 100); holdDraw();
  } catch (e) { /* ignore */ }
}
function holdPhase(phase, sec) {
  HOLD.phase = phase; HOLD.len = sec; HOLD.end = Date.now() + sec * 1000; HOLD.t0 = Date.now(); HOLD.lastSec = null; holdSave();
  if (phase === 'work' || phase === 'on') { tone(1175, 0.35, 1); buzz(150); }
  if (phase === 'off') { tone(523, 0.4, 1); buzz([80, 60, 80]); }
  holdDraw();
}
function holdRow() { const w = active(); return w && HOLD.item && ensureRows(w, HOLD.item).find((r) => r.id === HOLD.rowId); }
function holdTick() {
  if (!HOLD.on || HOLD.paused) return;
  const left = (HOLD.end - Date.now()) / 1000;
  const sec = Math.ceil(left);
  const timed = ['work', 'on', 'off'].includes(HOLD.phase);
  if (!timed && sec !== HOLD.lastSec && sec > 0) tone(784, 0.12, 0.8); // 3 · 2 · 1
  if (timed && sec !== HOLD.lastSec && sec > 0 && sec <= 3) tone(660, 0.08, 0.6);
  HOLD.lastSec = sec;
  if (left <= 0) {
    if (HOLD.phase === 'work') { holdFinish(HOLD.len); return; }
    if (HOLD.phase === 'on') { holdPhase('off', HOLD.spec.off); return; }
    if (HOLD.phase === 'off') { if (HOLD.k >= HOLD.spec.n) { holdFinish((Date.now() - HOLD.tStart) / 1000); return; } HOLD.k += 1; holdPhase('on', HOLD.spec.on); return; }
    if (HOLD.spec) { HOLD.k = 1; HOLD.tStart = Date.now(); holdPhase('on', HOLD.spec.on); return; }
    const row = holdRow(); holdPhase('work', row ? Number(row.t) || 30 : 30); return;
  }
  holdDraw();
}
/* a side is done: tick it, then switch side or close */
function holdFinish(held) {
  const w = active(); const item = HOLD.item; const row = holdRow(); if (!w || !row) { holdStop(true); return; }
  tone(988, 0.25, 1); setTimeout(() => tone(1319, 0.4, 1), 260); buzz([250, 120, 250]);
  row.t = Math.max(1, Math.round(held));
  const rows = ensureRows(w, item); const nx = rows[rows.indexOf(row) + 1];
  const ex = D.exercises[item.exId];
  const goR = ex.uni && row.side === 'L' && nx && nx.side === 'R' && !nx.done;
  toggleRow(w, item, row.id); // ticks the set; the rest timer starts as for any set
  if (goR) { HOLD.rowId = nx.id; holdPhase('switch', SWITCH); return; }
  holdStop(true);
  // bike / rowing: the set stays selected so the distance from the machine can be typed in
  if (ex.type === 'dt' && w.items[w.cur] === item && !(row.d > 0)) { UI.selRow = row.id; render(); toast('Time logged — add the distance'); }
}
function holdStop(quiet) {
  clearInterval(HOLD.iv); HOLD.iv = null; HOLD.on = false; HOLD.phase = null; HOLD.paused = false; holdSave();
  const el = document.getElementById('hold'); if (el) el.remove();
  if (!quiet) render();
}

/* full-screen overlay, drawn outside render() so it survives re-renders */
function holdDraw() {
  let el = document.getElementById('hold');
  if (!el) { el = document.createElement('div'); el.id = 'hold'; el.className = 'hold'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'Timed set'); document.body.appendChild(el); }
  const row = holdRow(); const ex = HOLD.item && D.exercises[HOLD.item.exId];
  const nowT = HOLD.paused ? HOLD.pausedAt : Date.now();
  const left = Math.max(0, (HOLD.end - nowT) / 1000);
  const frac = HOLD.len ? 1 - left / HOLD.len : 0;
  const R = 108, C = 2 * Math.PI * R;
  const label = HOLD.paused ? 'Paused' : HOLD.phase === 'on' ? 'ON' : HOLD.phase === 'off' ? 'Rest' : HOLD.phase === 'prep' ? 'Get ready' : HOLD.phase === 'switch' ? 'Switch side' : ex && ['dt', 'time'].includes(ex.type) && ex.cat !== 'Core' && ex.cat !== 'Mobility' && ex.cat !== 'Legs' ? 'Go' : ex && ex.type === 'dt' ? 'Go' : 'Hold';
  const side = row && row.side ? (row.side === 'L' ? 'Left side' : 'Right side') : '';
  const big = HOLD.phase === 'work' ? fmtClock(Math.ceil(left)) : String(Math.ceil(left) || 1);
  const iv = HOLD.spec && (HOLD.phase === 'on' || HOLD.phase === 'off');
  const col = HOLD.phase === 'on' ? 'url(#pk-go)' : HOLD.phase === 'off' ? 'var(--muted)' : HOLD.phase === 'work' ? (row && row.side === 'R' ? 'url(#pk-R)' : row && row.side === 'L' ? 'url(#pk-L)' : 'url(#pk-go)') : 'var(--muted)';
  el.dataset.phase = HOLD.phase; el.dataset.paused = HOLD.paused ? '1' : '';
  el.innerHTML = `<div class="hold-in">
    <div class="hold-ex">${ex ? esc(ex.name) : ''}</div>
    <div class="hold-ph">${label}${side ? ' · ' + side : ''}</div>
    <svg class="hold-ring" viewBox="0 0 240 240" aria-hidden="true"><circle cx="120" cy="120" r="${R}" fill="none" stroke="var(--line)" stroke-width="10"/>
      <circle cx="120" cy="120" r="${R}" fill="none" stroke="${col}" stroke-width="10" stroke-linecap="round" stroke-dasharray="${(frac * C).toFixed(1)} ${C.toFixed(1)}" transform="rotate(-90 120 120)"/></svg>
    <div class="hold-big ${HOLD.phase === 'work' ? '' : 'count'}">${big}</div>
    <div class="hold-sub">${iv ? `Round ${HOLD.k} of ${HOLD.spec.n} · ${HOLD.spec.on} s on / ${HOLD.spec.off} s off` : HOLD.phase === 'work' ? 'of ' + fmtT(HOLD.len) : HOLD.phase === 'switch' ? 'then ' + fmtT(row ? row.t : 0) : 'then ' + fmtT(row ? row.t : 0)}</div>
    <div class="hold-btns"><button class="btn ${HOLD.paused ? 'primary' : 'outline'} big hold-pause" data-act="hold-pause">${HOLD.paused ? svg('play', 18, 2) + ' Resume' : '❚❚ Pause'}</button>
    <button class="btn outline big hold-stop" data-act="hold-stop">${HOLD.phase === 'work' ? 'Stop · keep ' + fmtT(Math.max(1, Math.round((nowT - HOLD.t0) / 1000))) : iv ? 'Stop · keep ' + fmtT(Math.max(1, Math.round((nowT - HOLD.tStart) / 1000))) : 'Cancel'}</button></div>
  </div>`;
}

document.addEventListener('click', (ev) => {
  const b = ev.target.closest('[data-act]'); if (!b) return;
  if (b.dataset.act === 'hold-start') holdStart();
  else if (b.dataset.act === 'hold-pause') {
    if (!HOLD.paused) { HOLD.paused = true; HOLD.pausedAt = Date.now(); }
    else { const gap = Date.now() - HOLD.pausedAt; HOLD.end += gap; HOLD.t0 += gap; if (HOLD.tStart) HOLD.tStart += gap; HOLD.paused = false; HOLD.lastSec = null; }
    holdSave(); holdDraw();
  }
  else if (b.dataset.act === 'hold-stop') {
    if (HOLD.paused) { const gap = Date.now() - HOLD.pausedAt; HOLD.end += gap; HOLD.t0 += gap; if (HOLD.tStart) HOLD.tStart += gap; HOLD.paused = false; }
    if (HOLD.phase === 'work') holdFinish((Date.now() - HOLD.t0) / 1000);
    else if (HOLD.phase === 'on' || HOLD.phase === 'off') holdFinish((Date.now() - HOLD.tStart) / 1000);
    else holdStop();
  }
});
document.addEventListener('visibilitychange', () => { if (HOLD.on && document.visibilityState === 'visible') holdTick(); });
