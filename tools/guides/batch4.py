from lib2 import *
from lib2 import _add
from math import sin, cos, radians
F = {}
A = ARROW + ground
def S(j, work=()): return side(j, work)
def post(x, y1=14, y2=214, w=12): return f'<rect x="{x}" y="{y1}" width="{w}" height="{y2-y1}" fill="{DARK}"/>'
def box(x1, x2, top): return f'<rect x="{x1}" y="{top}" width="{x2-x1}" height="{214-top}" rx="4" fill="{DARK}"/>'
def seat(x1, x2, y, back=None):
    s = f'<rect x="{x1}" y="{y}" width="{x2-x1}" height="12" rx="4" fill="{EQ}"/><rect x="{(x1+x2)//2-4}" y="{y+12}" width="8" height="{214-y-12}" fill="#4B5260"/>'
    if back: s += f'<rect x="{back[0]}" y="{back[1]}" width="12" height="{y-back[1]+6}" rx="4" fill="{EQ}"/>'
    return s
def pad(p, r=9): return f'<circle cx="{p[0]}" cy="{p[1]}" r="{r}" fill="{EQ}"/>'
def kb(p): return f'<circle cx="{p[0]}" cy="{p[1]+12}" r="12" fill="#4B5260" stroke="{MID}" stroke-width="2"/><path d="M{p[0]-7} {p[1]+4} Q{p[0]} {p[1]-8} {p[0]+7} {p[1]+4}" fill="none" stroke="{MID}" stroke-width="3"/>'
def barbell(p): return plate(p[0], p[1], 24)
def rack(sh): return plate(sh[0] + 18, sh[1] + 6, 15)  # bar resting on the front of the shoulders
def scaled(svg, k, cx=170, gy=214): return f'<g transform="translate({cx*(1-k):.1f} {gy*(1-k):.1f}) scale({k})">{svg}</g>'
def squatpose(hip, torso, x=176):
    return body(hip, torso, (x, 206), (x - 6, 206), kb=(1, -0.2))

# 1 Front squat — bar on the front of the shoulders, elbows high
def fs(down):
    j = squatpose((150, 150) if down else (170, 116), 18 if down else 2)
    sh = j['sh']; j['eF'], j['hF'] = _add(sh, (30, 6)), _add(sh, (12, -6)); j['eB'], j['hB'] = _add(sh, (28, 8)), _add(sh, (10, -4))
    return j
a1, a2 = fs(False), fs(True)
F['frontsquat'] = [('Bar on the front of the shoulders, elbows high', A + S(a1) + rack(a1['sh'])),
                   ('Squat down with an upright chest', A + S(a2, ('legF',)) + rack(a2['sh']) + arrow('M262 70 L262 140', True))]

# 2 Hack squat — back on an angled pad
def hack(down):
    hip = (148, 154) if down else (160, 120); t = -18
    j = body(hip, t, (196, 192), (190, 192), kb=(1, -0.3), hF=None)
    j['eF'], j['hF'] = ik(j['sh'], _add(j['sh'], (10, -6)), UA, FA, (1, 0.4))
    return j
padline = '<line x1="108" y1="28" x2="150" y2="156" stroke="#4B5260" stroke-width="12" stroke-linecap="round"/><rect x="160" y="196" width="90" height="10" rx="3" fill="#4B5260"/>'
h1, h2 = hack(False), hack(True)
F['hacksquat'] = [('Back on the pad, shoulders under the supports', A + padline + S(h1)), ('Lower past parallel, push back up', A + padline + S(h2, ('legF',)) + arrow('M270 80 L270 150', True))]

# 3 Leg extension — seated machine
def lext(up):
    hip = (150, 140); j = dict(head=(144, 52), sh=(146, 74), hip=hip)
    j['kF'] = (196, 140); j['aF'] = (240, 128) if up else (200, 186); j['tF'] = (256, 116) if up else (220, 190)
    j['kB'], j['aB'], j['tB'] = j['kF'], j['aF'], j['tF']
    j['eF'], j['hF'] = (160, 106), (180, 134)
    return j
e1, e2 = lext(False), lext(True)
mach = seat(110, 200, 146, (110, 60))
F['legext'] = [('Pad on the lower shins, knees at the seat edge', A + mach + S(e1) + pad(_add(e1['aF'], (2, 2)))), ('Straighten the legs, lower slowly', A + mach + S(e2, ('legF',)) + pad(_add(e2['aF'], (2, -6))) + arrow('M230 190 Q262 170 262 130'))]

