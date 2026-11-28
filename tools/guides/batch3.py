from lib2 import *
from lib2 import _add
from math import sin, cos, radians
F = {}
A = ARROW + ground
BAND = '#A3E635'
def S(j, work=()): return side(j, work)
def fromSh(sh, torso): r = radians(torso); return (round(sh[0] - TO * sin(r), 1), round(sh[1] + TO * cos(r), 1))
def bandline(p, q): return f'<line x1="{p[0]}" y1="{p[1]}" x2="{q[0]}" y2="{q[1]}" stroke="{BAND}" stroke-width="4" stroke-linecap="round"/>'
def step(x1, x2, top=186): return f'<rect x="{x1}" y="{top}" width="{x2-x1}" height="{214-top}" rx="3" fill="{DARK}"/>'
def post(x, y1=14, y2=214, w=12): return f'<rect x="{x}" y="{y1}" width="{w}" height="{y2-y1}" fill="{DARK}"/>'
def mid(p, q): return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)

# 1 DB bench press — lying on a bench, head left
def bp(up):
    hip = (206, 138); j = body(hip, -90, (252, 206), (246, 206), kb=(1, -1), sF='flat', sB='flat', headfwd=-4)
    sh = j['sh']
    if up: j['eF'], j['hF'] = (sh[0], sh[1] - 34), (sh[0], sh[1] - 67)
    else: j['eF'], j['hF'] = (sh[0] - 12, sh[1] + 22), (sh[0] - 10, sh[1] - 12)
    return j
b1, b2 = bp(False), bp(True)
F['dbbench'] = [('Dumbbells over the chest, elbows below', A + bench(70, 250, 146) + S(b1, ('armF',)) + db(b1['hF'][0], b1['hF'][1] - 4)),
                ('Press up over the shoulders', A + bench(70, 250, 146) + S(b2, ('armF',)) + db(b2['hF'][0], b2['hF'][1] - 4) + arrow('M280 120 L280 64'))]

# 2 Dips — parallel bars
def dip(low):
    hand = (178, 118); t = 22 if low else 8; sh = (192, 100) if low else (176, 52)
    hip = fromSh(sh, t); j = body(hip, t, (hip[0] - 22, hip[1] + 66), (hip[0] - 30, hip[1] + 60), kb=(1, 0.3), sF='perp', sB='perp')
    eb = (-1, -0.6) if low else (-1, 0)
    j['eF'], j['hF'] = ik(j['sh'], hand, UA, FA, eb); j['eB'], j['hB'] = ik(j['sh'], (hand[0] + 4, hand[1]), UA, FA, eb)
    return j
bars = '<line x1="120" y1="120" x2="250" y2="120" stroke="#8A93A3" stroke-width="7" stroke-linecap="round"/>' + post(126, 120, 214, 8) + post(236, 120, 214, 8)
d1, d2 = dip(False), dip(True)
F['dips'] = [('Arms straight, slight forward lean', A + bars + S(d1, ('armF', 'armB'))),
             ('Lower until the upper arms are level, push up', A + bars + S(d2, ('armF', 'armB')) + arrow('M284 60 L284 120', True))]

# 3 Lateral raise — front view
s, j = FP(170, 124, aL=(8, 6), aR=(8, 6), work=('armL', 'armR'))
l1 = A + s + db(j['hL'][0], j['hL'][1] + 4) + db(j['hR'][0], j['hR'][1] + 4)
s, j = FP(170, 124, aL=(86, 88), aR=(86, 88), work=('armL', 'armR'))
l2 = A + s + db(j['hL'][0] + 4, j['hL'][1]) + db(j['hR'][0] - 4, j['hR'][1]) + arrow('M262 150 Q290 120 288 70')
F['latraise'] = [('Dumbbells at the sides, soft elbows', l1), ('Raise to shoulder height, lead with the elbows', l2)]

