from lib2 import *
from lib2 import _add
from math import sin, cos, radians
from batch4 import post, box, seat, pad, barbell, rack, scaled, kb
F = {}
A = ARROW + ground
def S(j, work=()): return side(j, work)
def stand(**kw): return P(x=176, lf=(3, -3), lb=(-5, 3), **kw)

# Ab wheel rollout — kneeling
def wheel(out):
    k = (110, 204); hip = (118, 158) if not out else (150, 178); hand = (184, 196) if not out else (264, 196)
    j = dict(hip=hip, kF=k, aF=(66, 206), tF=(56, 196), kB=k, aB=(66, 206), tB=(56, 196))
    v = (hand[0] - hip[0], hand[1] - hip[1]); n = (v[0] ** 2 + v[1] ** 2) ** .5
    sh = (round(hip[0] + v[0] / n * TO * 0.96, 1), round(hip[1] + v[1] / n * TO * 0.96 - (40 if not out else 14), 1))
    j['sh'] = sh; j['head'] = _add(sh, (14, -14)); j['eF'], j['hF'] = ik(sh, hand, UA, FA, (0, -1)); return j
w1, w2 = wheel(False), wheel(True)
wl = lambda h: f'<circle cx="{h[0]}" cy="{h[1]+2}" r="12" fill="#4B5260" stroke="{MID}" stroke-width="3"/>'
F['abwheel'] = [('Kneel, wheel under the shoulders', A + S(w1, ('armF',)) + wl(w1['hF'])), ('Roll out as far as you control, pull back', A + S(w2, ('armF',)) + wl(w2['hF']) + arrow('M190 160 L262 160', True))]

# Russian twist — seen from the front, seated on the floor
def rt(turn):
    hc = (170, 192); lean = 14 * turn; r = radians(lean)
    neck = (round(hc[0] + 62 * sin(r), 1), round(hc[1] - 62 * cos(r), 1)); hd = (neck[0] + 20 * sin(r), neck[1] - 20)
    shL, shR = (neck[0] + 20, neck[1] + 2), (neck[0] - 20, neck[1] + 2)
    hands = (hc[0] + 6, hc[1] - 26) if turn == 0 else (hc[0] + 60, hc[1] + 6)
    s = ln([(150, 194), (146, 160), (128, 196)], G) + ln([(190, 194), (194, 160), (212, 196)], G)
    s += ln([shR, shL], G, 9) + ln([neck, hc]) + head(*hd)
    s += ln([shL, ((shL[0] + hands[0]) / 2 + 8, (shL[1] + hands[1]) / 2), hands], L, 8) + ln([shR, ((shR[0] + hands[0]) / 2, (shR[1] + hands[1]) / 2 + 10), hands], L, 8)
    return s
F['russian'] = [('Sit leaning back, hands together', A + rt(0)), ('Rotate side to side, touch the floor', A + rt(1) + arrow('M120 60 Q170 30 220 60', True))]

# Cable wood chop — seen from above at start, side for finish → use front view
def chop(down):
    s, j = FP(170, 124, lL=(14, -4), lR=(14, -4), aL=((150, 165) if not down else (-30, -40)), aR=((-140, -150) if not down else (14, 24)), lean=(6 if not down else -6), work=('armL', 'armR'))
    h = j['hL']; return s + column(300, 30) + cable((300, 30), h) + handle(h)
F['woodchop'] = [('Side-on to the high cable, hands up by the shoulder', A + chop(False)), ('Pull down and across to the opposite hip', A + chop(True) + arrow('M246 60 Q200 120 120 170'))]

# Mountain climber
def mc(alt):
    j = dict(head=(256, 108), sh=(232, 120), hip=(170, 146))
    j['eF'], j['hF'] = (234, 164), (236, 206); j['eB'], j['hB'] = j['eF'], j['hF']
    if not alt: j['kF'], j['aF'], j['tF'] = (204, 170), (172, 196), (176, 206); j['kB'], j['aB'], j['tB'] = (126, 170), (84, 192), (74, 206)
    else: j['kB'], j['aB'], j['tB'] = (204, 170), (172, 196), (176, 206); j['kF'], j['aF'], j['tF'] = (126, 170), (84, 192), (74, 206)
    return j
F['mclimber'] = [('Push-up position, one knee to the chest', A + S(mc(False), ('legF',))), ('Switch legs fast, hips level', A + S(mc(True), ('legB',)) + arrow('M130 140 L190 140', True))]