# 4 Lying leg curl — face down
def lcurl(up):
    j = dict(head=(270, 128), sh=(246, 138), hip=(178, 140))
    j['kF'] = (132, 140); j['aF'] = (124, 96) if up else (86, 140); j['tF'] = (112, 86) if up else (74, 128)
    j['kB'], j['aB'], j['tB'] = j['kF'], j['aF'], j['tF']; j['eF'], j['hF'] = (250, 160), (276, 152)
    return j
bench1 = bench(90, 290, 150)
c1, c2 = lcurl(False), lcurl(True)
F['lyingcurl'] = [('Face down, pad just above the heels', A + bench1 + S(c1) + pad(_add(c1['aF'], (-2, -10)))), ('Curl the heels to the glutes', A + bench1 + S(c2, ('legF',)) + pad(_add(c2['aF'], (-12, -4))) + arrow('M80 120 Q86 80 116 70'))]

# 5 Seated leg curl
def scurl(down):
    hip = (150, 140); j = dict(head=(144, 52), sh=(146, 74), hip=hip, kF=(196, 140))
    j['aF'] = (222, 182) if down else (240, 140); j['tF'] = (238, 194) if down else (250, 124)
    j['kB'], j['aB'], j['tB'] = j['kF'], j['aF'], j['tF']; j['eF'], j['hF'] = (166, 104), (190, 120)
    return j
s1, s2 = scurl(False), scurl(True)
F['seatedcurl'] = [('Legs long on the pad, thigh pad locked', A + mach + S(s1) + pad(_add(s1['aF'], (0, 10)))), ('Curl the legs down and back', A + mach + S(s2, ('legF',)) + pad(_add(s2['aF'], (-10, 6))) + arrow('M262 130 Q270 170 240 196'))]

# 6 Romanian deadlift
def rdl(down):
    hip = (150, 112) if down else (170, 116); t = 76 if down else 2
    j = body(hip, t, (182, 206), (176, 206), kb=(1, 0))
    j['eF'], j['hF'] = ik(j['sh'], (j['sh'][0] + 4, (178 if down else 150)), UA, FA, (0, 1)); return j
r1, r2 = rdl(False), rdl(True)
F['bbrdl'] = [('Bar at the thighs, knees soft', A + S(r1) + barbell(r1['hF'])), ('Hips back, bar slides down the legs, flat back', A + S(r2, ('legF',)) + barbell(r2['hF']) + arrow('M100 100 L60 100'))]

# 7 Walking lunge
w1 = P(x=176, lf=(4, -2), lb=(-4, 2), af=(2, 0), ab=(-2, 0))
w2 = body((156, 150), 4, (226, 206), (96, 204), kb=(1, 0.2), sB='tip')
w2['kB'], w2['aB'] = ik((156, 150), (96, 202), TH, SH, (0, 1)); w2['tB'] = (82, 210)
w2['eF'], w2['hF'] = ik(w2['sh'], (w2['sh'][0] + 4, w2['sh'][1] + 66), UA, FA, (0, 1))
F['walklunge'] = [('Stand tall, dumbbells at the sides', A + S(w1) + db(w1['hF'][0], w1['hF'][1] + 6, False)),
                  ('Step forward, back knee near the floor', A + S(w2, ('legF',)) + db(w2['hF'][0], w2['hF'][1] + 6, False) + arrow('M190 120 L250 120'))]

# 8 Step-up
def su(up):
    if up: j = P(x=214, ground_y=182, lf=(2, -2), lb=(-6, 6), af=(2, 0), ab=(-2, 0))
    else:
        j = body((150, 126), 6, (214, 180), (140, 206), kb=(1, -0.3)); j['eF'], j['hF'] = ik(j['sh'], (j['sh'][0] + 4, j['sh'][1] + 66), UA, FA, (0, 1))
    return j
u1, u2 = su(False), su(True)
F['stepup'] = [('One foot on the box', A + scaled(box(186, 290, 186) + S(u1, ('legF',)) + db(u1['hF'][0], u1['hF'][1] + 6, False), 0.85)),
               ('Drive through the top foot to stand on the box', A + scaled(box(186, 290, 186) + S(u2, ('legF',)) + db(u2['hF'][0], u2['hF'][1] + 6, False), 0.85) + arrow('M120 140 L120 90'))]

# 9 Nordic curl — kneeling, ankles held
def nord(lean):
    k = (170, 204); t = 50 if lean else 0
    r = radians(t); hip = _add(k, (TH * sin(r), -TH * cos(r))); sh = _add(hip, (TO * sin(r), -TO * cos(r)))
    j = dict(head=_add(sh, (21 * sin(r) + 4 * cos(r), -21 * cos(r) + 4 * sin(r))), sh=sh, hip=hip, kF=k, aF=(124, 206), tF=(110, 196), kB=k, aB=(124, 206), tB=(110, 196))
    j['eF'], j['hF'] = ik(sh, _add(sh, (24, 30)) if lean else _add(sh, (10, 50)), UA, FA, (0, 1))
    return j
