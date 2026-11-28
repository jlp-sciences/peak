from lib2 import *
from lib2 import _add
F = {}
A = ARROW + ground
def S(j, work=()): return side(j, work)
def stand(x=170, af=(4, 0), ab=(-4, 0), **kw): return P(x=x, lf=(3, -3), lb=(-5, 3), af=af, ab=ab, **kw)
def mid(p, q): return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
def rotscene(face, anchor, line_col, label):
    cx, cy = 190, 124; f = (cos(radians(face)), sin(radians(face))); h = (round(cx + 70 * f[0], 1), round(cy + 70 * f[1], 1))
    s = f'<rect x="20" y="{cy-13}" width="26" height="26" rx="4" fill="{DARK}"/>' + txt(33, cy - 22, label, '#6B7383', size=12)
    s += f'<line x1="46" y1="{cy}" x2="{h[0]}" y2="{h[1]}" stroke="{line_col}" stroke-width="{4 if line_col != MID else 3}"/>'
    return s + topfig2(cx, cy, face, (h, h)) + handle(h)
BAND = '#A3E635'

# ================= GYM 2 =================
s, j = FP(150, 124, lL=(26, -18), lR=(26, -18), aL=(-35, -35), aR=(15, 15), lean=-6, work=('armL', 'armR'))
f1 = A + wall() + s + ball(mid(j['hL'], j['hR']))
s, j = FP(176, 116, lL=(12, -6), lR=(14, -4), aL=(120, 120), aR=(-125, -125), lean=10, work=('armL', 'armR'))
f2 = A + wall() + s + ball((294, 46)) + arrow('M240 60 L280 50')
F['scoop'] = [('Ball low, load the back hip', f1), ('Scoop up and throw to the wall', f2)]

low = P(hip=(106, 194.3), torso=82.7, lf=(-82.7, -82.7), lb=(-82.7, -82.7), af=(-60, 78), ab=(-60, 78), footF='perp', footB='perp')
air = P(hip=(110, 160), torso=60, lf=(-60, -60), lb=(-60, -60), af=(0, 0), ab=(0, 0), footF='perp', footB='perp')
F['plyopush'] = [('Chest low', A + S(low, ('armF',))), ('Push hard, hands leave the floor', A + S(air, ('armF',)) + arrow('M250 150 L250 96'))]

hang = P(hip=(176, 150), torso=-4, lf=(20, -60), lb=(14, -70), af=(178, 180), ab=(176, 180), footF='perp', footB='perp')
top = P(hip=(176, 128), torso=-4, lf=(20, -60), lb=(14, -70), af=(25, 175), ab=(25, 175), footF='perp', footB='perp')
F['pullups'] = [('Dead hang, hands shoulder-width', ARROW + bar(hang['hF'][1] + 2) + S(hang, ('armF', 'armB'))),
                ('Chin over the bar', ARROW + bar(top['hF'][1] + 2) + S(top, ('armF', 'armB')) + arrow('M262 170 L262 110'))]

def zp(up): return P(hip=(118, 196), torso=0, lf=(90, 90), lb=(90, 90), af=((178, 180) if up else (20, 165)), ab=(10, 40), footF='perp', footB='perp')
z1, z2 = zp(False), zp(True)
F['zpress'] = [('Sit tall, legs long, DB at the shoulder', A + S(z1, ('armF',)) + dbe(z1['hF'][0], z1['hF'][1] - 4)),
               ('Press straight overhead', A + S(z2, ('armF',)) + dbe(z2['hF'][0], z2['hF'][1] - 4) + arrow('M190 110 L190 50'))]

def hk(af, ab=(10, 30), x=140, torso=0): return P(hip=(x, 152), torso=torso, lf=(80, -2), lb=(-8, -90), af=af, ab=ab, footB='back')
col = column(282, 26)
p1 = hk((165, 175), torso=6); p2 = hk((-5, 150))
F['latpull'] = [('Half-kneel, reach up to the cable', A + col + cable((282, 26), p1['hF']) + S(p1, ('armF',)) + handle(p1['hF'])),
                ('Pull the elbow to the ribs', A + col + cable((282, 26), p2['hF']) + S(p2, ('armF',)) + handle(p2['hF']) + arrow('M232 50 L232 100'))]