# Burpee
bp1 = body((150, 150), 40, (176, 206), (170, 206), kb=(1, -0.2), hF=(200, 206), hB=(196, 206))
bp2 = dict(head=(256, 128), sh=(234, 140), hip=(170, 150), kF=(124, 160), aF=(80, 170), tF=(72, 196), kB=(124, 160), aB=(80, 170), tB=(72, 196), eF=(236, 172), hF=(238, 206))
bp3 = P(hip=(176, 92), torso=0, lf=(2, -2), lb=(-4, 4), af=(170, 176), ab=(168, 176), footF='tip', footB='tip')
F['burpee'] = [('Squat, hands to the floor', A + S(bp1)), ('Kick the feet back to a plank', A + S(bp2)), ('Jump the feet in and jump up', A + scaled(S(bp3, ('legF',)), 0.8) + arrow('M250 150 L250 90'))]

# Sled push / pull
def sledp(far):
    j = body((150 + far, 128), 54, (214 + far, 206), (112 + far, 204), kb=(1, -0.2), sB='tip')
    j['kB'], j['aB'] = ik(j['hip'], (112 + far, 202), TH, SH, (0, 1)); j['tB'] = (98 + far, 210)
    j['eF'], j['hF'] = ik(j['sh'], (j['sh'][0] + 54, j['sh'][1] - 4), UA, FA, (0, 1)); return j
sl = lambda x: f'<rect x="{x}" y="176" width="70" height="30" rx="4" fill="#4B5260"/><rect x="{x+6}" y="96" width="10" height="80" fill="#4B5260"/>'
s1, s2 = sledp(-30), sledp(10)
F['sledpush'] = [('Lean in at 45°, hands on the posts', A + sl(s1['hF'][0] - 10) + S(s1, ('legF',))), ('Drive with short, powerful steps', A + sl(s2['hF'][0] - 10) + S(s2, ('legB',)) + arrow('M200 60 L270 60'))]
def sledpull(pull):
    j = body((176, 140), -6, (200, 206), (156, 206), kb=(1, -0.3)); j['eF'], j['hF'] = ik(j['sh'], (j['sh'][0] + (40 if not pull else 10), j['sh'][1] + (30 if not pull else 36)), UA, FA, (0, 1)); return j
p1, p2 = sledpull(False), sledpull(True)
F['sledpull'] = [('Face the sled, rope in the hands, slight squat', A + sl(260) + cable(p1['hF'], (266, 180)) + S(p1, ('armF',))), ('Pull hand over hand, use the legs', A + sl(230) + cable(p2['hF'], (236, 180)) + S(p2, ('armF',)) + arrow('M300 120 L250 120'))]

# Wall ball
wb1 = body((150, 150), 30, (176, 206), (170, 206), kb=(1, -0.2)); wb1['eF'], wb1['hF'] = ik(wb1['sh'], _add(wb1['sh'], (22, 6)), UA, FA, (0, 1))
wb2 = P(x=176, lf=(2, -2), lb=(-4, 4), af=(160, 170), ab=(158, 170), footF='tip')
F['wallball'] = [('Ball at the chest, squat down', A + post(300) + S(wb1) + ball(_add(wb1['hF'], (8, 0)))), ('Drive up and throw to the target', A + post(300) + scaled(S(wb2, ('legF',)), 0.82) + ball((262, 30)) + arrow('M230 80 L260 46'))]

# Battle ropes
def br(up):
    j = body((150, 138), 22, (180, 206), (128, 206), kb=(1, -0.2)); j['eF'], j['hF'] = ik(j['sh'], (j['sh'][0] + 40, j['sh'][1] + (6 if up else 50)), UA, FA, (0, 1)); return j
r1, r2 = br(False), br(True)
wave = lambda h, up: f'<path d="M{h[0]} {h[1]} Q{h[0]+30} {h[1]-(30 if up else -30)} {h[0]+60} {h[1]+10} T {h[0]+120} 200" fill="none" stroke="{MID}" stroke-width="5"/>'
F['ropes'] = [('Athletic stance, rope ends in the hands', A + S(r1, ('armF',)) + wave(r1['hF'], False)), ('Fast alternating waves from the shoulders', A + S(r2, ('armF',)) + wave(r2['hF'], True) + arrow('M196 40 L196 90', True))]

# Sandbag lunge
sb1 = stand(); sb1['eF'], sb1['hF'] = _add(sb1['sh'], (-14, 12)), _add(sb1['sh'], (-22, -6)); sb1['eB'], sb1['hB'] = sb1['eF'], sb1['hF']; sb2 = body((156, 150), 4, (226, 206), (96, 204), kb=(1, 0.2), sB='tip'); sb2['kB'], sb2['aB'] = ik((156, 150), (96, 202), TH, SH, (0, 1)); sb2['tB'] = (82, 210)
sb2['eF'], sb2['hF'] = ik(sb2['sh'], _add(sb2['sh'], (6, -10)), UA, FA, (1, -0.5))
bag = lambda sh: f'<rect x="{sh[0]-30}" y="{sh[1]-8}" width="60" height="18" rx="9" fill="#4B5260" stroke="{MID}" stroke-width="2"/>'
F['sandbaglunge'] = [('Sandbag on the shoulders', A + S(sb1) + bag(sb1['sh'])), ('Lunge forward, back knee touches lightly', A + S(sb2, ('legF',)) + bag(sb2['sh']) + arrow('M190 120 L250 120'))]