n1, n2 = nord(False), nord(True)
holder = '<rect x="96" y="186" width="26" height="12" rx="4" fill="#4B5260"/>'
F['nordic'] = [('Kneel tall, ankles held down', A + holder + S(n1)), ('Lower as slowly as possible, body straight', A + holder + S(n2, ('legF',)) + arrow('M206 60 Q260 90 272 150'))]

# 10 Hip thrust — upper back on a bench, bar on the hips
def ht(up):
    hip = (178, 150) if up else (172, 190); sh = (110, 142)
    j = dict(head=(90, 136), sh=sh, hip=hip)
    j['kF'], j['aF'] = ik(hip, (236, 206), TH, SH, (1, -1)); j['tF'] = (256, 210); j['kB'], j['aB'], j['tB'] = j['kF'], j['aF'], j['tF']
    j['eF'], j['hF'] = ik(sh, (hip[0] - 6, hip[1] - 12), UA, FA, (0, 1)); return j
t1, t2 = ht(False), ht(True)
F['hipthrust'] = [('Upper back on the bench, bar on the hips', A + bench(40, 120, 150) + S(t1) + barbell((t1['hip'][0], t1['hip'][1] - 16))),
                  ('Drive the hips up until flat, squeeze', A + bench(40, 120, 150) + S(t2, ('legF',)) + barbell((t2['hip'][0], t2['hip'][1] - 16)) + arrow('M286 196 L286 140'))]

# 11 Glute bridge — on the floor
def gb(up):
    hip = (170, 170) if up else (166, 200); sh = (100, 202)
    j = dict(head=(78, 200), sh=sh, hip=hip)
    j['kF'], j['aF'] = ik(hip, (226, 206), TH, SH, (1, -1)); j['tF'] = (246, 210); j['kB'], j['aB'], j['tB'] = j['kF'], j['aF'], j['tF']
    j['eF'], j['hF'] = ik(sh, (hip[0] - 4, hip[1] - 12), UA, FA, (0, 1)); return j
g1, g2 = gb(False), gb(True)
F['glutebridge'] = [('Lie down, knees bent, bar on the hips', A + S(g1) + barbell((g1['hip'][0], g1['hip'][1] - 16))),
                    ('Push the hips up, squeeze the glutes', A + S(g2, ('legF',)) + barbell((g2['hip'][0], g2['hip'][1] - 16)) + arrow('M280 200 L280 150'))]

# 12-13 Hip abduction / adduction — front view, seated machine
def hipm(out, work):
    s, j = FP(170, 150, lL=((64, 0) if out else (14, 0)), lR=((64, 0) if out else (14, 0)), aL=(30, 10), aR=(30, 10), work=work)
    return s, j
def hipscene(out, work, pads_out):
    s, j = hipm(out, work)
    off = 14 if pads_out else -14
    return '<rect x="110" y="152" width="120" height="12" rx="4" fill="#4B5260"/>' + s + pad(_add(j['kL'], (off, 0)), 8) + pad(_add(j['kR'], (-off, 0)), 8)
F['abduction'] = [('Pads on the outside of the knees', A + hipscene(False, (), True)), ('Push the knees out, return slowly', A + hipscene(True, ('legL', 'legR'), True) + arrow('M240 130 L290 130') + arrow('M100 130 L50 130'))]
F['adduction'] = [('Pads on the inside of the knees', A + hipscene(True, (), False)), ('Squeeze the knees together', A + hipscene(False, ('legL', 'legR'), False) + arrow('M290 130 L240 130') + arrow('M50 130 L100 130'))]

# 14 Cable glute kickback
def kbk(back):
    j = body((170, 116), 28, (196, 206), (150, 196) if not back else (96, 150), kb=(1, 0) if not back else (0, 1), hF=(250, 90), hB=(248, 96), sB='perp')
    return j
q1, q2 = kbk(False), kbk(True)
colk = column(30, 196)
F['kickbackc'] = [('Strap on the ankle, hands on the frame', A + colk + post(256) + cable((30, 196), q1['aB']) + S(q1, ('legB',))),
                  ('Kick back and up, squeeze the glute', A + colk + post(256) + cable((30, 196), q2['aB']) + S(q2, ('legB',)) + arrow('M120 180 Q90 160 86 120'))]

# 15 Standing calf raise — both feet on the step
def cs(up):
    a = (176, 196 if up else 206); hip = (a[0] - 4, a[1] - 90)
    j = body(hip, 0, a, (a[0] - 4, a[1]), kb=(1, 0)); j['tF'] = (a[0] + 14, 202) if up else (a[0] + 18, 202); j['tB'] = j['tF']
    j['eF'], j['hF'] = ik(j['sh'], _add(j['sh'], (6, -4)), UA, FA, (1, 0.5)); return j
