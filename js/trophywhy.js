/* Peak — what unlocked a trophy level: the set, the session, the week… */
function whyDate(d) { return d ? shortDate(d) : ''; }
function wsOn(d) { return finished().filter((w) => w.date === d); }
const wName = (w) => esc((w.name || 'Session').split(' — ')[0]);
const sessLine = (d) => { const ws = wsOn(d); return ws.length ? ws.map(wName).join(' + ') + ', ' + whyDate(d) : whyDate(d); };
const ordinal = (n) => n + (n % 100 >= 11 && n % 100 <= 13 ? 'th' : ['th', 'st', 'nd', 'rd'][n % 10] || 'th');
function setsOn(d, id, side) { return wsOn(d).flatMap((w) => w.sets.filter((x) => x.exId === id && (!side || x.side === side)).map((x) => Object.assign({ _w: w }, x))); }
const exN = (id) => esc((D.exercises[id] || {}).name || id);
const setTxt = (x) => { const ex = D.exercises[x.exId] || {}; return typeof fmtSetH === 'function' ? fmtSetH(ex, x) : ''; };
function topSet(d, id, f, side) { const ss = setsOn(d, id, side); if (!ss.length) return null; return ss.reduce((a, b) => (f(b) > f(a) ? b : a)); }

/* x = an awards() entry, i = level index (0-based); returns a short HTML line or '' */
function trophyWhy(x, i, noDate) {
  const t = x.t; const d = x.dates && x.dates[i]; if (!d || t.fam === 'ultimate') return '';
  const at = noDate ? '' : ' · ' + whyDate(d); // the sheet already shows the date
  const A = awards(); const S = A.career; const v = x.tiers[i];
  const bw = typeof bwAt === 'function' ? bwAt(d) : null;
  const ratioLine = (id, mult) => { const s = topSet(d, id, (y) => (y.w || 0) * (mult || 1)); return s ? `${exN(id)} ${setTxt(s)}${bw ? ` — ${Math.round(100 * (mult || 1) * s.w / bw) / 100} × bodyweight (${fmtW(bw)} kg)` : ''}${at}` : ''; };
  switch (t.stat) {
    case 'squat': return ratioLine('squat');
    case 'dead': return ratioLine('deadlift');
    case 'grip': return ratioLine('farmer');
    case 'wpull': { const s = topSet(d, 'pullups', (y) => y.w || 0); return s ? `Pull-up ${setTxt(s)}${at}` : ''; }
    case 'pullups': { const s = topSet(d, 'pullups', (y) => (y.w ? 0 : y.r || 0)); return s ? `${s.r} strict pull-ups in one set${at}` : ''; }
    case 'pushups': { const s = topSet(d, 'pushup', (y) => y.r || 0); return s ? `${s.r} push-ups in one set${at}` : ''; }
    case 'oneLeg': { const L = topSet(d, 'bulgarian', (y) => ((y.r || 0) >= 6 ? y.w || 0 : 0), 'L'), R = topSet(d, 'bulgarian', (y) => ((y.r || 0) >= 6 ? y.w || 0 : 0), 'R'); return L && R ? `Bulgarian split squat L ${setTxt(L)} / R ${setTxt(R)}${bw ? ` — ${Math.round(100 * Math.min(L.w, R.w) / bw) / 100} × bodyweight` : ''}${at}` : (noDate ? '' : whyDate(d)); }
    case 'plank': { const L = topSet(d, 'sideplank', (y) => y.t || 0, 'L'), R = topSet(d, 'sideplank', (y) => y.t || 0, 'R'); return L && R ? `Side plank L ${fmtT(L.t)} / R ${fmtT(R.t)}${at}` : (noDate ? '' : whyDate(d)); }
    case 'plate': { const s = wsOn(d).flatMap((w) => w.sets.filter((y) => (D.exercises[y.exId] || {}).equip === 'bar' && (y.w || 0) >= v).map((y) => Object.assign({ _w: w }, y)))[0]; return s ? `${exN(s.exId)} ${setTxt(s)}${at}` : (noDate ? '' : whyDate(d)); }
    case 'bigDay': case 'tonnage': {
      const kg = wsOn(d).reduce((n, w) => n + w.sets.reduce((m, y) => m + ((D.exercises[y.exId] || {}).type === 'wr' ? (y.w || 0) * (y.r || 0) : 0), 0), 0);
      return t.stat === 'bigDay' ? `${Math.round(kg).toLocaleString('en')} kg lifted in one session${at}` : `Passed ${t.fmt(v)} (${Math.round(kg).toLocaleString('en')} kg lifted that day)${at}`;
    }
    case 'records': case 'recordEx': case 'triple': case 'twin': case 'plateau': case 'stillGot': case 'sneaky': case 'allRound': {
      const prs = (S._prs || []).filter((p) => p.date === d); if (!prs.length) return noDate ? '' : whyDate(d);
      const list = prs.slice(0, 4).map((p) => { const s = setsOn(d, p.exId, p.side).slice(-1)[0]; return `${exN(p.exId)}${p.side ? ' ' + p.side : ''}${s ? ' ' + setTxt(s) : ''}`; }).join(', ');
      return `${prs.length > 1 ? prs.length + ' records' : 'Record'}: ${list}${prs.length > 4 ? '…' : ''}${at}`;
    }
    case 'glow': {
      let bestG = null;
      [...new Set(wsOn(d).flatMap((w) => w.sets.filter((y) => (D.exercises[y.exId] || {}).type === 'wr').map((y) => y.exId)))].forEach((id) => {
        const firstW = finished().find((w) => w.sets.some((y) => y.exId === id)); if (!firstW || firstW.date === d) return;
        const top = (ss) => Math.max(0, ...ss.filter((y) => y.exId === id).map((y) => (y.w || 0) * (1 + (y.r || 0) / 30)));
        const g = Math.round(100 * (top(wsOn(d).flatMap((w) => w.sets)) / top(firstW.sets) - 1)); if (!bestG || g > bestG.g) bestG = { id, g };
      });
      return bestG ? `${exN(bestG.id)}: +${bestG.g} % since your first session${at}` : (noDate ? '' : whyDate(d));
    }
    case 'summits': case 'expeditions': return `${t.stat === 'summits' ? ordinal(v) + ' summit reached' : ordinal(v) + ' expedition finished'}${at}`;
    case 'mirror': return `${v} sessions in a row with the right side matching the left${at}`;
    case 'balanced': return `${ordinal(v)} session with every left and right set done${at}`;
    case 'spectrum': return `Every category trained in the same week${at}`;
    case 'weeks': case 'light': case 'house': return `${ordinal(v)} plan week${t.stat === 'light' ? ' (light)' : ''} complete${at}`;
    case 'cycles': case 'block': return `${ordinal(v)} ${t.stat === 'block' ? 'block' : 'cycle'} complete${at}`;
    case 'schedule': return `Session done on the planned day${at}`;
    case 'planB': return `${ordinal(v)} exercise replaced${at}`;
    case 'comeback': return `Back after a break${at}`;
    case 'months': return `${ordinal(v)} month with training${at}`;
    case 'explorer': {
      const before = new Set(finished().filter((w) => w.date < d).flatMap((w) => w.sets.map((y) => y.exId)));
      const fresh = [...new Set(wsOn(d).flatMap((w) => w.sets.map((y) => y.exId)))].filter((id) => !before.has(id));
      return `${ordinal(v)} different exercise${fresh.length ? ': ' + fresh.slice(0, 3).map(exN).join(', ') : ''}${at}`;
    }
    case 'early': case 'night': { const w = wsOn(d).slice(-1)[0]; return w ? `${ordinal(v)} session, started at ${new Date(w.start).toTimeString().slice(0, 5)}${at}` : ''; }
    case 'sessions': case 'full': case 'sunday': case 'engine': case 'steady': return `${ordinal(v)} session${at}`;
    case 'flawless': return `${v} sessions at 100 % in a row${at}`;
    case 'sets': case 'left': return `${ordinal(v)} set${at}`;
    case 'reps': case 'hours': return `Passed ${t.fmt(v)}${at}`;
    case 'runs': case 'double': return `${t.stat === 'double' ? 'A session and a run the same day' : ordinal(v) + ' run'}${at}`;
    case 'quoteDays': return `${ordinal(v)} day with the motivation of the day${at}`;
    case 'aurora': return `Northern lights over your mountain${at}`;
    case 'checkin': case 'tested': return `${t.stat === 'checkin' ? 'Body check-in' : 'Test battery'}${at}`;
    case 'better': case 'levelUp': return noDate ? 'Test results of that day' : `Test results of ${whyDate(d)}`;
    case 'seven': return `${v} days in a row${at}`;
    case 'habit': case 'hot': case 'iron': case 'roll': return `${v} weeks in a row${noDate ? '' : ', up to the week of ' + whyDate(d)}`;
    default: {
      if (t.fam === 'goal') return `Week of ${whyDate(typeof mondayOf === 'function' ? mondayOf(d) : d)}`;
      return noDate ? '' : whyDate(d);
    }
  }
}
