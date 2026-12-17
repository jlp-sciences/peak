/* Peak — supersets: two exercises linked; tick a set of A1 → straight to A2; tick A2 → rest, back to A1. */
const ssPartner = (w, item) => (item && item.ss ? w.items.find((x) => x !== item && x.ss === item.ss) : null);
/* complete rounds of an exercise: set k is done when every side of set k is done */
function ssRounds(w, item) {
  const rows = ensureRows(w, item); const by = {};
  rows.forEach((r) => { const k = r.side || 'B'; (by[k] = by[k] || []).push(r); });
  const sides = Object.values(by); const n = Math.max(...sides.map((s) => s.length));
  let done = 0; for (let i = 0; i < n; i++) { if (sides.every((s) => !s[i] || s[i].done)) done++; else break; }
  return done;
}
const ssLeft = (w, item) => ensureRows(w, item).some((r) => !r.done);
/* letters A, B, C… in the order the supersets appear */
function ssLabels(w) {
  const out = {}; let n = 0; const seen = {};
  w.items.forEach((it, i) => { if (!it.ss || !ssPartner(w, it)) return; if (!(it.ss in seen)) seen[it.ss] = { L: String.fromCharCode(65 + n++), k: 1 }; out[i] = seen[it.ss].L + seen[it.ss].k++; });
  return out;
}

/* called by toggleRow once a set is ticked; returns true when it took care of what comes next */
function ssAfterTick(w, item, row, goR) {
  const p = ssPartner(w, item); if (!p || goR) return false;
  const ex = D.exercises[item.exId];
  const rx = ssRounds(w, item), rp = ssRounds(w, p);
  if (ssLeft(w, p) && rp < rx) { // the partner has not done this round yet: go, no rest
    w.cur = w.items.indexOf(p); UI.collapsed = false; UI.selRow = (ensureRows(w, p).find((r) => !r.done) || {}).id || null; UI.lastSet = null;
    if (typeof toast === 'function') toast('Superset → ' + D.exercises[p.exId].name);
    if (typeof scrollToCur === 'function') setTimeout(() => scrollToCur(true), 30);
    return true;
  }
  // round complete for both (or the partner is finished): rest, then the first of the pair with sets left
  const pair = [item, p].sort((a, b) => w.items.indexOf(a) - w.items.indexOf(b));
  const todo = pair.filter((x) => ssLeft(w, x)).sort((a, b) => ssRounds(w, a) - ssRounds(w, b) || w.items.indexOf(a) - w.items.indexOf(b));
  if (!todo.length) return false; // both finished: usual "Up next"
  if (ex.rest && D.settings.autoRest !== false) startRest(ex.rest, ex.name, ex.id);
  const t = todo[0]; w.cur = w.items.indexOf(t); UI.selRow = (ensureRows(w, t).find((r) => !r.done) || {}).id || null;
  if (typeof scrollToCur === 'function') setTimeout(() => scrollToCur(true), 30);
  return true;
}

/* plan cues "superset with …": the item and the next one are linked when the session starts */
function ssAutoLink(items) {
  items.forEach((it, i) => {
    const nx = items[i + 1];
    if (nx && !it.ss && !nx.ss && it.presc && /superset with/i.test(it.presc.cue || '')) { const id = 'ss' + Math.random().toString(36).slice(2, 7); it.ss = id; nx.ss = id; }
  });
  return items;
}

/* sheet: link / unlink */
function ssSheetHTML() {
  const w = active(); const item = w && w.items[w.cur]; if (!item) return '';
  const ex = D.exercises[item.exId]; const p = ssPartner(w, item);
  if (p) return `<h2>Superset</h2><p class="muted">${esc(ex.name)} is linked with <b>${esc(D.exercises[p.exId].name)}</b>.</p>
    <button class="btn outline big danger-t" data-act="ss-unlink">Unlink</button>`;
  const i = w.cur; const others = w.items.map((it, k) => [it, k]).filter(([it, k]) => k !== i && !itemDone(w, it));
  const nx = others.find(([, k]) => k === i + 1);
  return `<h2>Superset with…</h2><p class="muted sm">Tick a set of ${esc(ex.name)}, go straight to the other exercise; rest after both.</p>
    ${nx ? `<button class="list-btn" data-act="ss-link" data-i="${nx[1]}"><span><b>${esc(D.exercises[nx[0].exId].name)}</b><small>Next exercise</small></span></button>` : ''}
    ${others.filter(([, k]) => k !== i + 1).map(([it, k]) => `<button class="list-btn" data-act="ss-link" data-i="${k}"><span><b>${esc(D.exercises[it.exId].name)}</b><small>${esc(it.block || '')}${it.ss ? ' · already in a superset' : ''}</small></span></button>`).join('')}
    ${!others.length ? '<p class="muted">No other exercise left to link.</p>' : ''}`;
}

document.addEventListener('click', (ev) => {
  const b = ev.target.closest('[data-act]'); if (!b) return; const w = active(); if (!w) return;
  if (b.dataset.act === 'ss-link') {
    const item = w.items[w.cur]; let other = w.items[Number(b.dataset.i)]; if (!item || !other) return;
    [item, other].forEach((x) => { const q = ssPartner(w, x); if (q) delete q.ss; delete x.ss; });
    // keep the pair next to each other
    const from = w.items.indexOf(other); if (from !== w.cur + 1) { w.items.splice(from, 1); const at = w.items.indexOf(item) + 1; w.items.splice(at, 0, other); other.block = item.block; w.cur = w.items.indexOf(item); }
    const id = 'ss' + uid(); item.ss = id; other.ss = id; UI.sheet = null; save(); render(); toast('Superset linked');
  } else if (b.dataset.act === 'ss-unlink') {
    const item = w.items[w.cur]; const p = ssPartner(w, item); if (p) delete p.ss; delete item.ss; UI.sheet = null; save(); render(); toast('Superset unlinked');
  }
});
const _extraSheetSS = typeof extraSheet === 'function' ? extraSheet : () => '';
extraSheet = function (name) { // eslint-disable-line no-global-assign
  if (name === 'ss') return ssSheetHTML();
  return _extraSheetSS(name);
};
