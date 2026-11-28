from lib2 import *
from lib2 import _add
from math import sin, cos, radians
from batch4 import post, box, seat, pad, barbell, rack, scaled
F = {}
FEET = txt(170, 222, 'seen from the feet, lying on a bench', '#6B7383', size=12)
A = ARROW + ground
def S(j, work=()): return side(j, work)
def stand(**kw): return P(x=176, lf=(3, -3), lb=(-5, 3), **kw)
def lying(arm):
    hip = (206, 138); j = body(hip, -90, (252, 206), (246, 206), kb=(1, -1), headfwd=-4); sh = j['sh']
    j['eF'], j['hF'] = arm(sh); return j

# Bench press (barbell)
b1 = lying(lambda sh: ((sh[0] - 12, sh[1] + 22), (sh[0] - 8, sh[1] - 12))); b2 = lying(lambda sh: ((sh[0], sh[1] - 34), (sh[0], sh[1] - 67)))
F['bench'] = [('Bar to the lower chest, shoulder blades pinned', A + bench(70, 250, 146) + S(b1, ('armF',)) + plate(b1['hF'][0], b1['hF'][1], 13)), ('Press up over the shoulders', A + bench(70, 250, 146) + S(b2, ('armF',)) + plate(b2['hF'][0], b2['hF'][1], 13) + arrow('M280 120 L280 64'))]

# Incline DB press — bench at 30°
def inc(up):
    j = dict(head=(110, 66), sh=(124, 84), hip=(170, 138)); j['kF'], j['aF'], j['tF'] = (212, 150), (214, 196), (234, 204); j['kB'], j['aB'], j['tB'] = j['kF'], j['aF'], j['tF']
    if up: j['eF'], j['hF'] = (138, 54), (150, 22)
    else: j['eF'], j['hF'] = (110, 108), (124, 76)
    return j
i1, i2 = inc(False), inc(True)
ib = '<path d="M84 70 L170 150 L180 140 L96 60 Z" fill="#4B5260"/><rect x="150" y="150" width="60" height="10" rx="3" fill="#4B5260"/><rect x="170" y="160" width="8" height="54" fill="#4B5260"/>'
F['inclinedb'] = [('Bench at 30°, dumbbells at chest level', A + ib + S(i1, ('armF',)) + dbe(*i1['hF'])), ('Press up until the arms are straight', A + ib + S(i2, ('armF',)) + dbe(*i2['hF']) + arrow('M220 90 L220 40'))]

# Chest press machine
def cpm(out):
    j = dict(head=(124, 64), sh=(130, 86), hip=(126, 152)); j['kF'], j['aF'], j['tF'] = (172, 156), (176, 200), (196, 206); j['kB'], j['aB'], j['tB'] = j['kF'], j['aF'], j['tF']
    j['eF'], j['hF'] = ((150, 112), (178, 92)) if not out else ((164, 92), (198, 90)); return j
m1, m2 = cpm(False), cpm(True)
cm = seat(90, 150, 158, (90, 60))
F['chestpress'] = [('Handles at mid-chest, back on the pad', A + cm + S(m1, ('armF',)) + handle(m1['hF'])), ('Press forward until the arms are almost straight', A + cm + S(m2, ('armF',)) + handle(m2['hF']) + arrow('M216 70 L262 70'))]

# Cable fly — seen from above
cx, cy = 170, 140
F['fly'] = [('Arms open wide, slight bend in the elbows', ARROW + topfig2(cx, cy, -90, ((cx - 92, cy - 20), (cx + 92, cy - 20))) + cable((22, cy - 20), (cx - 92, cy - 20)) + cable((318, cy - 20), (cx + 92, cy - 20)) + post(10, cy - 30, cy - 10, 12) + post(318, cy - 30, cy - 10, 12) + ABOVE),
            ('Bring the hands together in front of the chest', ARROW + topfig2(cx, cy, -90, ((cx - 10, cy - 80), (cx + 10, cy - 80))) + cable((22, cy - 20), (cx - 10, cy - 80)) + cable((318, cy - 20), (cx + 10, cy - 80)) + post(10, cy - 30, cy - 10, 12) + post(318, cy - 30, cy - 10, 12) + ABOVE + arrow('M84 90 Q120 50 150 50') + arrow('M256 90 Q220 50 190 50'))]