c1 = stand(af=(4, 2)); c2 = stand(af=(4, 130))
F['curl'] = [('Arm long, palm forward', A + S(c1, ('armF',)) + dbe(c1['hF'][0], c1['hF'][1] + 2)),
             ('Curl up, elbow stays still', A + S(c2, ('armF',)) + dbe(c2['hF'][0] + 2, c2['hF'][1]) + arrow('M236 140 Q244 100 220 86'))]

fp1 = P(x=150, lf=(12, -8), lb=(-16, 6), torso=-4, af=(88, 90), ab=(86, 88))
fp2 = P(x=150, lf=(12, -8), lb=(-16, 6), torso=-4, af=(-80, 150), ab=(-80, 150))
col = column(300, 66)
F['facepull'] = [('Arms long, rope at face height', A + col + cable((300, 66), fp1['hF']) + S(fp1, ('armF', 'armB')) + handle(fp1['hF'])),
                 ('Pull to the ears, elbows high', A + col + cable((300, 66), fp2['hF']) + S(fp2, ('armF', 'armB')) + handle(fp2['hF']) + arrow('M262 40 L212 40'))]

F['cablerot'] = [('Side-on, arms long to the cable', ARROW + rotscene(180, None, MID, 'cable') + ABOVE),
                 ('Turn away, arms stay long', ARROW + rotscene(-40, None, MID, 'cable') + ABOVE + arrow('M150 44 Q200 18 262 60'))]

# ================= GYM 3 & CONDITIONING =================
sp1 = P(x=210, lf=(80, -18), lb=(-28, -95), torso=4, af=(-30, -20), ab=(30, 40), footB='perp')
airj = P(hip=(176, 100), lf=(30, -40), lb=(-20, -50), torso=2, af=(20, 40), ab=(-20, 10), footF='perp', footB='perp')
sp2 = P(x=130, ground_leg='B', lb=(80, -18), lf=(-28, -95), torso=4, af=(30, 40), ab=(-30, -20), footF='perp')
F['switchjump'] = [('Split stance, low', A + S(sp1, ('legF',))), ('Jump and switch in the air', A + S(airj, ('legF',)) + arrow('M262 120 L262 70', True)),
                   ('Land soft, other leg forward', A + S(sp2, ('legF',)))]

s, _ = FP(150, 130, lL=(30, -14), lR=(30, -14), aL=(30, 60), aR=(30, 60), work=('legL', 'legR'))
dr = P(x=150, ground_leg='B', lf=(70, -10), lb=(-35, -40), torso=40, af=(-50, 20), ab=(60, 150), footB='tip', footF='perp')
F['shuffle'] = [('Shuffle sideways, stay low', A + s + arrow('M104 30 L60 30') + arrow('M196 30 L240 30')),
                ('Turn and sprint', A + S(dr, ('legB',)) + arrow('M262 120 L316 120'))]

s, j = FP(156, 120, lL=(18, -10), lR=(18, -10), aL=(-50, -50), aR=(35, 35), lean=-4)
t1 = A + wall() + s + ball(mid(j['hL'], j['hR']))
s, j = FP(170, 118, lL=(14, -4), lR=(16, -10), aL=(80, 85), aR=(-60, -70), lean=6, work=('armL', 'armR'))
t2 = A + wall() + s + ball((294, 96)) + arrow('M240 120 L284 108')
F['mbthrow'] = [('Turn away, ball at the back hip', t1), ('Rotate and throw into the wall', t2)]

d1 = P(x=176, lf=(65, -20), lb=(65, -20), torso=69, af=(-10, -10), ab=(-10, -10))
d2 = stand(x=176, af=(2, 0), ab=(2, 0))
F['deadlift'] = [('Bar over mid-foot, flat back', A + S(d1, ('legF', 'legB')) + plate(d1['hF'][0], 188)),
                 ('Stand tall, bar at the thighs', A + S(d2, ('legF',)) + plate(d2['hF'][0] + 2, d2['hF'][1] + 4) + arrow('M262 180 L262 120'))]

