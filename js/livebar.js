/* Peak — "session in progress" bar above the bottom nav: current exercise, set, rest timer, overall progress. Tap → back to the session. */
function liveBarHTML() {
  const w = active(); if (!w || UI.view === 'planedit' || UI.sheet === 'next') return '';
  const inSess = UI.view === 'session';
  const ti = liveTarget(w); if (ti < 0 && inSess) return ''; // everything done: nothing to go back to
  const item = w.items[ti < 0 ? w.cur : ti]; const sp = sessionPct(w);
  let ring = '', name = esc(w.name || 'Session'), sub = '';
  if (item) {
    const ex = D.exercises[item.exId];
    const rows = ensureRows(w, item); const row = w.items.indexOf(item) === w.cur ? selectedRow(w, item) : (ensureRows(w, item).find((r) => !r.done) || null);
    const same = rows.filter((r) => r.side === (row ? row.side : null));
    const n = row ? same.indexOf(row) + 1 : 0;
    ring = ringHTML(itemCounts(w, item), CATS[ex.cat], itemDone(w, item));
    name = esc(ex.name);
    sub = itemDone(w, item) ? 'All sets done' : `Set ${n} of ${same.length}${row && row.side ? ' · ' + row.side : ''}`;
  }
  const mins = Math.max(0, Math.floor((Date.now() - (w.start || Date.now())) / 60000));
  return `<button class="livebar${inSess ? ' in-sess' : ''}" data-act="live-go" aria-label="Back to the current exercise">
    ${ring || `<span class="ring"></span>`}
    <span class="lb-txt"><b>${name}</b><small>${sub ? sub + ' · ' : ''}<span id="lb-min">${mins} min</span></small></span>
    <span class="lb-rest" id="lb-rest" ${REST.end ? '' : 'hidden'}><em>REST</em><strong id="lb-rest-t">${REST.end ? fmtClock(Math.max(0, (REST.end - Date.now()) / 1000)) : ''}</strong></span>
    <span class="lb-chev">${svg('chev', 18, 2)}</span>
    <i class="lb-track"><i class="lb-prog" style="width:${sp.pct}%"></i></i>
  </button>`;
}
/* the exercise to go back to: the current one if sets are left, else the next unfinished one */
function liveTarget(w) {
  const n = w.items.length; if (!n) return -1;
  // start from the exercise being worked on (last set ticked), not from the one being looked at
  const wi = w.workK ? w.items.findIndex((it) => it.k === w.workK) : -1; const from = wi >= 0 ? wi : w.cur;
  for (let k = 0; k < n; k++) { const i = (from + k) % n; if (!itemDone(w, w.items[i])) return i; }
  return -1;
}
/* keep the rest time and the minutes live without re-drawing the screen */
setInterval(() => {
  const bar = document.querySelector('.livebar'); if (!bar) return;
  const r = document.getElementById('lb-rest'), t = document.getElementById('lb-rest-t');
  if (r) {
    const left = REST.end ? (REST.end - Date.now()) / 1000 : 0;
    r.hidden = !(left > 0); if (t && left > 0) t.textContent = fmtClock(left);
    bar.classList.toggle('ending', left > 0 && left <= 10);
  }
  const w = active(); const m = document.getElementById('lb-min');
  if (w && m) m.textContent = Math.max(0, Math.floor((Date.now() - (w.start || Date.now())) / 60000)) + ' min';
}, 500);

/* shared gradients for the big progress rings (goals, session summary, timed sets) */
(function addGrads() {
  if (document.getElementById('pk-grads')) return;
  const d = document.createElement('div'); d.id = 'pk-grads'; d.setAttribute('aria-hidden', 'true');
  d.style.cssText = 'position:absolute;width:0;height:0;overflow:hidden';
  d.innerHTML = `<svg width="0" height="0"><defs>
    <linearGradient id="pk-go" x1="1" y1="0.5" x2="0" y2="0.5"><stop offset="0" stop-color="#5EA2FF"/><stop offset="1" stop-color="#4ADE80"/></linearGradient>
    <linearGradient id="pk-met" x1="1" y1="0.5" x2="0" y2="0.5"><stop offset="0" stop-color="#4ADE80"/><stop offset="1" stop-color="#F2C14E"/></linearGradient>
    <linearGradient id="pk-L" x1="1" y1="0.5" x2="0" y2="0.5"><stop offset="0" stop-color="#5EA2FF"/><stop offset="1" stop-color="#7FD7FF"/></linearGradient>
    <linearGradient id="pk-R" x1="1" y1="0.5" x2="0" y2="0.5"><stop offset="0" stop-color="#FF9E4A"/><stop offset="1" stop-color="#FF6B8A"/></linearGradient>
  </defs></svg>`;
  (document.body || document.documentElement).appendChild(d);
})();

/* tap: open the session on the current exercise, scrolled to the set being done */
document.addEventListener('click', (ev) => {
  const b = ev.target.closest('[data-act="live-go"]'); if (!b) return;
  UI.collapsed = false; const w0 = active(); if (w0) { const ti = liveTarget(w0); if (ti >= 0) { if (ti !== w0.cur) { w0.cur = ti; UI.selRow = null; } markWork(w0, w0.items[ti]); save(); } }
  if (UI.view === 'session') render(); else go('session');
  requestAnimationFrame(() => {
    const card = document.querySelector('.card.current'); if (!card) return;
    const row = card.querySelector('.set-row.sel') || card.querySelector('.set-row:not(.done)');
    const head = document.querySelector('.sess-top'); const hh = head ? head.getBoundingClientRect().height : 70;
    let y = window.scrollY + card.getBoundingClientRect().top - hh - 8; // exercise name just under the header…
    if (row) { const rb = window.scrollY + row.getBoundingClientRect().bottom; if (rb - y > window.innerHeight * 0.72) y = rb - window.innerHeight * 0.6; } // …unless the set would be too low
    window.scrollTo(0, Math.max(0, y));
    card.classList.remove('flash'); void card.offsetWidth; card.classList.add('flash');
  });
});

/* in the session itself: the bar shows up once the current exercise is scrolled out of sight */
function liveSessCheck() {
  const bar = document.querySelector('.livebar.in-sess'); if (!bar) return;
  const card = document.querySelector('.card.current'); const head = document.querySelector('.sess-top');
  const hh = head ? head.getBoundingClientRect().bottom : 70;
  let out = false;
  if (card) { const r = card.getBoundingClientRect(); const row = card.querySelector('.set-row.sel') || card; const rr = row.getBoundingClientRect(); out = rr.bottom < hh + 10 || rr.top > window.innerHeight - 90 || r.bottom < hh + 40; }
  bar.classList.add('show'); void out; // always there during the session
  const rest = document.getElementById('rest'); const rv = rest && !rest.hidden && getComputedStyle(rest).display !== 'none';
  bar.style.bottom = rv ? `calc(${Math.round(rest.getBoundingClientRect().height) + 22}px + env(safe-area-inset-bottom))` : '';
}
window.addEventListener('scroll', liveSessCheck, { passive: true });
setInterval(liveSessCheck, 600);