# 4 Cable external rotation — front view, right arm works, cable from the athlete's left
def er(out):
    s, j = FP(170, 124, aR=(4, (-82 if not out else 84)), aL=(6, 4), work=('armR',))
    h = j['hR']; return s + post(300, 20, 214, 22) + f'<circle cx="300" cy="{h[1]}" r="6" fill="{EQ}"/>' + cable((300, h[1]), h) + handle(h), h
e1, h1 = er(False); e2, h2 = er(True)
F['extrot'] = [('Elbow tucked, forearm across the body', A + e1 + note(84, 160, 'towel under')),
               ('Rotate the forearm out, slowly back', A + e2 + arrow(f'M{h1[0]-10} {h1[1]+22} Q{(h1[0]+h2[0])/2} {h1[1]+50} {h2[0]+6} {h2[1]+20}'))]

# 5 Copenhagen plank — side plank, top leg on a bench
def cop(up):
    hip = (156, 160) if up else (150, 196); sh = (96, 172) if up else (92, 186)
    tor = -90 + (8 if up else 0)
    j = dict(head=(70, sh[1] - 6), sh=sh, hip=hip)
    j['kF'], j['aF'] = ik(hip, (262, 140), TH, SH, (0, -1)); j['tF'] = (282, 140)
    j['kB'], j['aB'] = ik(hip, (252, 166) if up else (246, 206), TH, SH, (0, 1)); j['tB'] = (j['aB'][0] + 18, j['aB'][1] + 2)
    j['eF'], j['hF'] = (sh[0], 206), (sh[0] + 34, 206)
    j['eB'], j['hB'] = ik(sh, (hip[0] - 10, hip[1] - 14), UA, FA, (0, -1))
    return j
c1, c2 = cop(False), cop(True)
F['copenhagen'] = [('On the forearm, top leg on the bench', A + bench(234, 300, 146) + S(c1)),
                   ('Lift hips and bottom leg, hold', A + bench(234, 300, 146) + S(c2, ('legF', 'legB')) + arrow('M170 206 L170 172'))]

# 6 Single-leg standing calf raise — on a step, dumbbell in hand
def calf(up):
    a = (178, 196 if up else 206); hip = (a[0] - 4, a[1] - 90)
    j = body(hip, 0, a, (hip[0] - 34, hip[1] + 64), hF=(hip[0] + 2, hip[1] + 16), hB=(254, 92), kb=(1, 0), eb=(1, 0.2), sB='perp')
    j['tF'] = (a[0] + 18, 202) if not up else (a[0] + 14, 202)
    return j
k1, k2 = calf(False), calf(True)
F['slcalf'] = [('Ball of the foot on the step, heel low', A + step(176, 236, 204) + post(262) + S(k1, ('legF',)) + db(k1['hF'][0], k1['hF'][1] + 6, False)),
               ('Rise as high as possible, pause 1 s', A + step(176, 236, 204) + post(262) + S(k2, ('legF',)) + db(k2['hF'][0], k2['hF'][1] + 6, False) + arrow('M120 170 L120 140'))]

# 7 Single-leg glute bridge — lying, head left
def slb(up):
    sh = (92, 202); hip = (158, 166) if up else (152, 200)
    j = dict(head=(70, 200), sh=sh, hip=hip)
    j['kF'], j['aF'] = ik(hip, (212, 206), TH, SH, (0, -1)); j['tF'] = (232, 210)
    k = j['kF']; d = (k[0] - hip[0], k[1] - hip[1]); n = (d[0] ** 2 + d[1] ** 2) ** .5
    j['kB'] = k if not up else (round(hip[0] + d[0] / n * TH, 1), round(hip[1] + d[1] / n * TH, 1))
    j['kB'] = (round(hip[0] + d[0] / n * TH, 1), round(hip[1] + d[1] / n * TH, 1))
    j['aB'] = (round(j['kB'][0] + d[0] / n * SH, 1), round(j['kB'][1] + d[1] / n * SH, 1)); j['tB'] = (j['aB'][0] + 8, j['aB'][1] - 16)
    j['eF'], j['hF'] = (118, 210), (148, 210)
    return j
