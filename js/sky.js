/* Peak — the sky over the climber: follows the clock (Bordeaux-ish sunrise/sunset through the year),
   a weather of the day drawn from the date, the real moon phase, and once in a while the northern lights. */
const SKY_W = 340, SKY_H = 150;

/* ---------- helpers ---------- */
const hx2 = (c) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16));
const mixC = (a, b, t) => { const A = hx2(a), B = hx2(b); return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * t).toString(16).padStart(2, '0')).join(''); };
function seeded(str) { let h = 2166136261; for (let i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 16777619); } return () => { h = Math.imul(h ^ (h >>> 15), 2246822507); h = Math.imul(h ^ (h >>> 13), 3266489909); h ^= h >>> 16; return (h >>> 0) / 4294967296; }; }
const dayOfYear = (d) => Math.floor((d - new Date(d.getFullYear(), 0, 0)) / 864e5);

/* sunrise / sunset in local hours, close to Bordeaux (8 h 50 of daylight in December, 15 h 55 in June) */
function sunTimes(d) {
  const half = 6.18 + 1.77 * Math.cos(2 * Math.PI * (dayOfYear(d) - 172) / 365);
  const noon = d.getTimezoneOffset() === -120 ? 14.0 : 12.9; // solar noon in Bordeaux: ~12:55 in winter, ~14:00 in summer time
  return { rise: noon - half, set: noon + half };
}
/* 0 new · 0.25 first quarter · 0.5 full · 0.75 last quarter */
function moonPhase(d) { const syn = 29.530588853; const ref = Date.UTC(2000, 0, 6, 18, 14); return (((d - ref) / 864e5) % syn + syn) % syn / syn; }
const MOON_NAMES = ['New moon', 'Waxing crescent', 'First quarter', 'Waxing gibbous', 'Full moon', 'Waning gibbous', 'Last quarter', 'Waning crescent'];

/* sky colours at key moments: [top, middle, bottom] */
const SKY_KEYS = {
  night: ['#05070F', '#0E1630', '#1D2A4A'], dawn: ['#1C2448', '#5A4A78', '#C98A8E'], rise: ['#2A3466', '#C9708A', '#FBCB92'],
  day: ['#3F86D6', '#78B4EA', '#B8DDF7'], set: ['#2D2350', '#B04E62', '#F5A55C'], dusk: ['#121633', '#4A3468', '#A85E74'],
};
const TINT_KEYS = { night: ['#0A1030', 0.42], dawn: ['#3A2A5A', 0.25], rise: ['#FF8A5C', 0.14], day: ['#FFFFFF', 0.03], set: ['#FF6A3D', 0.16], dusk: ['#2A1850', 0.32] };

/* where we are in the day: two neighbouring key moments and how far between them */
function dayPhase(d) {
  const h = d.getHours() + d.getMinutes() / 60; const { rise, set } = sunTimes(d);
  const pts = [[rise - 1.3, 'night'], [rise - 0.5, 'dawn'], [rise + 0.3, 'rise'], [rise + 1.6, 'day'], [set - 1.4, 'day'], [set - 0.1, 'set'], [set + 0.6, 'dusk'], [set + 1.4, 'night']];
  if (h <= pts[0][0] || h >= pts[pts.length - 1][0]) return { a: 'night', b: 'night', t: 0, h, rise, set };
  for (let i = 0; i < pts.length - 1; i++) if (h >= pts[i][0] && h < pts[i + 1][0]) return { a: pts[i][1], b: pts[i + 1][1], t: (h - pts[i][0]) / (pts[i + 1][0] - pts[i][0]), h, rise, set };
  return { a: 'day', b: 'day', t: 0, h, rise, set };
}
const darkOf = (k) => ({ night: 1, dawn: 0.7, rise: 0.25, day: 0, set: 0.25, dusk: 0.75 }[k]);

/* weather of the day, the same all day long and on every device */
function weatherOf(d, ei) {
  const r = seeded('wx' + iso(d)); const x = r(); const m = d.getMonth();
  let w = x < 0.42 ? 'clear' : x < 0.68 ? 'cloudy' : x < 0.78 ? 'fog' : 'rain';
  const winter = m === 11 || m <= 1; const shoulder = m === 10 || m === 2;
  if (w === 'rain' && (ei === 2 || (winter && r() < 0.55) || (shoulder && r() < 0.25))) w = 'snow';
  if (w === 'fog' && d.getHours() >= 12) w = 'cloudy'; // morning fog lifts
  const aurora = w === 'clear' && seeded('au' + iso(d))() < 0.05; // about one clear night in twenty
  return { w, aurora };
}
const WX_NAME = { clear: 'Clear', cloudy: 'Cloudy', fog: 'Fog', rain: 'Rain', snow: 'Snow' };

