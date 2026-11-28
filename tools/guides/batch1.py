from lib import *
def mv(j,dx=0,dy=0): return {k:(v[0]+dx,v[1]+dy) for k,v in j.items()}
F={}

# 1 Low pogos — side view
low=dict(head=(180,66),sh=(176,84),hip=(156,138),kF=(190,166),aF=(180,206),tF=(200,210),kB=(184,170),aB=(168,206),tB=(188,210),eF=(196,112),hF=(216,106),eB=(190,116),hB=(208,112))
air=mv(low,0,-14); air.update(aF=(180,194),tF=(194,206),aB=(168,194),tB=(182,206))
F['pogo']=[('Low stance',ARROW+ground+side(low)),('Quick bounce',ARROW+ground+side(air)+arrow('M244 160 L244 120',True)+txt(270,214,'stay low',anchor='middle',size=13))]

# 2 Lateral skater hop — front view (their left = viewer's right)
def skate(x, standing, lift):
    j=fpose(x, top=56, hip=134)
    j.update(eL=(x+30,96),hL=(x+40,118),eR=(x-30,96),hR=(x-40,116))
    sx = -1 if standing=='R' else 1
    st=dict(k=(x+sx*14,170),a=(x+sx*8,208),f=(x+sx*24,210))
    up=dict(k=(x-sx*18,166),a=(x-sx*4,186),f=(x-sx*14,190))
    if standing=='R': j.update(kR=st['k'],aR=st['a'],fR=st['f'],kL=up['k'],aL=up['a'],fL=up['f'])
    else: j.update(kL=st['k'],aL=st['a'],fL=st['f'],kR=up['k'],aR=up['a'],fR=up['f'])
    return j
s1=skate(100,'R',True); s3=skate(236,'L',True)
mid=fpose(170,top=36,hip=112); mid.update(kL=(186,140),aL=(180,168),fL=(192,170),kR=(154,140),aR=(160,168),fR=(148,170),eL=(196,74),hL=(206,56),eR=(144,74),hR=(134,56))
F['skater']=[('Load on right leg',ARROW+ground+front(s1)),
             ('Push sideways',ARROW+ground+front(mid)+arrow('M110 200 Q170 150 236 200')),
             ('Stick on left leg',ARROW+ground+front(s3,('legL',))+txt(236,30,'hold 2 s',W,size=14))]

# 3 10 m acceleration — side view
stance=dict(head=(176,70),sh=(172,88),hip=(150,140),kF=(196,166),aF=(196,208),tF=(216,210),kB=(150,176),aB=(124,206),tB=(142,210),eF=(190,116),hF=(208,110),eB=(182,118),hB=(200,114))
drive=dict(head=(214,60),sh=(200,78),hip=(156,128),kF=(200,140),aF=(190,178),tF=(208,180),kB=(130,168),aB=(108,204),tB=(124,210),eF=(214,98),hF=(232,82),eB=(172,104),hB=(156,124))
F['accel10']=[('TT stance',ARROW+ground+side(stance)),('Drive the first step',ARROW+ground+side(drive)+arrow('M244 150 L304 150'))]

# 4 Isometric squat pin push — side view, bar under the pins
rack='<rect x="112" y="24" width="8" height="190" fill="#4B5260"/><rect x="236" y="24" width="8" height="190" fill="#4B5260"/><rect x="104" y="54" width="148" height="7" rx="3" fill="#8A93A3"/>'
iso=dict(head=(192,78),sh=(178,94),hip=(144,140),kF=(194,160),aF=(178,208),tF=(198,210),kB=(188,164),aB=(170,208),tB=(190,210),eF=(170,112),hF=(162,94))
F['isosquat']=[('Under the pins, knees bent',ARROW+rack+plate(160,92)+ground+side(iso)),('Push up 5 s, full intent',ARROW+rack+plate(160,92)+ground+side(iso)+arrow('M290 120 L290 70')+txt(296,146,'5 s',W,size=14))]

# 5 Back squat — side view
up=dict(head=(180,28),sh=(176,48),hip=(172,114),kF=(178,160),aF=(176,206),tF=(196,210),kB=(174,162),aB=(170,206),tB=(190,210),eF=(170,72),hF=(162,52))
down=dict(head=(184,78),sh=(170,94),hip=(136,148),kF=(196,152),aF=(178,206),tF=(198,210),kB=(190,156),aB=(170,206),tB=(190,210),eF=(164,114),hF=(156,98))
F['squat']=[('Stand tall, bar on upper back',ARROW+plate(162,50)+ground+side(up)),('Sit down, thighs level',ARROW+plate(154,98)+ground+side(down)+arrow('M254 70 L254 140',True))]