r1 = P(x=170, lf=(4, -4), lb=(-10, -40), af=(4, 0), ab=(4, 0), footB='perp')
r2 = P(x=170, lf=(10, -4), lb=(-80, -80), torso=80, af=(0, 0), ab=(0, 0), footB='perp')
F['slrdl'] = [('Balance on one leg, DB in hand', A + S(r1, ('legF',)) + dbe(r1['hF'][0], r1['hF'][1] + 4)),
              ('Hinge, back leg long', A + S(r2, ('legF',)) + dbe(r2['hF'][0], r2['hF'][1] + 4) + arrow('M120 60 L70 60'))]

w1 = P(x=176, lf=(24, -14), lb=(-26, 10), torso=12, af=(70, 80), ab=(10, 30))
w2 = P(x=176, lf=(24, -14), lb=(-26, 10), torso=8, af=(-60, 70), ab=(10, 30))
col = column(300, 92)
F['cablerow'] = [('Arm long, square stance', A + col + cable((300, 92), w1['hF']) + S(w1, ('armF',)) + handle(w1['hF'])),
                 ('Row the elbow back', A + col + cable((300, 92), w2['hF']) + S(w2, ('armF',)) + handle(w2['hF']) + arrow('M262 64 L212 64'))]

def bike(lean, pedF, pedB):
    s = '<circle cx="90" cy="184" r="27" fill="none" stroke="#4B5260" stroke-width="6"/><circle cx="252" cy="184" r="27" fill="none" stroke="#4B5260" stroke-width="6"/>'
    s += ln([(90, 184), (156, 180), (132, 112)], '#4B5260', 6) + ln([(132, 116), (222, 112), (156, 180)], '#4B5260', 6) + ln([(228, 90), (252, 184)], '#4B5260', 6)
    s += ln([(118, 110), (146, 110)], EQ, 8) + ln([(222, 112), (228, 90), (240, 90)], EQ, 6)
    s += f'<circle cx="156" cy="180" r="18" fill="none" stroke="{EQ}" stroke-width="3"/>'
    j = body((132, 104), lean, pedF, pedB, (238, 90), (238, 90), kb=(1, -0.4), eb=(0, 1), sF='perp', sB='perp')
    return s + S(j, ('legF', 'legB'))
F['bikesprint'] = [('Easy spin to start', ARROW + bike(42, (172, 172), (140, 188))), ('Sprint all-out', ARROW + bike(56, (156, 198), (156, 162)) + note(300, 40, 'max'))]

table = '<rect x="232" y="128" width="104" height="8" rx="2" fill="#2E6B4F"/><rect x="238" y="136" width="6" height="78" fill="#4B5260"/><rect x="324" y="136" width="6" height="78" fill="#4B5260"/><rect x="280" y="110" width="4" height="20" fill="#C9D0DB"/>'
paddle = lambda p: f'<circle cx="{p[0]+8}" cy="{p[1]-6}" r="10" fill="#E35D5D"/>'
g1 = P(x=176, lf=(36, -24), lb=(-14, -20), torso=24, af=(50, 100), ab=(30, 70))
g2 = P(x=176, lf=(36, -24), lb=(-14, -20), torso=30, af=(110, 130), ab=(0, 40))
F['ttgames'] = [('Ready at the table', A + table + S(g1) + paddle(g1['hF'])), ('Play points at full speed', A + table + S(g2, ('armF',)) + paddle(g2['hF']) + f'<circle cx="304" cy="88" r="5" fill="{W}"/>')]

j1 = P(x=176, lf=(26, -6), lb=(-20, -50), torso=8, af=(-40, 50), ab=(30, 120), footB='perp')
j2 = P(hip=(170, 110), lf=(-20, -60), lb=(30, -20), torso=8, af=(30, 120), ab=(-40, 50), footF='perp', footB='perp')
F['aerobic'] = [('Relaxed, easy pace', A + S(j1)), ('You can still talk', A + S(j2) + note(266, 60, '"talk test"'))]

