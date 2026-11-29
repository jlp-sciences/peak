/* Peak — look at a plan session before starting it */
function splanView() {
  const pid = UI.spPlan || activePlan().id; const plan = D.plans[pid];
  const s = plan && plan.sessions.find((x) => x.id === UI.spSession);
  if (!s) return `<header class="top"><h1>Session</h1></header><section class="card"><p class="muted">This session is not in the plan any more.</p><button class="btn primary" data-act="go" data-v="today">Back to Today</button></section>`;
  const match = !!UI.spMatch; const items = buildItems(plan, s, { match });
  const pr = progOf(pid); const cyc = cycleOf(plan); const light = isLightWeek(plan);
  const blocks = []; items.forEach((it) => { const last = blocks[blocks.length - 1]; if (last && last.name === it.block) last.items.push(it); else blocks.push({ name: it.block, items: [it] }); });
  const nSets = items.reduce((n, it) => n + itemTargets(it).total, 0);
  const done = pr.done && pr.done[s.id];
  return `<header class="top sess-top"><button class="icon-btn" data-act="sp-back" aria-label="Back">${svg('back', 20, 2)}</button><div><h1>${esc(s.name)}</h1><p class="muted sm">${esc(s.title || '')}</p></div><span></span></header>
    <section class="card sp-head">
      <div class="row wrap"><span class="chip">Cycle ${esc(cyc.key)} · Week ${pr.week}</span>${light ? '<span class="chip">Light week</span>' : ''}${s.required ? '<span class="chip">Required</span>' : '<span class="chip">Optional</span>'}${done ? '<span class="chip">Done this week ✓</span>' : ''}</div>
      <p class="soft">~${s.minutes || '?'} min · ${items.length} exercises · ${nSets} sets</p>
      <div class="chips">${catChips(items)}</div>
      ${s.matchable ? `<div class="seg-ctl"><button class="${match ? '' : 'on'}" data-act="sp-match" data-v="0">Normal</button><button class="${match ? 'on' : ''}" data-act="sp-match" data-v="1">Day before a match</button></div>` : ''}
    </section>
    ${blocks.map((bl) => `<div class="sp-block"><span class="eyebrow">${esc(bl.name || 'Exercises')}</span>
      <section class="card sp-list">${bl.items.map((it) => { const ex = D.exercises[it.exId]; const p = it.presc || {};
        return `<button class="sp-row" data-act="exinfo" data-v="${it.exId}"><i class="dot" style="background:${CATS[ex.cat]}"></i><span class="sp-txt"><b>${esc(ex.name)}</b><small>${esc(prescText(p, ex))}${ex.uni ? ' · L/R' : ''}</small>${p.cue ? `<em>${esc(p.cue)}</em>` : ''}</span>${svg('chev', 16, 2)}</button>`; }).join('')}</section></div>`).join('')}
    <div class="sp-foot"><button class="btn primary big" data-act="sp-start">${svg('play', 18, 2)} Start ${esc(s.name)}</button></div>`;
}
if (typeof EXTRA_VIEWS !== 'undefined') EXTRA_VIEWS.splan = splanView;

document.addEventListener('click', (ev) => {
  const b = ev.target.closest('[data-act]'); if (!b) return;
  const act = b.dataset.act;
  if (act === 'splan') {
    UI.spPlan = b.dataset.plan || activePlan().id; UI.spSession = b.dataset.s; UI.spDate = b.dataset.date || null; UI.spMatch = false;
    UI.sheet = null; go('splan'); window.scrollTo(0, 0);
  } else if (act === 'sp-back') { const p = UI.prev && UI.prev !== 'splan' ? UI.prev : 'today'; UI.prev = null; go(p, true); window.scrollTo(0, 0); }
  else if (act === 'sp-match') { UI.spMatch = b.dataset.v === '1'; render(); }
  else if (act === 'sp-start') {
    if (active()) { go('session'); return; }
    startWorkout(UI.spPlan, UI.spSession, { date: UI.spDate, match: !!UI.spMatch });
  }
});
