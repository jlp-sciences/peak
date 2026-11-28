from lib2 import *
from lib2 import _add
from math import sin, cos, radians
from batch4 import post, box, seat, pad, barbell, rack, scaled
F = {}
A = ARROW + ground
def S(j, work=()): return side(j, work)
def stand(**kw): return P(x=176, lf=(3, -3), lb=(-5, 3), **kw)
def hinge(hip, t, hand, eb=(0, 1)):
    j = body(hip, t, (182, 206), (176, 206), kb=(1, 0)); j['eF'], j['hF'] = ik(j['sh'], hand, UA, FA, eb); return j

# Shrug — front view
s, j = FP(170, 124, aL=(6, 4), aR=(6, 4))
sh1 = A + s + db(j['hL'][0], j['hL'][1] + 6, False) + db(j['hR'][0], j['hR'][1] + 6, False)
s, j = FP(170, 124, aL=(6, 4), aR=(6, 4), work=('armL', 'armR'))
s = s.replace(f'{j["shL"][0]},{j["shL"][1]}', f'{j["shL"][0]},{j["shL"][1]-10}').replace(f'{j["shR"][0]},{j["shR"][1]}', f'{j["shR"][0]},{j["shR"][1]-10}')
sh2 = A + s + db(j['hL'][0], j['hL'][1] - 4, False) + db(j['hR'][0], j['hR'][1] - 4, False) + arrow('M262 120 L262 80')
F['shrug'] = [('Stand tall, heavy dumbbells at the sides', sh1), ('Shoulders straight up to the ears, hold', sh2)]

# Barbell row
r1 = hinge((150, 120), 50, (196, 182)); r2 = hinge((150, 120), 50, (188, 140), (-1, 0))
F['bbrow'] = [('Hinge to 45°, bar at arm’s length', A + S(r1, ('armF',)) + barbell(r1['hF'])), ('Row to the lower ribs', A + S(r2, ('armF',)) + barbell(r2['hF']) + arrow('M240 190 L240 140'))]

# Seated cable row
def srow(pull):
    hip = (140, 186); j = dict(hip=hip); t = 0
    sh = (140, 120); j.update(sh=sh, head=(144, 99))
    j['kF'], j['aF'] = ik(hip, (226, 196), TH, SH, (0, -1)); j['tF'] = (234, 178); j['kB'], j['aB'], j['tB'] = j['kF'], j['aF'], j['tF']
    j['eF'], j['hF'] = ik(sh, (160, 138) if pull else (206, 124), UA, FA, (-1, 0) if pull else (0, 1)); return j
q1, q2 = srow(False), srow(True)
base = '<rect x="96" y="192" width="80" height="10" rx="3" fill="#4B5260"/><rect x="236" y="150" width="14" height="56" rx="3" fill="#4B5260"/>' + column(300, 124)
F['seatedrow'] = [('Sit tall, arms long, knees soft', A + base + cable((300, 124), q1['hF']) + S(q1, ('armF',)) + handle(q1['hF'])),
                  ('Pull to the stomach, squeeze the shoulder blades', A + base + cable((300, 124), q2['hF']) + S(q2, ('armF',)) + handle(q2['hF']) + arrow('M262 100 L200 100'))]

# T-bar row
t1 = hinge((140, 118), 52, (196, 186)); t2 = hinge((140, 118), 52, (190, 146), (-1, 0))
tbar = lambda h: f'<line x1="40" y1="210" x2="{h[0]+20}" y2="{h[1]}" stroke="{MID}" stroke-width="6" stroke-linecap="round"/>' + plate(h[0] + 14, h[1] + 2, 20)
F['tbar'] = [('Straddle the bar, flat back', A + tbar(t1['hF']) + S(t1, ('armF',))), ('Row the handle to the chest', A + tbar(t2['hF']) + S(t2, ('armF',)) + arrow('M262 200 L262 150'))]