# ================= AWAY =================
sh1 = P(x=210, lf=(28, -20), lb=(-34, -34), torso=0, af=(10, 30), ab=(-10, 30), footB='tip')
sh2 = P(x=210, lf=(80, -18), lb=(-28, -95), torso=4, af=(10, 30), ab=(-10, 30), footB='perp')
F['splithold'] = [('Split stance, upright', A + S(sh1, ('legF',))), ('Lower and hold', A + S(sh2, ('legF', 'legB')) + note(286, 60, 'hold'))]

chair = '<rect x="236" y="138" width="62" height="10" rx="3" fill="#4B5260"/><rect x="240" y="148" width="7" height="66" fill="#4B5260"/><rect x="288" y="80" width="7" height="134" fill="#4B5260"/><rect x="288" y="148" width="7" height="66" fill="#4B5260"/>'
b1 = P(x=150, lf=(20, -10), lb=(-22, 10), torso=70, af=(0, 0), ab=(0, 0))
b1['eB'], b1['hB'] = ik(b1['sh'], (246, 136), UA, FA, (-1, 0))
b2 = dict(b1); b2['eF'], b2['hF'] = arm(b1['sh'], -70, 0)
F['bprow'] = [('Hand on a chair, bag hanging', A + chair + S(b1, ('armF',)) + backpack(b1['hF'])),
              ('Row the bag to the hip', A + chair + S(b2, ('armF',)) + backpack(b2['hF']) + arrow(f"M{b2['hF'][0]-26} 196 L{b2['hF'][0]-26} 150"))]

pk1 = P(hip=(150, 117), torso=112, lf=(-15, -15), lb=(-15, -15), af=(0, 0), ab=(0, 0), footF='perp', footB='perp')
pk2 = P(hip=(166, 117), torso=133, lf=(-24, -24), lb=(-24, -24), af=(-50, 40), ab=(-50, 40), footF='perp', footB='perp')
F['pike'] = [('Hips high, an upside-down V', A + S(pk1, ('armF',))), ('Lower the head towards the floor', A + S(pk2, ('armF',)) + arrow('M286 120 L286 170', True))]

bc1 = stand(af=(4, 2)); bc2 = stand(af=(4, 130))
F['bpcurl'] = [('Bag in one hand, arm long', A + S(bc1, ('armF',)) + backpack(bc1['hF'])),
               ('Curl up, elbow stays still', A + S(bc2, ('armF',)) + backpack(bc2['hF']) + arrow('M246 150 Q254 110 230 92'))]

F['bandrot'] = [('Band or towel anchored at your side', ARROW + rotscene(180, None, BAND, 'anchor') + ABOVE),
                ('Rotate away, arms long', ARROW + rotscene(-40, None, BAND, 'anchor') + ABOVE + arrow('M150 44 Q200 18 262 60'))]

# ================= REPLACEMENTS =================
def goblet(sq):
    j = P(x=176, lf=((80, -30) if sq else (3, -3)), lb=((80, -30) if sq else (-5, 3)), torso=(30 if sq else 0), af=(0, 0), ab=(0, 0))
    chest = _add(j['sh'], (14 * cos(radians(j and (30 if sq else 0))), 20))
    j['eF'], j['hF'] = ik(j['sh'], chest, UA, FA, (0, 1)); j['eB'], j['hB'] = j['eF'], j['hF']
    return j
g1, gs = goblet(False), goblet(True)
F['goblet'] = [('DB held at the chest', A + S(g1, ('legF',)) + db(g1['hF'][0] + 6, g1['hF'][1], False)),
               ('Sit between the heels', A + S(gs, ('legF',)) + db(gs['hF'][0] + 6, gs['hF'][1], False) + arrow('M276 70 L276 140', True))]

