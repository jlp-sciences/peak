/* Peak — the Plan screen: see every session of a plan, week by week; edit or change it from here.
   Also: look at an exercise before replacing it. */
Object.assign(UI, { pvPlan: null, pvWeek: null, pvCyc: null, pvOpen: {} });
const BUILT_IN_PLANS = typeof SEED_PLANS !== 'undefined' ? SEED_PLANS.map((p) => p.id) : [];

function planViewHTML() {
  const plans = Object.values(D.plans); if (!plans.length) return `<header class="top"><h1>Plan</h1></header><section class="card"><p class="muted">No plan yet.</p><button class="btn primary" data-act="plan-new">New plan</button></section>`;
  const plan = D.plans[UI.pvPlan] || activePlan(); UI.pvPlan = plan.id;
  const pr = progOf(plan.id); const cur = cycleOf(plan);
  const week = UI.pvWeek && UI.pvWeek <= plan.weeks ? UI.pvWeek : pr.week;
  const cyc = plan.cycles.find((c) => c.key === UI.pvCyc) || cur;
  const light = plan.lightLast && plan.weeks > 1 && week === plan.weeks;
  const isActive = activePlan().id === plan.id;
  const cycHas = (k) => plan.sessions.some((s) => s.tpl[k]);
  const sessions = plan.sessions.map((s) => {
    const open = !!UI.pvOpen[plan.id + ':' + s.id];
    const { blocks, fallback } = tplFor(s, cyc.key);
    let body = '';
    if (open) {
      const items = [];
      blocks.forEach(([block, list]) => list.forEach((it) => { const p = prescribe(it, week, light, false); if (p) items.push({ exId: p.ex, block, presc: p }); }));
      const skipped = light && s.skipLight;
      const groups = []; items.forEach((it) => { const g = groups[groups.length - 1]; if (g && g.name === it.block) g.items.push(it); else groups.push({ name: it.block, items: [it] }); });
      body = `<div class="pv-body">${skipped ? '<p class="muted sm">Skipped in the light week.</p>' : ''}${fallback ? `<p class="muted sm">No cycle ${esc(cyc.key)} version yet — showing the first one written.</p>` : ''}
        ${groups.map((g) => `<span class="eyebrow">${esc(g.name || 'Exercises')}</span>${g.items.map((it) => { const ex = D.exercises[it.exId]; if (!ex) return '';
          return `<button class="sp-row" data-act="exinfo" data-v="${it.exId}"><i class="dot" style="background:${CATS[ex.cat]}"></i><span class="sp-txt"><b>${esc(ex.name)}</b><small>${esc(prescText(it.presc, ex))}</small>${it.presc.cue ? `<em>${esc(it.presc.cue)}</em>` : ''}</span></button>`; }).join('')}`).join('')}
        <div class="row gap-s pv-acts">${isActive ? `<button class="btn small outline" data-act="splan" data-plan="${plan.id}" data-s="${s.id}">${svg('play', 14, 2)} Preview & start</button>` : ''}</div></div>`;
    }
    const n = blocks.reduce((k, [, l]) => k + l.length, 0);
    return `<section class="card pv-sess${open ? ' open' : ''}"><button class="pv-head" data-act="pv-open" data-s="${s.id}" aria-expanded="${open}">
      <span><b>${esc(s.name)}${s.title ? ' — ' + esc(s.title) : ''}</b><small>${s.required ? 'Required' : 'Optional'} · ~${s.minutes || '?'} min · ${n} exercises${pr.done && pr.done[s.id] && isActive ? ' · done this week ✓' : ''}</small></span>${svg('chev', 16, 2)}</button>${body}</section>`;
  }).join('');
  return `<header class="top"><button class="icon-btn" aria-label="Back" data-act="pv-back">${svg('back')}</button><div class="grow"><h1>Plan</h1></div>
      <button class="btn small outline" data-act="plan-edit" data-v="${plan.id}">${svg('edit', 16)} Edit</button></header>
    ${plans.length > 1 ? `<div class="seg-ctl">${plans.map((p) => `<button class="${p.id === plan.id ? 'on' : ''}" data-act="pv-plan" data-v="${p.id}">${esc(p.name)}</button>`).join('')}</div>` : ''}
    <section class="card pv-info">
      <div class="row between"><div><span class="eyebrow">${isActive ? 'Active plan' : 'Plan'}</span><h2>${esc(plan.name)}</h2></div>${isActive ? '' : `<button class="btn small primary" data-act="setplan" data-v="${plan.id}">Make active</button>`}</div>
      <p class="soft sm">${plan.weeks > 1 ? plan.weeks + '-week cycles' : '1-week plan'}${plan.lightLast && plan.weeks > 1 ? ' · week ' + plan.weeks + ' is light: −1 set (min 2), −10 % load, jumps and med ball unchanged' : ''}</p>
      ${isActive ? `<p class="soft sm">Now: cycle ${esc(cur.key)} (${esc(cur.name)}) · week ${pr.week}${pr.round ? ' · round ' + pr.round : ''}</p>` : ''}
      ${isActive && reqDone(plan, pr) ? `<button class="btn primary" data-act="week-complete">Complete week ${pr.week}</button>` : ''}
      ${plan.cycles.length > 1 ? `<span class="eyebrow">Cycle</span><div class="seg-ctl">${plan.cycles.map((c) => `<button class="${c.key === cyc.key ? 'on' : ''}" data-act="pv-cyc" data-v="${c.key}">${esc(c.key)}${cycHas(c.key) ? '' : ' · to come'}</button>`).join('')}</div>` : ''}
      ${plan.weeks > 1 ? `<span class="eyebrow">Week</span><div class="seg-ctl">${Array.from({ length: plan.weeks }, (_, i) => i + 1).map((k) => `<button class="${k === week ? 'on' : ''}" data-act="pv-week" data-v="${k}">${k}${plan.lightLast && k === plan.weeks ? ' · light' : ''}</button>`).join('')}</div>` : ''}
    </section>
    ${sessions}
    <button class="btn outline" data-act="sheet" data-v="plans">Change plan</button>`;
}
if (typeof EXTRA_VIEWS !== 'undefined') EXTRA_VIEWS.planview = planViewHTML;