# Scap push-up
def scp(up):
    j = dict(head=(256, 116 + (0 if up else 4)), sh=(234, 128 + (0 if up else 6)), hip=(170, 140), kF=(124, 150), aF=(80, 160), tF=(72, 196), kB=(124, 150), aB=(80, 160), tB=(72, 196))
    j['eF'], j['hF'] = (236, 168), (238, 206); return j
F['scappush'] = [('Push-up position, arms straight, let the chest sink', A + S(scp(False))), ('Push the floor away, spread the shoulder blades', A + S(scp(True)) + arrow('M206 150 L206 110'))]

# Arm circles — front view
s, j = FP(170, 124, aL=(90, 90), aR=(90, 90), work=('armL', 'armR'))
F['armcircle'] = [('Arms out to the sides', A + s), ('Small then big circles, forward and back', A + s + f'<circle cx="{j["hL"][0]}" cy="{j["hL"][1]}" r="16" fill="none" stroke="{W}" stroke-width="3" stroke-dasharray="6 5"/><circle cx="{j["hR"][0]}" cy="{j["hR"][1]}" r="16" fill="none" stroke="{W}" stroke-width="3" stroke-dasharray="6 5"/>')]

# A-skips
a1 = P(x=176, ground_leg='B', lb=(-6, 6), lf=(90, 0), af=(-30, -10), ab=(40, 90), footF='perp', footB='tip')
a2 = P(x=196, ground_leg='F', lf=(-6, 6), lb=(90, 0), af=(40, 90), ab=(-30, -10), footB='perp', footF='tip')
F['askip'] = [('Drive one knee up, tap the other foot', A + scaled(S(a1, ('legF',)), 0.92)), ('Switch quickly, arms match the legs', A + scaled(S(a2, ('legB',)), 0.92) + arrow('M120 196 L260 196'))]

# Cat-cow
def catcow(cat):
    hip, sh = (120, 140), (190, 140)
    j = dict(head=(214, 146 if cat else 128), sh=sh, hip=hip, kF=(122, 200), aF=(76, 204), tF=(70, 210), kB=(118, 200), aB=(72, 204), tB=(66, 210))
    j['eF'], j['hF'] = (190, 173), (190, 206); j['eB'], j['hB'] = j['eF'], j['hF']; return j
spine = lambda up: f'<path d="M120 140 Q155 {112 if up else 166} 190 140" fill="none" stroke="{L}" stroke-width="10" stroke-linecap="round"/>'
F['catcow'] = [('Round the back up (cat)', A + S(catcow(True)) + spine(True)), ('Let the back sink, chest up (cow)', A + S(catcow(False)) + spine(False))]

# Hamstring stretch — heel on a low box
def hs(fold):
    hip = (150, 116); t = 10 if not fold else 50
    j = body(hip, t, (236, 176), (144, 206), kb=(0, -1), sF='up')
    j['kF'], j['aF'] = (194, 140), (236, 168); j['tF'] = (242, 150)
    j['eF'], j['hF'] = ik(j['sh'], (j['sh'][0] + 20, j['sh'][1] + 40), UA, FA, (0, 1)); return j
h1, h2 = hs(False), hs(True)
F['hamstretch'] = [('Heel on a low box, leg straight', A + box(226, 290, 176) + S(h1, ('legF',))), ('Hinge forward with a flat back', A + box(226, 290, 176) + S(h2, ('legF',)) + arrow('M150 40 Q200 40 214 76'))]

# Dead hang
dh = P(hip=(176, 150), torso=0, lf=(4, 0), lb=(-2, 0), af=(180, 180), ab=(178, 180), footF='perp', footB='perp')
F['deadhang'] = [('Overhand grip, feet off the floor', ARROW + bar(dh['hF'][1] + 2) + S(dh, ('armF',))), ('Relax and let the shoulders open', ARROW + bar(dh['hF'][1] + 2) + S(dh, ('armF',)) + arrow('M250 80 L250 140'))]

# Foam roll — quads/hamstring on the roller
def fr(pos):
    j = dict(head=(76, 178), sh=(96, 190), hip=(162, 196)); j['eF'], j['hF'] = (98, 206), (126, 206)
    j['kF'], j['aF'], j['tF'] = (208, 194), (252, 190), (266, 206); j['kB'], j['aB'], j['tB'] = (206, 200), (250, 204), (262, 210)
    return j
roller = lambda x: f'<circle cx="{x}" cy="203" r="10" fill="#4B5260" stroke="{MID}" stroke-width="2"/>'
F['foamroll'] = [('Muscle on the roller, hands support', A + roller(200) + S(fr(0))), ('Roll slowly, pause on tight spots', A + roller(226) + S(fr(1)) + arrow('M180 160 L250 160', True))]