# Machine row — chest on the pad
def mrow(pull):
    hip = (130, 150); j = body(hip, 12, (176, 206), (170, 206), kb=(1, -0.2))
    j['eF'], j['hF'] = ik(j['sh'], (178, 98) if pull else (232, 98), UA, FA, (-1, 0)); return j
m1, m2 = mrow(False), mrow(True)
mach = seat(80, 170, 150) + '<rect x="180" y="70" width="14" height="70" rx="5" fill="#4B5260"/>'
F['machinerow'] = [('Chest on the pad, arms straight', A + mach + S(m1, ('armF',)) + handle(m1['hF'])), ('Pull until the elbows pass the body', A + mach + S(m2, ('armF',)) + handle(m2['hF']) + arrow('M262 70 L206 70'))]

# Chin-up
hang = P(hip=(176, 150), torso=-4, lf=(20, -60), lb=(14, -70), af=(178, 180), ab=(176, 180), footF='perp', footB='perp')
top = P(hip=(176, 128), torso=-4, lf=(20, -60), lb=(14, -70), af=(25, 175), ab=(25, 175), footF='perp', footB='perp')
F['chinup'] = [('Hang, palms facing you', ARROW + bar(hang['hF'][1] + 2) + S(hang, ('armF', 'armB'))), ('Chin over the bar', ARROW + bar(top['hF'][1] + 2) + S(top, ('armF', 'armB')) + arrow('M262 170 L262 110'))]

# Straight-arm pulldown
def sap(down):
    j = body((170, 120), 14, (190, 206), (170, 206), kb=(1, -0.2))
    j['eF'], j['hF'] = ik(j['sh'], (238, 40) if not down else (196, 132), UA, FA, (0, -1) if not down else (1, 0)); return j
p1, p2 = sap(False), sap(True)
F['straightarm'] = [('Arms long up to the high cable', A + column(288, 24) + cable((288, 24), p1['hF']) + S(p1, ('armF',)) + handle(p1['hF'])),
                    ('Sweep the bar down to the thighs', A + column(288, 24) + cable((288, 24), p2['hF']) + S(p2, ('armF',)) + handle(p2['hF']) + arrow('M250 70 Q260 120 220 150'))]

# Back extension — hips on the pad
def bext(up):
    hip = (150, 128); t = 92 if up else 150
    r = radians(t); sh = _add(hip, (TO * sin(r), -TO * cos(r)))
    j = dict(hip=hip, sh=sh, head=_add(sh, (21 * sin(r) + 4 * cos(r), -21 * cos(r) + 4 * sin(r))))
    j['kF'], j['aF'], j['tF'] = (110, 152), (72, 178), (64, 196); j['kB'], j['aB'], j['tB'] = j['kF'], j['aF'], j['tF']
    j['eF'], j['hF'] = _add(sh, (-14 * cos(r) + 8, 10)), _add(sh, (6, 4)); return j
x1, x2 = bext(False), bext(True)
roman = '<line x1="88" y1="214" x2="150" y2="140" stroke="#4B5260" stroke-width="10"/><rect x="134" y="130" width="34" height="14" rx="5" fill="#4B5260"/><rect x="56" y="196" width="22" height="10" rx="3" fill="#4B5260"/>'
F['backext'] = [('Hips on the pad, lower with a flat back', A + roman + S(x1)), ('Rise until the body is in a straight line', A + roman + S(x2) + arrow('M250 200 Q270 150 250 110'))]

# Good morning
g1 = body((170, 116), 2, (182, 206), (176, 206), kb=(1, 0)); g2 = body((150, 116), 70, (182, 206), (176, 206), kb=(1, 0))
for g in (g1, g2): g['eF'], g['hF'] = ik(g['sh'], _add(g['sh'], (-4, 8)), UA, FA, (1, 0))
F['goodmorning'] = [('Bar on the upper back, knees soft', A + plate(g1['sh'][0] - 16, g1['sh'][1] + 2, 15) + S(g1)), ('Push the hips back, flat back, stand up', A + plate(g2['sh'][0] - 6, g2['sh'][1] - 14, 15) + S(g2, ('legF',)) + arrow('M100 100 L60 100'))]