def press(ext):
    hip = (112, 180); foot = (186, 122) if ext else (160, 136)
    d = (foot[0] - hip[0], foot[1] - hip[1]); n = sqrt(d[0] ** 2 + d[1] ** 2); u = (d[0] / n, d[1] / n)
    pl = (foot[0] + u[0] * 10, foot[1] + u[1] * 10); ang = degrees(atan2(u[1], u[0]))
    s = '<path d="M40 150 L52 130 L124 182 L124 196 Z" fill="#4B5260"/><rect x="96" y="194" width="10" height="20" fill="#4B5260"/>'
    s += f'<rect x="{pl[0]-6}" y="{pl[1]-36}" width="12" height="72" rx="3" fill="{EQ}" transform="rotate({ang:.0f} {pl[0]} {pl[1]})"/>'
    s += f'<line x1="{pl[0]}" y1="{pl[1]}" x2="{pl[0]+u[0]*60}" y2="{pl[1]+u[1]*60}" stroke="#4B5260" stroke-width="8"/>'
    j = body(hip, -55, foot, foot, (124, 186), (124, 186), kb=(-0.3, -1), eb=(0, 1), sF='perp', sB='perp', headfwd=-4)
    return s + S(j, ('legF', 'legB'))
F['legpress'] = [('Feet on the plate, knees bent', ARROW + ground + press(False)), ('Push the plate away', ARROW + ground + press(True) + arrow('M196 70 L240 40'))]

ws1 = P(x=122, lf=(3, -3), lb=(-5, 3), af=(0, 0), ab=(0, 0))
ws2 = P(hip=(124, 160), torso=0, lf=(90, 0), lb=(90, 0), af=(0, 0), ab=(0, 0))
F['wallsit'] = [('Back against the wall', A + wall(98) + S(ws1)), ('Slide down and hold', A + wall(98) + S(ws2, ('legF',)) + note(250, 70, 'hold'))]

rl1 = stand(x=200, af=(2, 0), ab=(2, 0)); rl2 = P(x=210, lf=(80, -18), lb=(-28, -95), torso=4, af=(2, 0), ab=(2, 0), footB='perp')
F['revlunge'] = [('Stand tall, DBs at the sides', A + S(rl1, ('legF',)) + db(rl1['hF'][0], rl1['hF'][1] + 4)),
                 ('Step back, back knee down', A + S(rl2, ('legF',)) + db(rl2['hF'][0], rl2['hF'][1] + 4) + arrow('M140 60 L90 60'))]

sq1 = P(x=210, lf=(25, -15), lb=(-35, -35), torso=0, af=(2, 0), ab=(2, 0), footB='tip')
sq2 = P(x=210, lf=(80, -18), lb=(-28, -95), torso=4, af=(2, 0), ab=(2, 0), footB='perp')
F['splitsquat'] = [('Split stance, DBs at the sides', A + S(sq1, ('legF',)) + db(sq1['hF'][0], sq1['hF'][1] + 4)),
                   ('Drop straight down', A + S(sq2, ('legF',)) + db(sq2['hF'][0], sq2['hF'][1] + 4) + arrow('M286 70 L286 120', True))]

dr1 = stand(af=(2, 0), ab=(2, 0)); dr2 = P(x=176, lf=(18, -4), lb=(18, -4), torso=75, af=(0, 0), ab=(0, 0))
F['dbrdl'] = [('Stand tall, DBs at the thighs', A + S(dr1, ('legF',)) + dbe(dr1['hF'][0], dr1['hF'][1] + 4)),
              ('Hips back, DBs slide down the legs', A + S(dr2, ('legF',)) + dbe(dr2['hF'][0], dr2['hF'][1] + 4) + arrow('M130 70 L86 70'))]

tb1 = P(x=176, lf=(90, -25), lb=(90, -25), torso=50, af=(0, 0), ab=(0, 0))
tb2 = stand(x=176, af=(0, 0), ab=(0, 0))
hx = lambda h: f'<rect x="{h[0]-34}" y="{h[1]-3}" width="68" height="6" rx="3" fill="{MID}"/>' + plate(h[0], h[1] + 2, 24)
F['trapbar'] = [('Stand inside, grip the handles', A + hx(tb1['hF']) + S(tb1, ('legF',))), ('Push the floor away, stand tall', A + hx(tb2['hF']) + S(tb2, ('legF',)) + arrow('M276 180 L276 120'))]

