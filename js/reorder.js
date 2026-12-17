/* Peak — edit mode of a session: drag ≡ to move an exercise (a superset moves as a pair) */
const DRG = { on: false, i: -1, el: null, y0: 0, rows: [], target: -1 };
document.addEventListener('pointerdown', (ev) => {
  const h = ev.target.closest && ev.target.closest('.drag-h'); if (!h || !UI.selMode) return;
  ev.preventDefault();
  const i = Number(h.dataset.drag); const el = h.closest('.ex-wrap');
  const rows = [...document.querySelectorAll('.sess-acc .ex-wrap')].map((r) => ({ i: Number(r.dataset.i), el: r, mid: r.getBoundingClientRect().top + r.offsetHeight / 2 }));
  Object.assign(DRG, { on: true, i, el, y0: ev.clientY, rows, target: i });
  el.classList.add('dragging'); try { h.setPointerCapture(ev.pointerId); } catch (e) { /* ignore */ }
  try { if (navigator.vibrate) navigator.vibrate(10); } catch (e) { /* ignore */ }
});
document.addEventListener('pointermove', (ev) => {
  if (!DRG.on) return; ev.preventDefault();
  const dy = ev.clientY - DRG.y0; DRG.el.style.transform = `translateY(${dy}px)`;
  const y = DRG.rows.find((r) => r.i === DRG.i).mid + dy;
  // where would it land: before the first row whose middle is below the dragged row's middle
  let t = DRG.rows.length; for (let k = 0; k < DRG.rows.length; k++) if (y < DRG.rows[k].mid) { t = k; break; }
  DRG.target = t;
  const from = DRG.rows.findIndex((r) => r.i === DRG.i); const h = DRG.el.offsetHeight + 8;
  DRG.rows.forEach((r, k) => { if (r.i === DRG.i) return; let sh = 0; if (k > from && k < t) sh = -h; if (k < from && k >= t) sh = h; r.el.style.transform = sh ? `translateY(${sh}px)` : ''; });
  // scroll near the edges
  if (ev.clientY < 110) window.scrollBy(0, -8); else if (ev.clientY > window.innerHeight - 140) window.scrollBy(0, 8);
}, { passive: false });
function dragEnd() {
  if (!DRG.on) return; DRG.on = false;
  document.querySelectorAll('.sess-acc .ex-wrap').forEach((r) => { r.style.transform = ''; r.classList.remove('dragging'); });
  const w = active(); if (!w) return;
  // in edit mode every exercise is a row, in list order: DRG.target is an insertion point 0…n in w.items
  const moving = w.items[DRG.i]; const partner = typeof ssPartner === 'function' ? ssPartner(w, moving) : null;
  const group = [moving].concat(partner ? [partner] : []).sort((a, b) => w.items.indexOf(a) - w.items.indexOf(b));
  let before = w.items.slice(0, DRG.target).filter((x) => !group.includes(x)).length;
  const rest = w.items.filter((x) => !group.includes(x));
  // never drop between the two exercises of another superset: go after the pair
  if (before > 0 && before < rest.length && rest[before - 1].ss && rest[before - 1].ss === rest[before].ss) before += 1;
  const oldAt = w.items.indexOf(group[0]); const oldBefore = w.items.slice(0, oldAt).filter((x) => !group.includes(x)).length;
  if (before === oldBefore) { render(); return; }
  const cur = w.items[w.cur]; const picked = UI.selItems.map((k) => w.items[k]);
  rest.splice(before, 0, ...group);
  // it takes the block of the exercise it now follows (or the next one at the very top)
  const nb = rest[before - 1] || rest[before + group.length];
  if (nb) group.forEach((g) => { g.block = nb.block; });
  w.items = rest; w.cur = Math.max(0, w.items.indexOf(cur)); UI.selItems = picked.map((x) => w.items.indexOf(x)).filter((k) => k >= 0);
  w.upd = Date.now(); save(); render();
}
document.addEventListener('pointerup', dragEnd);
document.addEventListener('pointercancel', dragEnd);