# Curls (side view)
def curlpose(up, x=176): return stand(af=(4, (130 if up else 2)), ab=(-4, 0))
c1, c2 = curlpose(False), curlpose(True)
F['bbcurl'] = [('Bar at arm’s length, palms forward', A + S(c1, ('armF',)) + plate(c1['hF'][0], c1['hF'][1], 14)), ('Curl to the shoulders, elbows still', A + S(c2, ('armF',)) + plate(c2['hF'][0] + 6, c2['hF'][1], 14) + arrow('M236 150 Q246 110 222 92'))]
F['revcurl'] = [('Bar held palms down', A + S(c1, ('armF',)) + plate(c1['hF'][0], c1['hF'][1], 14)), ('Curl up, wrists straight', A + S(c2, ('armF',)) + plate(c2['hF'][0] + 6, c2['hF'][1], 14) + arrow('M236 150 Q246 110 222 92'))]
col = column(286, 196)
F['cablecurl'] = [('Face the low cable, arms long', A + col + cable((286, 196), c1['hF']) + S(c1, ('armF',)) + handle(c1['hF'])),
                  ('Curl to the shoulders, elbows still', A + col + cable((286, 196), c2['hF']) + S(c2, ('armF',)) + handle(c2['hF']) + arrow('M236 150 Q246 110 222 92'))]

# Preacher curl
def prc(up):
    j = dict(head=(140, 70), sh=(144, 92), hip=(124, 156)); j['kF'], j['aF'], j['tF'] = (170, 162), (172, 206), (192, 210); j['kB'], j['aB'], j['tB'] = j['kF'], j['aF'], j['tF']
    j['eF'] = (190, 128); j['hF'] = (236, 152) if not up else (186, 88); return j
e1, e2 = prc(False), prc(True)
ppad = '<path d="M150 104 L204 136 L200 148 L146 116 Z" fill="#4B5260"/><rect x="170" y="140" width="8" height="74" fill="#4B5260"/>' + seat(96, 150, 156)
F['preacher'] = [('Back of the arm on the pad, arm almost straight', A + ppad + S(e1, ('armF',)) + db(*e1['hF'])), ('Curl up, slow on the way down', A + ppad + S(e2, ('armF',)) + db(*e2['hF']) + arrow('M252 140 Q252 96 210 80'))]

# Incline DB curl
def icl(up):
    j = dict(head=(118, 62), sh=(128, 82), hip=(156, 150)); j['kF'], j['aF'], j['tF'] = (200, 154), (206, 200), (226, 206); j['kB'], j['aB'], j['tB'] = j['kF'], j['aF'], j['tF']
    j['eF'] = (128, 116); j['hF'] = (128, 150) if not up else (150, 92); return j
i1, i2 = icl(False), icl(True)
ibench = '<path d="M96 60 L150 160 L164 154 L112 54 Z" fill="#4B5260"/><rect x="140" y="160" width="60" height="10" rx="3" fill="#4B5260"/><rect x="160" y="170" width="8" height="44" fill="#4B5260"/>'
F['inclinecurl'] = [('Lie back at 45°, arms hanging down', A + ibench + S(i1, ('armF',)) + db(*i1['hF'])), ('Curl up, elbows stay pointing down', A + ibench + S(i2, ('armF',)) + db(*i2['hF']) + arrow('M196 150 Q210 110 176 86'))]

# Wrist curls — forearms on the thighs
def wc(up, rev):
    j = dict(head=(140, 70), sh=(144, 92), hip=(124, 156)); j['kF'], j['aF'], j['tF'] = (170, 162), (172, 206), (192, 210); j['kB'], j['aB'], j['tB'] = j['kF'], j['aF'], j['tF']
    j['eF'] = (150, 150); j['hF'] = (186, 156); return j