s, j = FP(170, 114, lL=(4, -4), lR=(4, -4), aL=(10, 0), aR=(10, 0), work=('armL', 'armR'))
f1 = A + s + dbe(j['hL'][0], j['hL'][1] + 8) + dbe(j['hR'][0], j['hR'][1] + 8)
s2, j2 = FP(170, 112, lL=(4, -4), lR=(0, -20), aL=(10, 0), aR=(10, 0), work=('armL', 'armR'))
F['farmer'] = [('Heavy DB in each hand', f1), ('Walk tall, short quick steps', A + s2 + dbe(j2['hL'][0], j2['hL'][1] + 8) + dbe(j2['hR'][0], j2['hR'][1] + 8) + arrow('M250 200 L306 200'))]

jr1 = P(hip=(170, 112), lf=(4, -10), lb=(0, -8), af=(14, 60), ab=(14, 60), footF='tip', footB='tip')
jr2 = P(hip=(170, 100), lf=(6, -14), lb=(2, -10), af=(14, 60), ab=(14, 60), footF='tip', footB='tip')
r1 = f'<path d="M{jr1["hF"][0]} {jr1["hF"][1]} C 150 -40, 110 60, {jr1["hF"][0]-4} {jr1["hF"][1]}" fill="none" stroke="{MID}" stroke-width="3"/>'
r2 = f'<path d="M{jr2["hF"][0]} {jr2["hF"][1]} C 200 250, 150 250, {jr2["hF"][0]-4} {jr2["hF"][1]}" fill="none" stroke="{MID}" stroke-width="3"/>'
F['jumprope'] = [('On the toes, rope behind', A + r1 + S(jr1)), ('Small hop, wrists turn the rope', A + r2 + S(jr2) + arrow('M262 200 L262 166', True))]

s, _ = FP(132, 114, lL=(4, -4), lR=(4, -4), aL=(20, 60), aR=(20, 60), work=('legL', 'legR'))
s2, _ = FP(208, 108, lL=(4, -10), lR=(4, -10), aL=(20, 60), aR=(20, 60), work=('legL', 'legR'))
F['linehops'] = [('Feet together beside a line', A + floorline(170) + s), ('Hop over and back, fast', A + floorline(170) + s2 + arrow('M120 30 L220 30', True))]

ms1 = P(x=170, lf=(2, -2), lb=(-4, 2), af=(176, 180), ab=(176, 180), footF='tip', footB='tip')
ms2 = P(x=170, lf=(60, -25), lb=(60, -25), torso=50, af=(20, 20), ab=(20, 20))
F['mbslam'] = [('Ball overhead, tall on the toes', A + S(ms1) + ball((ms1['hF'][0] + 4, ms1['hF'][1] - 12))), ('Slam it down hard', A + S(ms2, ('armF',)) + ball((ms2['hF'][0] + 12, 198)) + arrow('M276 60 L276 150'))]

pu1 = P(hip=(110, 168.6), torso=66, lf=(-66, -66), lb=(-66, -66), af=(0, 0), ab=(0, 0), footF='perp', footB='perp')
pu2 = P(hip=(106, 194.3), torso=82.7, lf=(-82.7, -82.7), lb=(-82.7, -82.7), af=(-60, 78), ab=(-60, 78), footF='perp', footB='perp')
F['pushup'] = [('Straight line, arms long', A + S(pu1, ('armF',))), ('Chest to a fist above the floor', A + S(pu2, ('armF',)) + arrow('M262 130 L262 180', True))]

