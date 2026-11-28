"""Kinematic helpers for Peak guide frames (canvas 340x230, ground line at y=214, feet at y~206-210).
Angles in degrees. Side view, athlete faces right (+x).
  torso: from vertical UP, + = leaning forward.
  thigh / shin / upper arm / forearm: from vertical DOWN, + = pointing forward (+x)."""
from math import sin, cos, radians
from lib import *

TH, SH, TO, UA, FA = 46, 46, 66, 34, 34
def _v(a, n): r = radians(a); return (n * sin(r), n * cos(r))
def _add(p, v): return (round(p[0] + v[0], 1), round(p[1] + v[1], 1))

def leg(hip, th, sh, foot='auto'):
    k = _add(hip, _v(th, TH)); a = _add(k, _v(sh, SH))
    if foot == 'auto': foot = 'flat' if a[1] >= 198 and abs(sh) < 60 else 'perp'
    if foot == 'flat': t = (a[0] + 20, a[1] + 4)
    elif foot == 'tip': t = (a[0] + 14, a[1] + 10)
    elif foot == 'back': t = (a[0] - 20, a[1] + 4)
    else: r = radians(sh); t = (round(a[0] + 20 * cos(r)), round(a[1] - 20 * sin(r)))
    return k, a, t

def arm(sh, ua, fa):
    e = _add(sh, _v(ua, UA)); return e, _add(e, _v(fa, FA))

def P(hip=None, torso=0, lf=(0, 0), lb=(0, 0), af=(0, 0), ab=(0, 0), ground_leg='F', ground_y=206, x=170,
      footF='auto', footB='auto', noarmB=False, noarmF=False, headfwd=4):
    """Build side-view joints. If hip is None the chosen ground leg's ankle sits at (x, ground_y)."""
    if hip is None:
        th, sh = (lf if ground_leg == 'F' else lb)
        k = _v(th, TH); s = _v(sh, SH)
        hip = (x - k[0] - s[0], ground_y - k[1] - s[1])
    hip = (round(hip[0], 1), round(hip[1], 1))
    r = radians(torso); shp = _add(hip, (TO * sin(r), -TO * cos(r)))
    hd = _add(shp, (21 * sin(r) + headfwd * cos(r), -21 * cos(r) + headfwd * sin(r)))
    j = dict(head=hd, sh=shp, hip=hip)
    j['kF'], j['aF'], j['tF'] = leg(hip, *lf, foot=footF)
    j['kB'], j['aB'], j['tB'] = leg(hip, *lb, foot=footB)
    if not noarmF: j['eF'], j['hF'] = arm(shp, *af)
    if not noarmB: j['eB'], j['hB'] = arm(shp, *ab)
    return j

def handF(j): return j['hF']

# ---------- equipment ----------
MID = '#8A93A3'
def column(x, py):  # cable column with a pulley at height py
    return f'<rect x="{x}" y="20" width="22" height="194" rx="4" fill="{DARK}"/><circle cx="{x}" cy="{py}" r="6" fill="{EQ}"/>'
def cable(p, q): return f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" stroke="{MID}" stroke-width="3"/>'
def handle(p): return f'<rect x="{p[0]-7}" y="{p[1]-7}" width="14" height="14" rx="3" fill="{EQ}"/>'
def ball(p, r=14): return f'<circle cx="{p[0]}" cy="{p[1]}" r="{r}" fill="#4B5260" stroke="{MID}" stroke-width="3"/><path d="M{p[0]-r+3} {p[1]} Q{p[0]} {p[1]-r/2} {p[0]+r-3} {p[1]}" fill="none" stroke="{MID}" stroke-width="2"/>'
def backpack(p): return f'<rect x="{p[0]-13}" y="{p[1]-4}" width="26" height="30" rx="7" fill="#4B5260" stroke="{MID}" stroke-width="2"/><path d="M{p[0]-6} {p[1]-4} Q{p[0]} {p[1]-12} {p[0]+6} {p[1]-4}" fill="none" stroke="{MID}" stroke-width="3"/>'
def wall(x=318): return f'<rect x="{x}" y="14" width="14" height="200" fill="{DARK}"/>'
def bar(y, x1=60, x2=300, posts=True):
    s = f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{MID}" stroke-width="6" stroke-linecap="round"/>'
    if posts: s += f'<rect x="{x1-4}" y="{min(y,14)}" width="6" height="{214-min(y,14)}" fill="#4B5260"/><rect x="{x2-2}" y="{min(y,14)}" width="6" height="{214-min(y,14)}" fill="#4B5260"/>'
    return s
def floorline(x): return f'<line x1="{x}" y1="196" x2="{x}" y2="222" stroke="{W}" stroke-width="4"/>'
def note(x, y, t): return txt(x, y, t, W, size=14)
def dash(x1, y1, x2, y2): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{EQ}" stroke-width="2" stroke-dasharray="5 6"/>'
ABOVE = txt(170, 222, 'seen from above', '#6B7383', size=12)

def topfig(cx, cy, rot, hands=(), work=(), feet=((-22, 26), (22, 26))):
    """Top view: head + shoulder line rotated by rot (deg, + = turning clockwise). hands: list of (side, point)."""
    r = radians(rot); dx, dy = 30 * cos(r), 30 * sin(r)
    shL, shR = (cx - dx, cy - dy), (cx + dx, cy + dy)
    s = ''.join(f'<ellipse cx="{cx+fx}" cy="{cy+fy}" rx="9" ry="15" fill="#4B5260"/>' for fx, fy in feet)
    s += ln([shL, shR], G, 16)
    for side_, p in hands:
        a = shL if side_ == 'l' else shR
        s += ln([a, p], L if side_ in work else G, 8)
    s += head(cx, cy, 15)
    return s