F['dbfly'] = [('Lying on a bench, arms open wide, palms facing each other', ARROW + topfig2(cx, cy, -90, ((cx - 92, cy - 4), (cx + 92, cy - 4))) + dbe(cx - 92, cy - 4) + dbe(cx + 92, cy - 4) + FEET),
              ('Bring the dumbbells together over the chest', ARROW + topfig2(cx, cy, -90, ((cx - 12, cy - 78), (cx + 12, cy - 78))) + dbe(cx - 14, cy - 80) + dbe(cx + 14, cy - 80) + FEET + arrow('M84 100 Q110 60 140 54') + arrow('M256 100 Q230 60 200 54'))]

# Overhead press / seated DB press / Arnold / push-type overhead (front view, scaled to fit)
def ohp_front(up, work=('armL', 'armR')):
    s, j = FP(170, 132, aL=((40, 150) if not up else (170, 178)), aR=((40, 150) if not up else (170, 178)), work=work)
    return s, j
s, j = ohp_front(False); o1 = scaled(s + f'<line x1="{j["hR"][0]-20}" y1="{j["hR"][1]}" x2="{j["hL"][0]+20}" y2="{j["hL"][1]}" stroke="{MID}" stroke-width="6" stroke-linecap="round"/>', 0.82)
s, j = ohp_front(True); o2 = scaled(s + f'<line x1="{j["hR"][0]-20}" y1="{j["hR"][1]}" x2="{j["hL"][0]+20}" y2="{j["hL"][1]}" stroke="{MID}" stroke-width="6" stroke-linecap="round"/>', 0.82)
F['ohp'] = [('Bar on the front of the shoulders, glutes tight', A + o1), ('Press straight overhead, lock out', A + o2 + arrow('M262 120 L262 50'))]
def seatedpress(up, arnold=False):
    s, j = FP(170, 168, lL=(80, 0), lR=(80, 0), aL=((40, 150) if not up else (168, 178)), aR=((40, 150) if not up else (168, 178)), work=('armL', 'armR'))
    d = db(j['hL'][0], j['hL'][1]) + db(j['hR'][0], j['hR'][1])
    return scaled(seat(120, 220, 172, (164, 60)) + s + d, 0.9)
F['dbshoulder'] = [('Seated tall, dumbbells at shoulder height', A + seatedpress(False)), ('Press overhead until the arms are straight', A + seatedpress(True) + arrow('M262 120 L262 50'))]
F['arnold'] = [('Dumbbells in front of the shoulders, palms facing you', A + seatedpress(False) + note(70, 40, 'palms in')), ('Turn the palms out as you press overhead', A + seatedpress(True) + arrow('M262 120 L262 50') + note(70, 40, 'palms out'))]

# Cable lateral raise — front view, one arm
def clr(up):
    s, j = FP(170, 124, aL=((84, 86) if up else (-14, -10)), aR=(10, 4), work=('armL',))
    h = j['hL']; return s + column(40, 196) + cable((40, 196), h) + handle(h)
F['cablelat'] = [('Side-on to the low cable, handle in the far hand', A + clr(False)), ('Raise the arm out to shoulder height', A + clr(True) + arrow('M262 150 Q290 120 288 90'))]