def lpd(top):
    s = '<rect x="104" y="150" width="64" height="10" rx="3" fill="#4B5260"/><rect x="130" y="160" width="8" height="54" fill="#4B5260"/><rect x="170" y="122" width="30" height="10" rx="4" fill="#4B5260"/>' + column(262, 22)
    j = P(hip=(136, 142), torso=-6, lf=(84, -4), lb=(84, -4), af=((172, 178) if top else (10, 170)), ab=((172, 178) if top else (10, 170)))
    h = j['hF']; s += cable((262, 22), (h[0], h[1] - 2)) + f'<rect x="{h[0]-40}" y="{h[1]-5}" width="80" height="8" rx="3" fill="{MID}"/>'
    return s + S(j, ('armF', 'armB'))
F['latpullbi'] = [('Seated, thighs under the pad', ARROW + ground + lpd(True)), ('Pull the bar to the upper chest', ARROW + ground + lpd(False) + arrow('M240 64 L240 110'))]

def invrow(up):
    heel = (40, 206)
    if not up: sh = (194, 172); hand = (194, 104)
    else: sh = (171, 118); hand = (184, 104)
    d = (sh[0] - heel[0], sh[1] - heel[1]); n = sqrt(d[0] ** 2 + d[1] ** 2); u = (d[0] / n, d[1] / n)
    hip = (sh[0] - u[0] * 66, sh[1] - u[1] * 66); t = degrees(atan2(u[0], -u[1]))
    j = body(hip, t, heel, (heel[0] + 6, heel[1]), hand, hand, kb=(0, -1), eb=(-1, 1), sF='up', sB='up', headfwd=-4)
    return A + bar(102, 90, 300) + S(j, ('armF', 'armB'))
F['invrow'] = [('Under the bar, body straight', invrow(False)), ('Pull the chest to the bar', invrow(True) + arrow('M276 180 L276 130'))]

inc = '<path d="M106 206 L118 206 L246 98 L232 90 Z" fill="#4B5260"/><rect x="204" y="128" width="8" height="86" fill="#4B5260"/>'
def chestrow(up):
    hip = (140, 170); j = body(hip, 50, (64, 206), (72, 206), None, None, kb=(0, 1), sF='tip', sB='tip')
    j['eB'], j['hB'] = arm(j['sh'], 10, 0)
    if up: j['eF'], j['hF'] = arm(j['sh'], -80, 0)
    else: j['eF'], j['hF'] = arm(j['sh'], 0, 0)
    return A + inc + S(j, ('armF',)) + db(j['hF'][0], j['hF'][1] + 4)
F['chestrow'] = [('Chest on an incline bench, arm long', chestrow(False)), ('Row the elbow past the ribs', chestrow(True) + arrow('M262 200 L262 150'))]

kp1 = hk((15, 170)); kp2 = hk((178, 180))
F['kneelpress'] = [('Half-kneel, DB at the shoulder', A + S(kp1, ('armF',)) + dbe(kp1['hF'][0], kp1['hF'][1] - 4)),
                   ('Press up, ribs down', A + S(kp2, ('armF',)) + dbe(kp2['hF'][0], kp2['hF'][1] - 4) + arrow('M232 100 L232 40'))]

hm1 = stand(af=(4, 2)); hm2 = stand(af=(4, 130))
F['hammer'] = [('Thumb up, arm long', A + S(hm1, ('armF',)) + db(hm1['hF'][0], hm1['hF'][1] + 2)),
               ('Curl up, thumb stays up', A + S(hm2, ('armF',)) + dbr(hm2['hF'][0] + 2, hm2['hF'][1] - 4, __import__('math').degrees(__import__('math').atan2(hm2['hF'][1] - hm2['eF'][1], hm2['hF'][0] - hm2['eF'][0])) + 90) + arrow('M236 140 Q244 100 220 86'))]

def bp(wide):
    cx, cy = 170, 140
    hl, hr = ((78, 136), (262, 136)) if wide else ((158, 68), (182, 68))
    band = f'<line x1="{hl[0]}" y1="{hl[1]}" x2="{hr[0]}" y2="{hr[1]}" stroke="{BAND}" stroke-width="4"/>'
    return band + topfig2(cx, cy, -90, (hl, hr))