def FP(x, hipy, lL=(8, 0), lR=(8, 0), aL=(10, 0), aR=(10, 0), lean=0, work=(), noL=False, noR=False):
    """Front view (athlete faces viewer; their LEFT = viewer's right, +x). Limb angles from vertical down, + = outward."""
    r = radians(lean); up = (sin(r), -cos(r)); acr = (cos(r), sin(r))
    hipc = (x, hipy); neck = _add(hipc, (TO * up[0], TO * up[1])); hd = _add(neck, (20 * up[0], 20 * up[1]))
    shL = _add(neck, (20 * acr[0], 20 * acr[1] + 2)); shR = _add(neck, (-20 * acr[0], -20 * acr[1] + 2))
    hL = _add(hipc, (9, 0)); hR = _add(hipc, (-9, 0))
    def limb(o, a1, a2, n1, n2, sgn):
        p = _add(o, (sgn * n1 * sin(radians(a1)), n1 * cos(radians(a1)))); q = _add(p, (sgn * n2 * sin(radians(a2)), n2 * cos(radians(a2))))
        return p, q
    j = dict(head=hd, neck=neck, hipc=hipc, shL=shL, shR=shR, hipL=hL, hipR=hR)
    j['kL'], j['aL'] = limb(hL, *lL, TH, SH, 1); j['fL'] = (j['aL'][0] + 14, j['aL'][1] + 3)
    j['kR'], j['aR'] = limb(hR, *lR, TH, SH, -1); j['fR'] = (j['aR'][0] - 14, j['aR'][1] + 3)
    if not noL: j['eL'], j['hL'] = limb(shL, *aL, UA, FA, 1)
    if not noR: j['eR'], j['hR'] = limb(shR, *aR, UA, FA, -1)
    return front(j, work), j

from math import atan2, acos, degrees, sqrt
def ik(a, b, l1, l2, bias):
    dx, dy = b[0] - a[0], b[1] - a[1]; d = max(1e-6, sqrt(dx * dx + dy * dy))
    if d > l1 + l2 - 0.5:
        s = (l1 + l2 - 0.5) / d; b = (a[0] + dx * s, a[1] + dy * s); dx, dy = b[0] - a[0], b[1] - a[1]; d = l1 + l2 - 0.5
    base = atan2(dy, dx); off = acos(max(-1, min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d))))
    best = None
    for sg in (1, -1):
        ang = base + sg * off; m = (a[0] + l1 * cos(ang), a[1] + l1 * sin(ang))
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); sc = (m[0] - mid[0]) * bias[0] + (m[1] - mid[1]) * bias[1]
        if best is None or sc > best[0]: best = (sc, m)
    m = best[1]; return (round(m[0], 1), round(m[1], 1)), (round(b[0], 1), round(b[1], 1))

def toe(k, a, style):
    if style == 'flat': return (a[0] + 20, a[1] + 4)
    if style == 'tip': return (a[0] + 14, a[1] + 10)
    if style == 'up': return (a[0] + 6, a[1] - 19)
    if style == 'back': return (a[0] - 20, a[1] + 4)
    dx, dy = a[0] - k[0], a[1] - k[1]; n = sqrt(dx * dx + dy * dy) or 1
    return (round(a[0] - dy / n * 20, 1), round(a[1] + dx / n * 20, 1))

def body(hip, torso, fF, fB, hF=None, hB=None, kb=(1, 0), eb=(0, 1), sF='flat', sB='flat', headfwd=4, j=None):
    """Side-view figure from targets: feet fF/fB and hands hF/hB (None = no arm)."""
    r = radians(torso); sh = _add(hip, (TO * sin(r), -TO * cos(r)))
    hd = _add(sh, (21 * sin(r) + headfwd * cos(r), -21 * cos(r) + headfwd * sin(r)))
    o = dict(head=hd, sh=sh, hip=hip)
    o['kF'], o['aF'] = ik(hip, fF, TH, SH, kb); o['tF'] = toe(o['kF'], o['aF'], sF)
    o['kB'], o['aB'] = ik(hip, fB, TH, SH, kb); o['tB'] = toe(o['kB'], o['aB'], sB)
    if hF: o['eF'], o['hF'] = ik(sh, hF, UA, FA, eb)
    if hB: o['eB'], o['hB'] = ik(sh, hB, UA, FA, eb)
    return o

def topfig2(cx, cy, face, hands, work=('l', 'r')):
    """Top view. face: direction the chest points (deg, screen coords: -90 = up). hands: (left point, right point)."""
    f = (cos(radians(face)), sin(radians(face))); p = (f[1], -f[0])
    shL = (cx + 28 * p[0], cy + 28 * p[1]); shR = (cx - 28 * p[0], cy - 28 * p[1])
    s = f'<ellipse cx="{cx-20}" cy="{cy+8}" rx="8" ry="14" fill="#4B5260"/><ellipse cx="{cx+20}" cy="{cy+8}" rx="8" ry="14" fill="#4B5260"/>'
    s += ln([shL, shR], G, 16)
    s += ln([shL, hands[0]], L if 'l' in work else G, 8) + ln([shR, hands[1]], L if 'r' in work else G, 8)
    return s + head(cx + 4 * f[0], cy + 4 * f[1], 14)