def wscene(up, rev):
    j = wc(up, rev); h = j['hF']; dy = -14 if up else 12
    return A + seat(96, 150, 156) + S(j, ('armF',)) + f'<line x1="{h[0]}" y1="{h[1]}" x2="{h[0]+14}" y2="{h[1]+dy}" stroke="{L}" stroke-width="7" stroke-linecap="round"/>' + db(h[0] + 18, h[1] + dy, False)
F['wristcurl'] = [('Forearms on the thighs, palms up', wscene(False, False)), ('Curl the wrists up', wscene(True, False) + arrow('M240 170 L240 130'))]
F['revwrist'] = [('Forearms on the thighs, palms down', wscene(False, True)), ('Lift the backs of the hands', wscene(True, True) + arrow('M240 170 L240 130'))]

# Triceps pushdown
pd1 = stand(af=(4, 150), ab=(-4, 0)); pd2 = stand(af=(4, 2), ab=(-4, 0))
colh = column(286, 24)
F['pushdown'] = [('Elbows at the sides, hands at chest height', A + colh + cable((286, 24), pd1['hF']) + S(pd1, ('armF',)) + handle(pd1['hF'])),
                 ('Push down until the arms are straight', A + colh + cable((286, 24), pd2['hF']) + S(pd2, ('armF',)) + handle(pd2['hF']) + arrow('M240 100 L240 150'))]

# Overhead cable extension — facing away from the cable
def ohc(ext):
    j = P(x=196, lf=(22, 6), lb=(-22, -6), torso=20, ab=(10, 30))
    sh = j['sh']; e = _add(sh, (8, -32)); j['eF'] = e; j['hF'] = _add(e, (-18, 28) if not ext else (16, -28)); return j
o1, o2 = ohc(False), ohc(True)
coll = column(36, 196)
F['ohcable'] = [('Face away, rope behind the head, elbows up', A + coll + cable((36, 196), o1['hF']) + S(o1, ('armF',)) + handle(o1['hF'])),
                ('Extend the arms forward and up', A + coll + cable((36, 196), o2['hF']) + S(o2, ('armF',)) + handle(o2['hF']) + arrow('M262 80 Q276 40 236 30'))]

# Skull crusher — lying
def skull(down):
    hip = (206, 138); j = body(hip, -90, (252, 206), (246, 206), kb=(1, -1), headfwd=-4); sh = j['sh']
    e = _add(sh, (8, -32)); j['eF'] = e; j['hF'] = _add(e, (-24, 18) if down else (2, -34)); return j
k1, k2 = skull(False), skull(True)
F['skull'] = [('Bar over the chest, arms straight', A + bench(70, 250, 146) + S(k1, ('armF',)) + plate(k1['hF'][0], k1['hF'][1], 14)),
              ('Bend the elbows to bring the bar to the forehead', A + bench(70, 250, 146) + S(k2, ('armF',)) + plate(k2['hF'][0], k2['hF'][1], 14) + arrow('M170 60 Q140 70 124 100'))]

# Close-grip bench
def cg(up):
    hip = (206, 138); j = body(hip, -90, (252, 206), (246, 206), kb=(1, -1), headfwd=-4); sh = j['sh']
    if up: j['eF'], j['hF'] = (sh[0], sh[1] - 34), (sh[0], sh[1] - 67)
    else: j['eF'], j['hF'] = (sh[0] + 20, sh[1] + 8), (sh[0] + 22, sh[1] - 24)
    return j
g1b, g2b = cg(False), cg(True)
F['cgbench'] = [('Hands shoulder-width, bar to the lower chest, elbows tucked', A + bench(70, 250, 146) + S(g1b, ('armF',)) + plate(g1b['hF'][0], g1b['hF'][1], 14)),
                ('Press up', A + bench(70, 250, 146) + S(g2b, ('armF',)) + plate(g2b['hF'][0], g2b['hF'][1], 14) + arrow('M280 120 L280 64'))]