# Front raise / rear delt fly / upright row
fr1 = stand(af=(4, 2), ab=(-4, 0)); fr2 = stand(af=(90, 90), ab=(-4, 0))
F['frontraise'] = [('Dumbbells in front of the thighs', A + S(fr1, ('armF',)) + dbe(fr1['hF'][0], fr1['hF'][1] + 4)), ('Raise straight ahead to shoulder height', A + S(fr2, ('armF',)) + dbe(fr2['hF'][0] + 4, fr2['hF'][1]) + arrow('M250 170 Q276 140 270 100'))]
rd1 = body((150, 122), 62, (182, 206), (176, 206), kb=(1, 0)); rd1['eF'], rd1['hF'] = ik(rd1['sh'], (rd1['sh'][0] + 2, rd1['sh'][1] + 60), UA, FA, (1, 0))
cx2 = 170
F['reardelt'] = [('Hinge forward, dumbbells under the shoulders', A + S(rd1, ('armF',)) + db(rd1['hF'][0], rd1['hF'][1] + 4)),
                 ('Open the arms out to the sides (from above)', ARROW + topfig2(cx2, 120, 90, ((cx2 - 86, 126), (cx2 + 86, 126))) + db(cx2 - 88, 126, False) + db(cx2 + 88, 126, False) + ABOVE + arrow('M140 150 L80 150') + arrow('M200 150 L260 150'))]
s, j = FP(170, 124, aL=(10, 4), aR=(10, 4), work=('armL', 'armR'))
ur1 = s + f'<line x1="{j["hR"][0]-6}" y1="{j["hR"][1]}" x2="{j["hL"][0]+6}" y2="{j["hL"][1]}" stroke="{MID}" stroke-width="6" stroke-linecap="round"/>'
s, j = FP(170, 124, aL=(100, -40), aR=(100, -40), work=('armL', 'armR'))
ur2 = s + f'<line x1="{j["hR"][0]-6}" y1="{j["hR"][1]}" x2="{j["hL"][0]+6}" y2="{j["hL"][1]}" stroke="{MID}" stroke-width="6" stroke-linecap="round"/>'
F['uprow'] = [('Bar in front of the thighs', A + ur1), ('Pull up along the body, elbows lead', A + ur2 + arrow('M262 160 L262 100'))]

# DB overhead extension — seated, one dumbbell with both hands
def dbo(up):
    j = dict(head=(150, 66), sh=(148, 88), hip=(142, 156)); j['kF'], j['aF'], j['tF'] = (188, 158), (190, 204), (210, 208); j['kB'], j['aB'], j['tB'] = j['kF'], j['aF'], j['tF']
    j['eF'] = (160, 56); j['hF'] = (164, 22) if up else (132, 62); return j
d1, d2 = dbo(False), dbo(True)
F['dbohext'] = [('Seated, dumbbell lowered behind the head', A + seat(110, 180, 158) + S(d1, ('armF',)) + db(*d1['hF'], False)), ('Extend the arms overhead', A + seat(110, 180, 158) + S(d2, ('armF',)) + db(*d2['hF'], False) + arrow('M220 80 L220 30'))]

# Triceps kickback
def kbk(ext):
    j = body((150, 118), 64, (182, 206), (150, 206), kb=(1, 0)); sh = j['sh']
    e = _add(sh, (-30, 14)); j['eF'] = e; j['hF'] = _add(e, (4, 30) if not ext else (-34, 2)); j['eB'], j['hB'] = ik(sh, (236, 150), UA, FA, (0, 1)); return j
k1, k2 = kbk(False), kbk(True)
F['kickback'] = [('Hand on a bench, upper arm along the body', A + bench(210, 300, 150) + S(k1, ('armF',)) + db(*k1['hF'])), ('Straighten the arm behind you', A + bench(210, 300, 150) + S(k2, ('armF',)) + db(*k2['hF'], False) + arrow('M150 130 L110 120'))]