/* ---------- drawing ---------- */
function moonSVG(x, y, r, f) {
  const k = Math.cos(2 * Math.PI * f); const rx = Math.abs(k) * r; const waxing = f < 0.5;
  const s1 = waxing ? 1 : 0; const s2 = waxing ? (k > 0 ? 0 : 1) : (k > 0 ? 1 : 0);
  const lit = f > 0.03 && f < 0.97;
  return `<circle cx="${x}" cy="${y}" r="${r * 4}" fill="url(#sk-moon)" opacity="${(0.15 + 0.85 * (1 - Math.abs(0.5 - f) * 2)).toFixed(2)}"/><circle cx="${x}" cy="${y}" r="${r}" fill="#2A3350" opacity=".6"/>`
    + (lit ? `<path d="M${x} ${(y - r).toFixed(2)} A${r} ${r} 0 0 ${s1} ${x} ${(y + r).toFixed(2)} A${rx.toFixed(2)} ${r} 0 0 ${s2} ${x} ${(y - r).toFixed(2)} Z" fill="#F2F3F7"/>` : '');
}
const cloudSVG = (x, y, s, c, o, cls) => `<g class="sk-cloud ${cls || ''}" opacity="${o}"><g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) scale(${s.toFixed(2)})" fill="${c}"><ellipse cx="0" cy="0" rx="22" ry="7"/><ellipse cx="-9" cy="-4" rx="10" ry="7"/><ellipse cx="6" cy="-6" rx="12" ry="8"/></g></g>`;