v1, v2 = cs(False), cs(True)
F['calfstand'] = [('Balls of the feet on the step, heels low', A + box(170, 240, 204) + S(v1) + f'<rect x="{v1["sh"][0]-20}" y="{v1["sh"][1]-12}" width="40" height="10" rx="4" fill="{EQ}"/>'),
                  ('Rise as high as possible, pause', A + box(170, 240, 204) + S(v2, ('legF',)) + f'<rect x="{v2["sh"][0]-20}" y="{v2["sh"][1]-12}" width="40" height="10" rx="4" fill="{EQ}"/>' + arrow('M110 170 L110 130'))]

# 16 Seated calf raise
def csd(up):
    j = dict(head=(144, 52), sh=(146, 74), hip=(150, 140), kF=(196, 140))
    j['aF'] = (198, 182 if up else 190); j['tF'] = (216, 196) if not up else (214, 196); j['kB'], j['aB'], j['tB'] = j['kF'], j['aF'], j['tF']
    j['eF'], j['hF'] = (170, 108), (196, 124)
    return j
x1, x2 = csd(False), csd(True)
cpad = lambda j: f'<rect x="170" y="{j["kF"][1]-16}" width="50" height="10" rx="4" fill="{EQ}"/>'
F['calfseated'] = [('Pad on the thighs, heels low', A + seat(110, 180, 146) + box(196, 240, 196) + S(x1) + cpad(x1)), ('Raise the heels as high as possible', A + seat(110, 180, 146) + box(196, 240, 196) + S(x2, ('legF',)) + cpad(x2) + arrow('M270 180 L270 140'))]

# 17 Kettlebell swing
def sw(top):
    if top: j = P(x=176, lf=(2, -2), lb=(-4, 2), af=(88, 88), ab=(86, 86)); hb = j['hF']
    else:
        j = body((140, 128), 62, (180, 206), (174, 206), kb=(1, -0.2)); j['eF'], j['hF'] = ik(j['sh'], (168, 170), UA, FA, (0, 1)); hb = j['hF']
    return j, hb
(k1, kb1), (k2, kb2) = sw(False), sw(True)
F['kbswing'] = [('Hinge, kettlebell between the legs', A + S(k1, ('legF',)) + kb(kb1)), ('Snap the hips, bell to chest height', A + S(k2, ('legF',)) + kb(kb2) + arrow('M150 180 Q200 190 250 120'))]

# 18 Box jump
b1 = body((150, 140), 34, (176, 206), (170, 206), kb=(1, -0.2), hF=(120, 160), hB=(116, 156))
b2 = body((236, 104), 24, (262, 150), (256, 150), kb=(1, -0.2), hF=(276, 96), hB=(272, 100))
F['boxjump'] = [('Quarter squat, arms back', A + box(220, 320, 154) + S(b1, ('legF',))), ('Jump and land softly on the box', A + box(220, 320, 154) + S(b2, ('legF',)) + arrow('M150 80 Q190 20 228 60'))]

# 19 Power clean
pc1 = body((136, 140), 50, (176, 206), (170, 206), kb=(1, -0.2)); pc1['eF'], pc1['hF'] = ik(pc1['sh'], (178, 184), UA, FA, (0, 1))
pc2 = body((160, 128), 10, (182, 206), (176, 206), kb=(1, -0.2)); s2 = pc2['sh']; pc2['eF'], pc2['hF'] = _add(s2, (30, 6)), _add(s2, (12, -6))
F['powerclean'] = [('Bar over mid-foot, hips back, flat back', A + S(pc1) + barbell(pc1['hF'])), ('Extend fast, catch on the shoulders', A + S(pc2, ('legF',)) + rack(s2) + arrow('M240 190 L240 80'))]

# 20 Push press
pp1 = body((168, 128), 4, (180, 206), (174, 206), kb=(1, -0.2)); s1 = pp1['sh']; pp1['eF'], pp1['hF'] = _add(s1, (30, 6)), _add(s1, (12, -6))
pp2 = P(x=178, lf=(2, -2), lb=(-4, 2), af=(178, 180), ab=(176, 180))
F['pushpress'] = [('Bar on the shoulders, short dip of the knees', A + scaled(S(pp1, ('legF',)) + rack(s1), 0.8)), ('Drive up and press overhead', A + scaled(S(pp2, ('armF',)) + plate(pp2['hF'][0], pp2['hF'][1], 20), 0.8) + arrow('M250 120 L250 50'))]
