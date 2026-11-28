from figs import ln, head, db, ARROW, arrow, ground, bench, G, L, W, EQ
TXT = lambda x, y, t, c='#9AA3B2': f'<text x="{x}" y="{y}" fill="{c}" font-family="Inter, sans-serif" font-size="15" font-weight="600" text-anchor="middle">{t}</text>'

def bulg(phase):
    s = ARROW + ground + bench(232, 318, 150)
    if phase == 'start':
        s += ln([(262, 146), (222, 172), (182, 118)]) + ln([(178, 52), (182, 118)]) + head(176, 30)
        s += ln([(178, 60), (182, 122)], G, 8) + db(182, 128)
        s += ln([(182, 118), (140, 164), (118, 208)], L) + ln([(118, 208), (98, 210)], L, 8)
    else:
        s += ln([(262, 146), (214, 196), (178, 148)]) + ln([(172, 84), (178, 148)]) + head(168, 60)
        s += ln([(172, 92), (166, 150)], G, 8) + db(166, 156)
        s += ln([(178, 148), (118, 146), (112, 206)], L) + ln([(112, 206), (92, 208)], L, 8)
        s += arrow('M214 104 L214 140')
    return s

def row(phase):
    s = ARROW + ground + bench(60, 250, 150)
    s += ln([(108, 100), (214, 108)]) + head(84, 94) + ln([(110, 102), (96, 148)], G, 8)
    s += ln([(214, 108), (196, 148), (244, 148)]) + ln([(214, 108), (252, 158), (262, 210)]) + ln([(262, 210), (282, 210)], G, 8)
    if phase == 'start':
        s += ln([(122, 104), (122, 176)], L, 8) + db(122, 184)
    else:
        s += ln([(118, 104), (160, 76), (150, 116)], L, 8) + db(150, 122) + arrow('M136 186 L136 136')
    return s

def pallof(phase):
    # side view, athlete faces right; the cable column stands at his left side (drawn behind him)
    s = ARROW + ground
    s += '<rect x="140" y="34" width="22" height="180" rx="4" fill="#3A404B"/><circle cx="162" cy="98" r="6" fill="#6B7383"/>'
    s += TXT(151, 26, 'cable at your side', '#6B7383')
    s += ln([(206, 140), (190, 176), (196, 210)], '#4B5260') + ln([(196, 210), (214, 210)], '#4B5260', 8)
    s += head(210, 50) + ln([(212, 68), (206, 140)]) + ln([(206, 140), (226, 176), (220, 210)]) + ln([(220, 210), (238, 210)], G, 8)
    if phase == 'start':
        hx, hy = 238, 100
        s += ln([(212, 84), (226, 108), (hx - 4, hy)], G, 8)
    else:
        hx, hy = 298, 94
        s += ln([(212, 84), (hx - 4, hy)], G, 8) + arrow('M240 132 L292 132')
    s += f'<line x1="162" y1="98" x2="{hx - 6}" y2="{hy}" stroke="{L}" stroke-width="4"/>'
    s += f'<rect x="{hx - 7}" y="{hy - 7}" width="13" height="14" rx="3" fill="{EQ}"/>'
    return s

FRAMES = {
  'bulgarian': [('Start', bulg('start')), ('Finish', bulg('finish'))],
  'dbrow': [('Start', row('start')), ('Finish', row('finish'))],
  'pallof': [('Start', pallof('start')), ('Finish', pallof('finish'))],
}
def frames_html(key):
    cells = ''.join(f'<div style="display: flex; flex-direction: column; gap: 4px; min-width: 0"><span style="font-size: 11px; font-weight: 700; letter-spacing: 1px; color: #9AA3B2">{i + 1} · {lab.upper()}</span><div style="border-radius: 14px; background: #171A20; padding: 4px"><svg role="img" aria-label="{lab}" viewBox="0 0 340 230" style="display: block; width: 100%; height: auto">{svg}</svg></div></div>' for i, (lab, svg) in enumerate(FRAMES[key]))
    return f'<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px">{cells}</div>'
if __name__ == '__main__':
    html = '<html><body style="background:#0E1014;width:358px;padding:16px;font-family:sans-serif;display:flex;flex-direction:column;gap:16px">' + ''.join(frames_html(k) for k in FRAMES) + '</body></html>'
    open('frames.html', 'w').write(html)
