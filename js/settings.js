/* Peak — Settings & data: appearance, sound, training options, data, about */
const THEMES = [
  ['midnight', 'Midnight', ['#0E1014', '#1B2A44']],
  ['ocean', 'Ocean', ['#0A111D', '#2A6FB8']],
  ['ember', 'Ember', ['#130D0E', '#C9542E']],
  ['forest', 'Forest', ['#0B1310', '#2E9E6A']],
  ['aurora', 'Aurora', ['#0E0D18', '#7A55E0']],
];
const SET_DEFAULTS = { theme: 'midnight', mode: 'dark', volume: 70, beepStyle: 'triple', autoRest: true, awake: true, autoNext: true, dbm: 'total' };
const setv = (k) => (typeof D !== 'undefined' && D && D.settings && D.settings[k] != null ? D.settings[k] : SET_DEFAULTS[k]);

/* ---------- appearance ---------- */
const darkQuery = window.matchMedia ? window.matchMedia('(prefers-color-scheme: light)') : null;
function applyTheme() {
  const el = document.documentElement; const mode = setv('mode');
  const light = mode === 'light' || (mode === 'auto' && darkQuery && darkQuery.matches);
  el.dataset.theme = setv('theme'); el.dataset.mode = light ? 'light' : 'dark';
  const m = document.querySelector('meta[name="theme-color"]');
  if (m) m.setAttribute('content', getComputedStyle(el).getPropertyValue('--bg').trim() || '#0E1014');
}
if (darkQuery && darkQuery.addEventListener) darkQuery.addEventListener('change', () => { if (setv('mode') === 'auto') applyTheme(); });

/* ---------- sound ---------- */
function beep() {
  if (!D.settings.sound || !audioCtx) return;
  const vol = Math.max(0.0002, (setv('volume') / 100) * 0.8);
  const pattern = { single: [[0, 0.35]], triple: [[0, 0.18], [0.25, 0.18], [0.5, 0.18]], rising: [[0, 0.16, 660], [0.22, 0.16, 880], [0.44, 0.3, 1100]] }[setv('beepStyle')] || [[0, 0.18]];
  try {
    pattern.forEach(([t, len, f]) => {
      const o = audioCtx.createOscillator(), g = audioCtx.createGain(); const at = audioCtx.currentTime + t;
      o.frequency.value = f || 880; g.gain.setValueAtTime(0.0001, at);
      g.gain.exponentialRampToValueAtTime(vol, at + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, at + len);
      o.connect(g); g.connect(audioCtx.destination); o.start(at); o.stop(at + len + 0.02);
    });
  } catch (e) { /* ignore */ }
}