# 6 Kickstand RDL — side view, left (near) leg works
k1=dict(head=(180,28),sh=(180,48),hip=(176,114),kF=(180,162),aF=(182,206),tF=(202,210),kB=(160,160),aB=(146,198),tB=(156,210),eF=(184,82),hF=(182,116),eB=(178,82),hB=(176,116))
k2=dict(head=(222,74),sh=(204,86),hip=(148,112),kF=(176,160),aF=(182,206),tF=(202,210),kB=(136,160),aB=(122,198),tB=(132,210),eF=(206,118),hF=(204,152),eB=(200,118),hB=(198,152))
F['kickstand']=[('Stand, back foot as a kickstand',ARROW+ground+side(k1,('legF',))+db(182,122)),('Hips back, flat back',ARROW+ground+side(k2,('legF',))+db(204,158)+arrow('M150 82 L108 82'))]

# 7 Lateral lunge (goblet) — front view, sit into the left hip
l1=fpose(170,top=34,hip=118); l1.update(kL=(194,164),aL=(206,208),fL=(222,210),kR=(146,164),aR=(134,208),fR=(118,210),eL=(184,86),hL=(174,74),eR=(156,86),hR=(166,74))
l2=fpose(204,top=74,hip=150); l2.update(kL=(238,170),aL=(236,208),fL=(252,210),kR=(170,176),aR=(130,206),fR=(114,210),eL=(218,124),hL=(208,112),eR=(190,124),hR=(200,112))
F['latlunge']=[('Feet wide, DB at chest',ARROW+ground+front(l1)+db(170,72,False)),('Sit into the left hip',ARROW+ground+front(l2,('legL',))+db(204,110,False)+arrow('M130 40 L180 40'))]

# 8 Suitcase carry — front view, DB in the left hand
c1=fpose(170,top=32,hip=118); c1.update(kL=(180,164),aL=(180,208),fL=(196,210),kR=(160,164),aR=(160,208),fR=(144,210),eL=(198,86),hL=(198,122),eR=(142,86),hR=(140,116))
c2=dict(c1); c2.update(kR=(156,154),aR=(160,192),fR=(144,196))
line='<line x1="170" y1="10" x2="170" y2="214" stroke="#6B7383" stroke-width="2" stroke-dasharray="5 6"/>'
F['suitcase']=[('Heavy DB in one hand',ARROW+ground+front(c1,('armL',))+db(198,130,True)),('Walk tall, no leaning',ARROW+ground+line+front(c2,('armL',))+db(198,130,True)+txt(264,190,'30 m',W,size=14))]

# 9 Side plank — front view, on the left forearm
p1=dict(head=(70,148),sh=(92,164),hip=(186,198),kF=(240,204),aF=(292,206),tF=(304,198),eF=(98,206),hF=(132,206),eB=(120,186),hB=(150,196))
p2=dict(head=(70,128),sh=(92,146),hip=(186,170),kF=(240,190),aF=(292,206),tF=(304,198),eF=(98,206),hF=(132,206),eB=(122,166),hB=(150,170))
F['sideplank']=[('Forearm under shoulder',ARROW+ground+side(p1,('armF',))),('Lift hips, straight line',ARROW+ground+side(p2,('armF',))+arrow('M186 206 L186 186')+'<line x1="80" y1="136" x2="300" y2="200" stroke="#6B7383" stroke-width="2" stroke-dasharray="5 6"/>')]

def grid(key):
    return '<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px">'+''.join(f'<div><div style="font:700 11px sans-serif;letter-spacing:1px;color:#9AA3B2;margin-bottom:4px">{i+1} · {l.upper()}</div><svg viewBox="0 0 340 230" style="display:block;width:100%;background:#171A20;border-radius:14px">{s}</svg></div>' for i,(l,s) in enumerate(F[key]))+'</div>'
if __name__=='__main__':
    open('b1.html','w').write('<html><body style="background:#0E1014;width:358px;padding:16px;display:flex;flex-direction:column;gap:14px">'+''.join(f'<div style="color:#fff;font:700 14px sans-serif">{k}</div>'+grid(k) for k in F)+'</body></html>')