F['bandpull'] = [('Arms forward, band taut', ARROW + bp(False) + ABOVE), ('Pull the band to the chest', ARROW + bp(True) + ABOVE + arrow('M196 40 L256 40') + arrow('M144 40 L84 40'))]

def bpal(out):
    s = ARROW + ground + '<rect x="140" y="34" width="22" height="180" rx="4" fill="#3A404B"/>' + txt(151, 26, 'band at your side', '#6B7383')
    s += ln([(206, 140), (190, 176), (196, 210)], '#4B5260') + ln([(196, 210), (214, 210)], '#4B5260', 8)
    s += head(210, 50) + ln([(212, 68), (206, 140)]) + ln([(206, 140), (226, 176), (220, 210)]) + ln([(220, 210), (238, 210)], G, 8)
    hx_, hy = (298, 94) if out else (238, 100)
    s += ln([(212, 84), (hx_ - 4, hy)] if out else [(212, 84), (226, 108), (hx_ - 4, hy)], L, 8)
    if out: s += arrow('M240 132 L292 132')
    return s + f'<line x1="162" y1="98" x2="{hx_ - 6}" y2="{hy}" stroke="{BAND}" stroke-width="4"/>' + handle((hx_, hy))
F['bandpallof'] = [('Side-on, band at the chest', bpal(False)), ('Press out, resist the turn', bpal(True))]

db1 = P(hip=(130, 196), torso=90, lf=(180, -90), lb=(180, -90), af=(180, 180), ab=(180, 180), footF='back', footB='back', headfwd=-4)
db2 = dict(db1); db2['eF'], db2['hF'] = arm(db1['sh'], 92, 92)
db2['kB'], db2['aB'], db2['tB'] = leg(db1['hip'], -88, -88, foot='back')
F['deadbug'] = [('On the back, arms up, knees at 90°', A + S(db1)), ('Lower opposite arm and leg', A + S(db2, ('armF', 'legB')) + arrow('M300 150 L300 186') + arrow('M40 120 L40 180'))]

def rower(catch):
    s = '<rect x="40" y="200" width="226" height="8" rx="3" fill="#4B5260"/><circle cx="292" cy="178" r="26" fill="#3A404B" stroke="#4B5260" stroke-width="5"/><rect x="226" y="176" width="10" height="24" rx="2" fill="#4B5260" transform="rotate(-20 231 188)"/>'
    seat = (190, 190) if catch else (140, 190)
    s += f'<rect x="{seat[0]-16}" y="{seat[1]+2}" width="32" height="8" rx="3" fill="{EQ}"/>'
    foot = (226, 192)
    if catch: j = body(seat, 26, foot, foot, (256, 150), (256, 150), kb=(0, -1), eb=(0, 1), sF='up', sB='up')
    else: j = body(seat, -24, foot, foot, (134, 150), (134, 150), kb=(0, -1), eb=(-1, 0), sF='up', sB='up')
    h = j['hF']; s += cable((272, 170), h) + handle(h)
    return s + S(j, ('legF', 'legB'))
F['rowsprint'] = [('Catch: shins vertical, arms long', ARROW + ground + rower(True)), ('Drive the legs, then lean and pull', ARROW + ground + rower(False) + arrow('M170 60 L110 60'))]

def grid(key):
    return '<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px">' + ''.join(f'<div><div style="font:700 11px sans-serif;color:#9AA3B2;margin-bottom:4px">{i+1} · {l.upper()}</div><svg viewBox="0 0 340 230" style="display:block;width:100%;background:#171A20;border-radius:14px">{s}</svg></div>' for i, (l, s) in enumerate(F[key])) + '</div>'
if __name__ == '__main__':
    import sys
    keys = sys.argv[1].split(',') if len(sys.argv) > 1 else list(F)
    open('b2.html', 'w').write('<html><body style="background:#0E1014;width:900px;padding:16px;display:flex;flex-direction:column;gap:12px">' + ''.join(f'<div style="color:#fff;font:700 14px sans-serif">{k}</div>' + grid(k) for k in keys) + '</body></html>')
    print(len(F))