/* ---------- the sheet ---------- */
function settingsHTML() {
  const seg = (key, opts) => `<div class="seg-ctl">${opts.map(([v, l]) => `<button class="${setv(key) === v ? 'on' : ''}" aria-pressed="${setv(key) === v}" data-act="setv" data-k="${key}" data-v="${v}">${l}</button>`).join('')}</div>`;
  const tog = (key, title, sub) => `<label class="toggle"><span><b>${title}</b>${sub ? `<small>${sub}</small>` : ''}</span><input type="checkbox" data-set="${key}" ${setv(key) ? 'checked' : ''}></label>`;
  const last = D.settings.lastExport ? 'Last backup ' + longDate(D.settings.lastExport) : 'No backup yet';
  return `<h2>Settings & data</h2>
    ${typeof avatarHTML === 'function' ? `<button class="list-btn acct-row" data-act="go" data-v="account">${avatarHTML(36)}<span><b>Account</b><small>${D.sync && D.sync.profile ? esc(D.sync.profile.email) : 'Sign in with Google'}</small></span></button>` : ''}
    <button class="list-btn" data-act="pv-go"><span><b>Training plan</b><small>See every session, week by week · edit</small></span>${svg('chev', 18, 2)}</button>
    ${typeof routinesView === 'function' ? `<button class="list-btn" data-act="go" data-v="routines"><span><b>Routines</b><small>Change the routines for good</small></span>${svg('chev', 18, 2)}</button>` : ''}

    <div class="set-h">Appearance</div>
    <div class="theme-row">${THEMES.map(([id, name, [a, b]]) => `<button class="theme-dot ${setv('theme') === id ? 'on' : ''}" data-act="setv" data-k="theme" data-v="${id}" aria-pressed="${setv('theme') === id}"><i style="background:linear-gradient(160deg, ${b} 0%, ${a} 70%)"></i><span>${name}</span></button>`).join('')}</div>
    ${seg('mode', [['dark', 'Dark'], ['light', 'Light'], ['auto', 'Auto']])}
    <p class="muted sm">Auto follows your phone.</p>

    <div class="set-h">Sound & haptics</div>
    ${tog('sound', 'Sound at end of rest')}
    <div class="toggle vol"><span><b>Beep volume</b><small id="vol-val">${setv('volume')} %</small></span><input type="range" min="5" max="100" step="5" value="${setv('volume')}" data-range="volume"><button class="btn outline sm-btn" data-act="beep-test">Test</button></div>
    ${seg('beepStyle', [['single', 'Single'], ['triple', 'Triple'], ['rising', 'Rising']])}
    ${tog('vibrate', 'Vibrate at end of rest')}

    <div class="set-h">Training</div>
    ${tog('autoRest', 'Start rest timer after a set', 'Uses the rest time of each exercise')}
    ${tog('autoNext', 'Suggest the next exercise', '“Up next” opens when the last set is done')}
    ${tog('awake', 'Keep the screen on', 'During a session')}
    <div class="toggle col"><span><b>Dumbbell weight</b><small>How new dumbbell exercises are logged</small></span>${seg('dbm', [['total', 'Total of both'], ['each', 'Each dumbbell']])}</div>

    <div class="set-h">Data</div>
    ${typeof syncSettings === 'function' ? syncSettings() : ''}
    <button class="list-btn" data-act="export"><span><b>Export my data</b><small>${last}</small></span></button>
    <label class="list-btn"><span><b>Import a backup</b><small>Replaces the data on this device</small></span><input type="file" accept="application/json" id="import-file" hidden></label>
    <button class="list-btn danger" data-act="reset"><span><b>Reset this device</b><small>Deletes every session stored here</small></span></button>

    <div class="set-h">About</div>
    <button class="list-btn" data-act="check-update"><span><b>Peak ${APP_VERSION}</b><small>Check for an update</small></span></button>`;
}

/* ---------- events ---------- */
document.addEventListener('click', (ev) => {
  const b = ev.target.closest('[data-act]'); if (!b) return;
  const act = b.dataset.act;
  if (act === 'setv') {
    D.settings[b.dataset.k] = isNaN(+b.dataset.v) ? b.dataset.v : +b.dataset.v; D.settings.upd = Date.now();
    save(); applyTheme(); render();
  } else if (act === 'beep-test') { unlockAudio(); const s = D.settings.sound; D.settings.sound = true; beep(); D.settings.sound = s; }
  else if (act === 'export') { D.settings.lastExport = iso(); save(); setTimeout(render, 50); }
  else if (act === 'check-update') {
    toast('Checking…');
    const done = () => { location.reload(); };
    if (navigator.serviceWorker && navigator.serviceWorker.getRegistration) {
      navigator.serviceWorker.getRegistration().then((r) => (r ? r.update() : null)).then(() => setTimeout(done, 800)).catch(done);
    } else done();
  }
});
document.addEventListener('click', (ev) => {
  const b = ev.target.closest('[data-act="ex-du"], [data-act="ex-pace"]'); if (!b) return;
  const w = active(); const item = w && w.items[w.cur]; if (!item) return; const ex = D.exercises[item.exId];
  if (b.dataset.act === 'ex-du') ex.du = b.dataset.v; else ex.pace = b.dataset.v;
  ex.upd = Date.now(); save(); render();
});
document.addEventListener('input', (ev) => {
  const t = ev.target;
  if (t.dataset && t.dataset.range) {
    D.settings[t.dataset.range] = +t.value; const v = $('#vol-val'); if (v) v.textContent = t.value + ' %';
  }
});
document.addEventListener('change', (ev) => {
  const t = ev.target;
  if (t.dataset && t.dataset.range) { save(); if (t.dataset.range === 'volume') { unlockAudio(); beep(); } }
});