/* ---------- look at an exercise before replacing ---------- */
function lastDoneOf(exId) {
  const ws = D.workouts.filter((w) => w.end && w.sets.some((s) => s.exId === exId)).sort((a, b) => (b.date > a.date ? 1 : -1));
  if (!ws.length) return null; const w = ws[0]; const ex = D.exercises[exId];
  return { date: w.date, txt: w.sets.filter((s) => s.exId === exId).map((s) => (s.side ? s.side + ' ' : '') + (typeof fmtSetH === 'function' ? fmtSetH(ex, s) : '')).join(' · ') };
}
function replacePreviewHTML() {
  const id = UI.rpId; const ex = D.exercises[id]; const w = active(); const cur = w && w.items[w.cur] && D.exercises[w.items[w.cur].exId];
  if (!ex) return '<p class="muted">Exercise not found.</p>';
  const last = lastDoneOf(id);
  return `<h2>${esc(ex.name)}</h2><p class="muted sm"><i class="dot" style="background:${CATS[ex.cat]}"></i> ${esc(ex.cat)} · ${esc(TYPES[ex.type])} · ${esc((EQUIP[ex.equip] || '').split(' (')[0])}${ex.uni ? ' · L/R' : ''}</p>
    ${UI.rpWhy ? `<p class="soft">${esc(UI.rpWhy[0].toUpperCase() + UI.rpWhy.slice(1))}${cur ? ' — instead of ' + esc(cur.name) : ''}.</p>` : ''}
    <p class="soft sm">${last ? 'Last time (' + shortDate(last.date) + '): ' + esc(last.txt) : 'Never done yet.'}</p>
    <div class="quick"><button class="btn outline" data-act="rpx-back">Back</button><button class="btn primary" data-act="replace-with" data-v="${id}">Replace with this</button></div>
    <div class="rpx-guide">${typeof guideHTML === 'function' ? guideHTML(id) : ''}</div>`;
}
const _extraSheetPV = typeof extraSheet === 'function' ? extraSheet : () => '';
extraSheet = function (name) { // eslint-disable-line no-global-assign
  if (name === 'rprev') return replacePreviewHTML();
  return _extraSheetPV(name);
};

document.addEventListener('click', (ev) => {
  const b = ev.target.closest('[data-act]'); if (!b) return; const a = b.dataset.act;
  if (a === 'pv-go') { UI.pvPlan = b.dataset.v || activePlan().id; UI.pvWeek = null; UI.pvCyc = null; UI.sheet = null; go('planview'); }
  else if (a === 'pv-back') { const p = UI.prev && UI.prev !== 'planview' && UI.prev !== 'planedit' ? UI.prev : 'today'; go(p, true); }
  else if (a === 'pv-open') { const k = UI.pvPlan + ':' + b.dataset.s; UI.pvOpen[k] = !UI.pvOpen[k]; render(); }
  else if (a === 'pv-week') { UI.pvWeek = Number(b.dataset.v); render(); }
  else if (a === 'pv-cyc') { UI.pvCyc = b.dataset.v; render(); }
  else if (a === 'pv-plan') { UI.pvPlan = b.dataset.v; UI.pvWeek = null; UI.pvCyc = null; render(); }
  else if (a === 'rpx-prev') { UI.rpId = b.dataset.v; UI.rpWhy = b.dataset.why || ''; UI.rpFrom = UI.sheet; UI.sheet = 'rprev'; render(); const sh = document.querySelector('.sheet'); if (sh) sh.scrollTop = 0; }
  else if (a === 'rpx-back') { UI.sheet = UI.rpFrom || 'replace'; render(); }
}, true);