g1, g2 = slb(False), slb(True)
F['slbridge'] = [('Lie down, one foot flat, other leg long', A + S(g1)), ('Drive through the heel, squeeze 2 s', A + S(g2, ('legF',)) + arrow('M170 206 L170 168'))]

# 8 Banded lateral walk — front view, band above the knees
def bw(wide):
    s, j = FP(170 if not wide else 178, 128, lL=((22 if wide else 10), -6), lR=(10, -6), aL=(16, -40), aR=(16, -40), work=('legL',) if wide else ())
    return s + bandline(_add(j['kL'], (0, -10)), _add(j['kR'], (0, -10)))
F['bandwalk'] = [('Band above the knees, quarter squat', A + bw(False)), ('Step out sideways, keep tension', A + bw(True) + arrow('M216 196 L276 196'))]

# 9 Band pull-apart — seen from above
cx, cy = 170, 140
F['pullapart'] = [('Arms long in front, band taut', ARROW + topfig2(cx, cy, -90, ((cx - 16, cy - 76), (cx + 16, cy - 76))) + bandline((cx + 16, cy - 76), (cx - 16, cy - 76)) + ABOVE),
                  ('Pull the band to the chest', ARROW + topfig2(cx, cy, -90, ((cx - 84, cy - 18), (cx + 84, cy - 18))) + bandline((cx + 84, cy - 18), (cx - 84, cy - 18)) + ABOVE + arrow('M200 70 L262 70') + arrow('M140 70 L78 70'))]

# 10 Bayesian cable curl — facing away from a low cable
def bay(up):
    j = P(x=188, lf=(16, 4), lb=(-24, -6), torso=6, ab=(6, 20))
    sh = j['sh']; e = _add(sh, (-12, 31))
    j['eF'] = e; j['hF'] = _add(e, (24, -24) if up else (-10, 32))
    return j
y1, y2 = bay(False), bay(True)
col = column(40, 196)
F['bayesian'] = [('Face away, arm pulled behind the body', A + col + cable((40, 196), y1['hF']) + S(y1, ('armF',)) + handle(y1['hF'])),
                 ('Curl forward and up, elbow stays back', A + col + cable((40, 196), y2['hF']) + S(y2, ('armF',)) + handle(y2['hF']) + arrow('M232 140 Q250 110 226 84'))]

# 11 Leg swings — hand on a wall
def sw(fwd):
    j = P(x=176, ground_leg='B', lb=(0, 0), lf=((62, 58) if fwd else (-40, -44)), af=(70, 80), ab=(70, 80), footF='perp')
    return j
s1, s2 = sw(False), sw(True)
F['legswing'] = [('Hand on the wall, swing back', A + post(290) + S(s1, ('legF',))), ('Swing forward, relaxed, bigger each time', A + post(290) + S(s2, ('legF',)) + arrow('M120 196 Q170 230 236 150', True))]

# 12 Hip 90/90 — seen from above
def h90(m):
    cx, cy = 170, 120; sgn = 1 if m else -1
    s = f'<ellipse cx="{cx}" cy="{cy}" rx="22" ry="30" fill="#4B5260"/>'
    hipF, hipB = (cx + sgn * 12, cy + 18), (cx - sgn * 12, cy + 18)
    kF = (cx + sgn * 56, cy + 52); aF = (cx - sgn * 4, cy + 84); kB = (cx - sgn * 60, cy + 26); aB = (cx - sgn * 60, cy - 30)
    s += ln([hipF, kF, aF], L) + ln([hipB, kB, aB], G) + ln([(cx - 24, cy - 6), (cx + 24, cy - 6)], G, 16) + head(cx, cy - 8, 14)
    return s