# Bench dip
def bd(down):
    hand = (110, 150); sh = (122, 96) if not down else (126, 124); hip = (sh[0] + 4, sh[1] + 66)
    j = dict(head=(126, sh[1] - 22), sh=sh, hip=hip); j['eF'], j['hF'] = ik(sh, hand, UA, FA, (-1, 0)); j['eB'], j['hB'] = j['eF'], j['hF']
    j['kF'], j['aF'] = ik(hip, (232, 206), TH, SH, (0, -1)); j['tF'] = (240, 194); j['kB'], j['aB'], j['tB'] = j['kF'], j['aF'], j['tF']; return j
q1, q2 = bd(False), bd(True)
F['benchdip'] = [('Hands on the bench behind you, legs out', A + bench(60, 120, 150) + S(q1, ('armF',))), ('Bend the elbows to lower the hips, push back up', A + bench(60, 120, 150) + S(q2, ('armF',)) + arrow('M180 100 L180 150', True))]

# Plank
pl = dict(head=(256, 140), sh=(234, 150), hip=(170, 156), kF=(124, 162), aF=(80, 168), tF=(72, 196), kB=(124, 162), aB=(80, 168), tB=(72, 196), eF=(234, 206), hF=(262, 206))
F['plank'] = [('Forearms under the shoulders', A + S(pl)), ('Straight line head to heels, hold', A + S(pl, ('legF',)) + dash(70, 120, 270, 120) + note(170, 104, 'no sagging hips'))]

# Crunch
def cr(up):
    hip = (170, 200); t = -80 if not up else -50; r = radians(t); sh = _add(hip, (TO * sin(r), -TO * cos(r)))
    j = dict(hip=hip, sh=sh, head=_add(sh, (21 * sin(r) - 4, -21 * cos(r) - 2)))
    j['kF'], j['aF'] = ik(hip, (240, 206), TH, SH, (0, -1)); j['tF'] = (258, 210); j['kB'], j['aB'], j['tB'] = j['kF'], j['aF'], j['tF']
    j['eF'], j['hF'] = _add(j['head'], (10, -16)), _add(j['head'], (-4, -10)); return j
c1, c2 = cr(False), cr(True)
F['crunch'] = [('On the back, knees bent, hands by the head', A + S(c1)), ('Curl the shoulders off the floor', A + S(c2) + arrow('M100 150 Q120 110 150 100'))]

# Cable crunch — kneeling
def cc(down):
    k = (150, 206); hip = (150, 160); t = 10 if not down else 70; r = radians(t); sh = _add(hip, (TO * sin(r), -TO * cos(r)))
    j = dict(hip=hip, sh=sh, head=_add(sh, (21 * sin(r) + 4 * cos(r), -21 * cos(r) + 4 * sin(r))), kF=k, aF=(104, 206), tF=(92, 196), kB=k, aB=(104, 206), tB=(92, 196))
    j['eF'], j['hF'] = _add(j['head'], (6, 14)), _add(j['head'], (4, -6)); return j
x1, x2 = cc(False), cc(True)
F['cablecrunch'] = [('Kneel under the high cable, rope by the head', A + column(250, 24) + cable((250, 24), x1['hF']) + S(x1)), ('Crunch down, elbows to the thighs', A + column(250, 24) + cable((250, 24), x2['hF']) + S(x2) + arrow('M206 60 Q240 100 226 140'))]

# Hanging leg raise
hl1 = P(hip=(176, 150), torso=0, lf=(4, 0), lb=(-2, 0), af=(180, 180), ab=(178, 180), footF='perp', footB='perp')
hl2 = P(hip=(176, 150), torso=-6, lf=(92, 92), lb=(90, 90), af=(180, 180), ab=(178, 180), footF='perp', footB='perp')
F['hangleg'] = [('Hang with straight arms', ARROW + bar(hl1['hF'][1] + 2) + scaled(S(hl1), 1)), ('Raise the legs to hip height, no swing', ARROW + bar(hl2['hF'][1] + 2) + S(hl2, ('legF', 'legB')) + arrow('M206 200 Q262 196 270 150'))]