function skyParts(d, ei) {
  d = d || new Date();
  const ph = dayPhase(d); const { w, aurora } = weatherOf(d, ei);
  const k = ph.t; const A = SKY_KEYS[ph.a], B = SKY_KEYS[ph.b];
  let cols = A.map((c, i) => mixC(c, B[i], k));
  const dark = darkOf(ph.a) + (darkOf(ph.b) - darkOf(ph.a)) * k;
  const ta = TINT_KEYS[ph.a], tb = TINT_KEYS[ph.b]; let tint = [mixC(ta[0], tb[0], k), ta[1] + (tb[1] - ta[1]) * k];
  // weather greys the sky
  const grey = { cloudy: 0.35, fog: 0.6, rain: 0.62, snow: 0.55 }[w] || 0;
  if (grey) { const g = dark > 0.6 ? ['#141820', '#1E232D', '#2A303B'] : w === 'snow' ? ['#7D8A9A', '#A3AEBB', '#C8D2DC'] : w === 'fog' ? ['#8F9AA6', '#ABB4BD', '#C6CDD4'] : ['#3E4754', '#5A6471', '#76818F']; cols = cols.map((c, i) => mixC(c, g[i], grey)); }
  if (w === 'rain') tint = [mixC(tint[0], '#1E2A3A', 0.6), Math.max(tint[1], 0.28)];
  if (w === 'fog' || w === 'snow') tint = [mixC(tint[0], '#D9E1E9', 0.5), Math.max(tint[1], 0.14)];
  const mp = moonPhase(d); const full = 1 - Math.abs(0.5 - mp) * 2; // 1 at full moon
  if (dark > 0.6 && !grey) tint = [tint[0], Math.max(0.12, tint[1] - 0.18 * full)]; // full moon lights the mountain

  const rnd = seeded('st' + (ei || 0)); let back = '', front = '';
  // stars (fewer behind clouds)
  const starOp = Math.max(0, dark - 0.2) * (grey ? 0.25 : 1);
  if (starOp > 0.02) for (let i = 0; i < 50; i++) { const x = rnd() * SKY_W, y = rnd() * 100, r = 0.5 + rnd() * 0.9; back += `<circle class="sk-star${i % 4 === 0 ? ' tw' : ''}" style="animation-delay:${(rnd() * 4).toFixed(1)}s" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(2)}" fill="#E8EEF8" opacity="${(starOp * (0.4 + rnd() * 0.6)).toFixed(2)}"/>`; }
  // aurora on a clear, dark night
  const showAurora = aurora && dark > 0.7;
  if (showAurora) back += `<path class="sk-aurora" d="M-10 60 C 60 20, 120 70, 190 30 S 300 40, 350 18 L350 50 C 300 70, 240 50, 190 62 S 60 50, -10 85 Z" fill="url(#sk-au)" opacity=".7"/>`;
  // sun across the day, moon across the night
  const { rise, set, h } = ph;
  if (h > rise - 0.4 && h < set + 0.4) {
    const t = (h - rise) / (set - rise); const x = 118 + 200 * t; /* rises over the slope, sets behind the right ridge */ const y = 96 - 78 * Math.sin(Math.PI * Math.min(1, Math.max(0, t)));
    const low = 1 - Math.min(1, Math.sin(Math.PI * Math.min(1, Math.max(0, t))) * 2.2); // 1 near the horizon
    const sc = mixC('#FFF6D0', '#FFB46B', low); const op = w === 'rain' || w === 'snow' ? 0 : grey ? 1 - grey * 0.85 : 1;
    back += `<g opacity="${op.toFixed(2)}"><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(9 + 4 * low) * 5}" fill="url(#sk-sun)"/><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(9 + 4 * low).toFixed(1)}" fill="${sc}"/></g>`;
  }
  if (dark > 0.45) {
    let t = h >= set ? (h - set) / (24 - set + rise) : (h + 24 - set) / (24 - set + rise); t = Math.min(1, Math.max(0, t));
    const x = 40 + 260 * t, y = 70 - 46 * Math.sin(Math.PI * t);
    back += `<g opacity="${(Math.min(1, (dark - 0.45) * 2.5) * (grey ? 0.3 : 1)).toFixed(2)}">${moonSVG(+x.toFixed(1), +y.toFixed(1), 8, mp)}</g>`;
  }
  // clouds
  const cr = seeded('cl' + iso(d)); const ccol = dark > 0.6 ? '#3A4252' : w === 'rain' ? '#2E3540' : w === 'snow' ? '#9AA6B4' : ph.a === 'set' || ph.b === 'set' || ph.a === 'rise' ? '#F49A7A' : '#FFFFFF';
  const nCl = { clear: dark > 0.6 ? 0 : 2, cloudy: 5, fog: 2, rain: 5, snow: 4 }[w];
  for (let i = 0; i < nCl; i++) back += cloudSVG(cr() * SKY_W, 14 + cr() * 34, (w === 'rain' || w === 'snow' ? 1.4 : 0.8) + cr() * 0.6, ccol, w === 'clear' ? 0.55 : w === 'rain' ? 0.92 : 0.8, i % 2 ? 'c2' : 'c1');
  // in front of the mountain
  const fr = seeded('fx' + iso(d));
  if (w === 'rain') { let s = ''; for (let i = 0; i < 70; i++) { const x = fr() * (SKY_W + 40), y = fr() * SKY_H; s += `<line x1="${x.toFixed(1)}" y1="${y.toFixed(1)}" x2="${(x - 4).toFixed(1)}" y2="${(y + 10).toFixed(1)}"/>`; } front += `<g class="sk-rain" stroke="#B9C7D8" stroke-width=".8" opacity=".55">${s}<g transform="translate(0 -150)">${s}</g></g>`; }
  if (w === 'snow') { let s = ''; for (let i = 0; i < 55; i++) s += `<circle cx="${(fr() * SKY_W).toFixed(1)}" cy="${(fr() * SKY_H).toFixed(1)}" r="${(0.8 + fr() * 1.3).toFixed(2)}" opacity="${(0.6 + fr() * 0.4).toFixed(2)}"/>`; front += `<g class="sk-snow" fill="#fff">${s}<g transform="translate(0 -150)">${s}</g></g>`; }
  if (w === 'fog') front += `<rect y="70" width="340" height="80" fill="url(#sk-fog)"/><rect class="sk-fogband" x="-40" y="34" width="420" height="40" fill="url(#sk-fogb)"/>`;

  const defs = `<linearGradient id="sk-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${cols[0]}"/><stop offset=".55" stop-color="${cols[1]}"/><stop offset="1" stop-color="${cols[2]}"/></linearGradient>
    <radialGradient id="sk-sun"><stop offset="0" stop-color="#FFE0A8" stop-opacity=".7"/><stop offset=".35" stop-color="#FFE0A8" stop-opacity=".22"/><stop offset="1" stop-color="#FFE0A8" stop-opacity="0"/></radialGradient>
    <radialGradient id="sk-moon"><stop offset="0" stop-color="#DDE6FF" stop-opacity=".35"/><stop offset="1" stop-color="#DDE6FF" stop-opacity="0"/></radialGradient>
    <linearGradient id="sk-au" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3DF2A8" stop-opacity="0"/><stop offset=".3" stop-color="#3DF2A8"/><stop offset=".7" stop-color="#7A6BFF"/><stop offset="1" stop-color="#7A6BFF" stop-opacity="0"/></linearGradient>
    <linearGradient id="sk-fogb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D8DEE4" stop-opacity="0"/><stop offset=".5" stop-color="#D8DEE4" stop-opacity=".42"/><stop offset="1" stop-color="#D8DEE4" stop-opacity="0"/></linearGradient>
    <linearGradient id="sk-fog" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#DDE3E8" stop-opacity="0"/><stop offset="1" stop-color="#DDE3E8" stop-opacity=".75"/></linearGradient>`;
  const when = dark > 0.6 ? 'night' : ph.a === 'day' && ph.b === 'day' ? 'day' : (ph.a === 'rise' || ph.b === 'rise' || ph.a === 'dawn') ? 'sunrise' : 'sunset';
  const label = (showAurora ? 'Northern lights' : WX_NAME[w]) + (dark > 0.45 ? ' · ' + MOON_NAMES[Math.round(mp * 8) % 8].toLowerCase() : ' · ' + when);
  return { defs, back, front, tint, label, aurora: showAurora };
}

/* remember the nights the aurora was seen (secret trophy) */
function noteAurora() {
  const d = iso(); D.settings.aurora = D.settings.aurora || [];
  if (!D.settings.aurora.includes(d)) { D.settings.aurora.push(d); D.settings.upd = Date.now(); setTimeout(save, 0); }
}

/* the sky moves on: redraw the mountain every 5 minutes when it is on screen */
setInterval(() => {
  if (typeof document === 'undefined' || document.visibilityState !== 'visible' || UI.sheet || active()) return;
  if (document.querySelector('.climb-scene')) render();
}, 5 * 60 * 1000);