def h90front():
    hc = (170, 196); neck = (170, 132)
    s = ln([(150, 134), (190, 134)], G, 9) + ln([neck, hc]) + head(170, 110)
    s += ln([(161, 198), (118, 204), (200, 208)], L) + ln([(200, 208), (212, 208)], L, 8)  # front leg: knee out, shin across
    s += ln([(179, 198), (232, 204), (246, 192)], G) + ln([(246, 192), (252, 182)], G, 8)  # back leg: thigh out to the side, shin back
    s += ln([(150, 134), (138, 168), (132, 200)], G, 8) + ln([(190, 134), (204, 168), (214, 196)], G, 8)
    return s
F['hip9090'] = [('Seen from the front: tall chest, front shin across', A + h90front() + note(76, 196, 'front shin')),
                ('Both knees at 90° (from above)', ARROW + h90(True) + ABOVE),
                ('Turn both knees to the other side, no hands', ARROW + h90(False) + ABOVE + arrow('M120 30 Q170 4 220 30', True))]

# 13 Thoracic rotation — on all fours, hand behind the head
def thr(up):
    hip, sh = (120, 140), (190, 140)
    j = dict(head=(214, 136), sh=sh, hip=hip, kF=(122, 200), aF=(76, 204), tF=(70, 210), kB=(118, 200), aB=(72, 204), tB=(66, 210))
    j['eB'], j['hB'] = (sh[0], 173), (sh[0], 206)
    j['eF'], j['hF'] = ((198, 82), (214, 120)) if up else ((180, 180), (210, 150))
    return j
t1, t2 = thr(False), thr(True)
F['thoracic'] = [('Hand behind the head, elbow down to the other hand', A + S(t1, ('armF',))), ('Open the elbow up to the ceiling', A + S(t2, ('armF',)) + arrow('M246 160 Q262 110 230 70'))]

# 14 Ankle wall drill — half-kneeling facing the wall
def aw(fwd):
    hip = (206, 150) if not fwd else (222, 152)
    j = body(hip, 2, (262, 206), (150, 206), hF=(296, 110), hB=(294, 120), kb=(1, -0.2), sB='back')
    j['kB'], j['aB'] = ik(hip, (174, 206), TH, SH, (0, 1)); j['aB'] = (176, 204); j['tB'] = (136, 208)
    return j
w1, w2 = aw(False), aw(True)
F['anklewall'] = [('Half-kneel, front foot a hand away from the wall', A + post(304) + S(w1, ('legF',))),
                  ('Knee to the wall, heel stays down', A + post(304) + S(w2, ('legF',)) + arrow('M240 140 L280 140'))]

# 15 Couch stretch — back shin up the wall
def couch(up):
    j = dict()
    hip = (98, 150) if up else (104, 156); t = 0 if up else 34
    r = radians(t); sh = _add(hip, (TO * sin(r), -TO * cos(r)))
    j.update(head=_add(sh, (21 * sin(r) + 4, -21 * cos(r))), sh=sh, hip=hip)
    j['kB'] = (70, 200); j['aB'] = (52, 156); j['tB'] = (50, 134)
    j['kF'], j['aF'] = ik(hip, (172, 206), TH, SH, (1, -1)); j['tF'] = (192, 210)
    j['eF'], j['hF'] = ik(sh, (hip[0] + 6, hip[1] + 4) if up else (j['kF'][0], j['kF'][1] - 6), UA, FA, (1, 0))
    return j
u1, u2 = couch(False), couch(True)
F['couch'] = [('Back knee at the wall, shin up the wall', A + post(30) + S(u1, ('legB',))), ('Squeeze the glute, chest tall', A + post(30) + S(u2, ('legB',)) + arrow('M170 60 L130 60'))]

# 16 Doorframe pec stretch — forearm on the frame, step through
def door(thr):
    j = P(x=(176 if not thr else 196), lf=((10, -4) if not thr else (34, 6)), lb=((-6, 4) if not thr else (-24, -6)), torso=(2 if not thr else 8), af=(-90, 180), ab=(10, 30))
    return j, j['eF'][0]
