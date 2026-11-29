/* Peak — delete by swiping left (no more one-tap ×), and Undo after any delete. */

/* ---------- Undo bar ---------- */
const UNDO = { fn: null, tm: null };
function undoToast(msg, fn) {
  let el = document.getElementById('undo');
  if (!el) { el = document.createElement('div'); el.id = 'undo'; el.className = 'undo'; el.setAttribute('role', 'status'); document.body.appendChild(el); }
  UNDO.fn = fn; clearTimeout(UNDO.tm);
  el.innerHTML = `<span>${esc(msg)}</span><button data-act="undo">Undo</button>`; el.hidden = false; el.classList.remove('out');
  UNDO.tm = setTimeout(undoHide, 6000);
}
function undoHide() { const el = document.getElementById('undo'); if (el) el.hidden = true; UNDO.fn = null; }
document.addEventListener('click', (ev) => {
  if (!ev.target.closest('[data-act="undo"]')) return;
  const fn = UNDO.fn; undoHide(); if (fn) { fn(); save(); render(); toast('Restored'); }
});

/* ---------- swipe left to show Delete ---------- */
const SW = { el: null, x0: 0, y0: 0, dx: 0, on: false, horiz: null };
const SW_OPEN = 88;
function swClose(except) { document.querySelectorAll('.swipe.open').forEach((n) => { if (n !== except) { n.classList.remove('open'); const c = n.querySelector('.swipe-c'); if (c) c.style.transform = ''; } }); }
document.addEventListener('pointerdown', (ev) => {
  const el = ev.target.closest('.swipe'); if (!el) { swClose(); return; }
  if (ev.target.closest('.swipe-del')) return;
  swClose(el);
  Object.assign(SW, { el, x0: ev.clientX, y0: ev.clientY, dx: 0, on: true, horiz: null, base: el.classList.contains('open') ? -SW_OPEN : 0 });
}, { passive: true });
document.addEventListener('pointermove', (ev) => {
  if (!SW.on) return;
  const dx = ev.clientX - SW.x0, dy = ev.clientY - SW.y0;
  if (SW.horiz === null && (Math.abs(dx) > 8 || Math.abs(dy) > 8)) SW.horiz = Math.abs(dx) > Math.abs(dy) * 1.3;
  if (!SW.horiz) return;
  SW.dx = Math.min(0, Math.max(-SW_OPEN - 30, SW.base + dx));
  const c = SW.el.querySelector('.swipe-c'); if (c) { c.style.transition = 'none'; c.style.transform = `translateX(${SW.dx}px)`; }
}, { passive: true });
function swEnd() {
  if (!SW.on) return; SW.on = false; if (!SW.horiz) return;
  const c = SW.el.querySelector('.swipe-c'); if (!c) return; c.style.transition = '';
  const open = SW.dx < -SW_OPEN / 2; SW.el.classList.toggle('open', open); c.style.transform = open ? `translateX(${-SW_OPEN}px)` : '';
  SW.justSwiped = Date.now();
}
document.addEventListener('pointerup', swEnd, { passive: true });
document.addEventListener('pointercancel', swEnd, { passive: true });
// a swipe is not a tap: swallow the click that follows it
document.addEventListener('click', (ev) => {
  if (SW.justSwiped && Date.now() - SW.justSwiped < 350 && ev.target.closest('.swipe-c')) { ev.stopPropagation(); ev.preventDefault(); SW.justSwiped = 0; }
}, true);

/* ---------- deletes with Undo ---------- */
function deleteRowUndo(w, item, id) {
  const rows = ensureRows(w, item); const ri = rows.findIndex((x) => x.id === id); if (ri < 0) return;
  const row = rows[ri]; const si = w.sets.findIndex((s) => s.id === id); const set = si >= 0 ? w.sets[si] : null;
  item.rows = rows.filter((x) => x.id !== id); if (set) w.sets.splice(si, 1);
  if (UI.selRow === id) UI.selRow = null; if (UI.lastSet === id) UI.lastSet = null;
  if (typeof recalcPct === 'function' && w.end) recalcPct(w); w.upd = Date.now();
  save(); UI.sheet = null; render();
  undoToast('Set deleted', () => {
    const it = w.items.includes(item) ? item : null; if (!it) return;
    const rs = ensureRows(w, it); rs.splice(Math.min(ri, rs.length), 0, row);
    if (set) w.sets.splice(Math.min(si, w.sets.length), 0, set);
    if (typeof recalcPct === 'function' && w.end) recalcPct(w); w.upd = Date.now();
  });
}
function deleteHistSetUndo(w, id) {
  const si = w.sets.findIndex((s) => s.id === id); if (si < 0) return; const set = w.sets[si];
  const holders = (w.items || []).map((it) => [it, (it.rows || []).findIndex((r) => r.id === id)]).filter(([, k]) => k >= 0).map(([it, k]) => [it, k, it.rows[k]]);
  w.sets.splice(si, 1); holders.forEach(([it]) => { it.rows = it.rows.filter((r) => r.id !== id); });
  if (typeof recalcPct === 'function') recalcPct(w); w.upd = Date.now(); save(); UI.sheet = null; render();
  undoToast('Set deleted', () => {
    w.sets.splice(Math.min(si, w.sets.length), 0, set); holders.forEach(([it, k, r]) => { it.rows = it.rows || []; it.rows.splice(Math.min(k, it.rows.length), 0, r); });
    if (typeof recalcPct === 'function') recalcPct(w); w.upd = Date.now();
  });
}
document.addEventListener('click', (ev) => {
  const b = ev.target.closest('[data-act="sw-del-row"], [data-act="sw-del-hset"]'); if (!b) return;
  if (b.dataset.act === 'sw-del-row') { const w = active(); if (w && w.items[w.cur]) deleteRowUndo(w, w.items[w.cur], b.dataset.id); }
  else { const w = D.workouts.find((x) => x.id === b.dataset.w); if (w) deleteHistSetUndo(w, b.dataset.id); }
});