(dd1, x1), (dd2, x2) = door(False), door(True)
F['doorpec'] = [('Forearm on the frame, elbow at shoulder height', A + post(x1 - 6, 14, 214, 10) + S(dd1, ('armF',))),
                ('Step through until the chest stretches', A + post(x2 - 6, 14, 214, 10) + S(dd2, ('armF',)) + arrow('M240 196 L280 196'))]

# 17 Sleeper stretch — lying on the side, seen from the front
def sleeper(down):
    sh, hip = (110, 196), (180, 196)
    j = dict(head=(84, 190), sh=sh, hip=hip, kF=(222, 176), aF=(262, 200), tF=(268, 210), kB=(220, 184), aB=(256, 204), tB=(262, 212))
    fa = (sh[0], sh[1] - 34) if not down else (sh[0] + 28, sh[1] - 18)
    j['eF'], j['hF'] = sh, fa
    j['eB'], j['hB'] = (150, 150), (fa[0] + 4, fa[1] - 2)
    return j
q1, q2 = sleeper(False), sleeper(True)
F['sleeper'] = [('Lie on the side, forearm up, elbow at 90°', A + S(q1, ('armF',))), ('Top hand presses the forearm down gently', A + S(q2, ('armF',)) + arrow('M106 140 Q140 146 146 172'))]

# 18 Low lateral shuffle — front view
def shuf(dx, wide):
    s, j = FP(170 + dx, 146, lL=(40 if wide else 20, -24 if wide else -10), lR=(40 if wide else 20, -24 if wide else -10), aL=(26, -30), aR=(26, -30))
    return s
F['lowshuffle'] = [('Low stance, feet wide', A + shuf(-40, True)), ('Shuffle sideways, feet never cross', A + shuf(40, False) + arrow('M110 26 L230 26'))]

# 19 World's greatest stretch — long lunge
def wgs(up):
    j = body((150, 160), 64, (232, 206), (66, 204), hF=(222, 206), hB=None, kb=(1, -0.4), sB='tip')
    j['kB'], j['aB'] = ik((150, 160), (66, 202), TH, SH, (0, 1)); j['tB'] = (52, 210)
    j['eF'], j['hF'] = ik(j['sh'], (j['sh'][0] + 2, j['sh'][1] - 66) if up else (226, 196), UA, FA, (0, 1) if not up else (1, 0))
    j['eB'], j['hB'] = ik(j['sh'], (214, 206), UA, FA, (-1, 0))
    return j
v1, v2 = wgs(False), wgs(True)
F['wgs'] = [('Long lunge, elbow down to the front ankle', A + S(v1, ('armF',))), ('Rotate and reach the arm to the ceiling', A + S(v2, ('armF',)) + arrow('M262 150 Q280 90 236 50'))]

# 20 Pigeon stretch
def pig(fold):
    hip = (150, 180); t = 10 if not fold else 70
    r = radians(t); sh = _add(hip, (TO * sin(r), -TO * cos(r)))
    j = dict(head=_add(sh, (21 * sin(r) + 4 * cos(r), -21 * cos(r) + 4 * sin(r))), sh=sh, hip=hip)
    j['kF'], j['aF'], j['tF'] = (194, 198), (164, 206), (150, 208)
    j['kB'], j['aB'], j['tB'] = (104, 206), (60, 206), (42, 208)
    j['eF'], j['hF'] = ik(sh, (sh[0] + 30, 206) if fold else (sh[0] + 10, 206), UA, FA, (1, 0))
    return j
p1, p2 = pig(False), pig(True)
F['pigeon'] = [('Front shin across, back leg long', A + S(p1, ('legF',))), ('Fold forward over the front leg, breathe', A + S(p2, ('legF',)) + arrow('M196 80 Q240 96 248 140'))]
