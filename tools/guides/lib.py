G='#C9D0DB'; D2='#5B6372'; L='#5EA2FF'; W='#F2F4F7'; EQ='#6B7383'; DARK='#3A404B'
ARROW='<defs><marker id="ah" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#F2F4F7"/></marker></defs>'
def ln(pts,c=G,w=10): return f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def head(x,y,r=15,c=G): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def db(x,y,horiz=True):
    if horiz: return f'<rect x="{x-16}" y="{y-3}" width="32" height="6" rx="3" fill="{EQ}"/><rect x="{x-20}" y="{y-9}" width="8" height="18" rx="2" fill="{EQ}"/><rect x="{x+12}" y="{y-9}" width="8" height="18" rx="2" fill="{EQ}"/>'
    return f'<rect x="{x-3}" y="{y-16}" width="6" height="32" rx="3" fill="{EQ}"/><rect x="{x-9}" y="{y-20}" width="18" height="8" rx="2" fill="{EQ}"/><rect x="{x-9}" y="{y+12}" width="18" height="8" rx="2" fill="{EQ}"/>'
def dbe(x,y): return f'<circle cx="{x}" cy="{y}" r="10" fill="{EQ}"/><circle cx="{x}" cy="{y}" r="4" fill="#2A2F38"/>'
def dbr(x,y,ang): return f'<g transform="rotate({ang:.0f} {x} {y})">' + db(x,y) + '</g>'
def arrow(d,both=False): return f'<path d="{d}" fill="none" stroke="{W}" stroke-width="3" stroke-dasharray="7 6" marker-end="url(#ah)" {"marker-start=\"url(#ah)\"" if both else ""}/>'
ground='<line x1="16" y1="214" x2="324" y2="214" stroke="#2A2F38" stroke-width="3"/>'
def bench(x1,x2,y): return f'<rect x="{x1}" y="{y}" width="{x2-x1}" height="12" rx="4" fill="{EQ}"/><rect x="{x1+10}" y="{y+12}" width="8" height="{214-y-12}" fill="#4B5260"/><rect x="{x2-18}" y="{y+12}" width="8" height="{214-y-12}" fill="#4B5260"/>'
def txt(x,y,t,c='#9AA3B2',anchor='middle',size=15): return f'<text x="{x}" y="{y}" fill="{c}" font-family="Inter, sans-serif" font-size="{size}" font-weight="600" text-anchor="{anchor}">{t}</text>'
def plate(x,y,r=26): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{DARK}" stroke="{EQ}" stroke-width="4"/><circle cx="{x}" cy="{y}" r="5" fill="{EQ}"/>'

def side(j, work=()):
    """Side-view figure. j: head, sh, hip, kF,aF,tF (near leg), kB,aB,tB (far leg), eF,hF (near arm), eB,hB (far arm).
       work: subset of {'legF','legB','armF','armB'} drawn in blue."""
    c=lambda k,base: L if k in work else base
    s=''
    if 'eB' in j: s+=ln([j['sh'],j['eB'],j['hB']],c('armB',D2),8)
    if 'kB' in j: s+=ln([j['hip'],j['kB'],j['aB']],c('legB',D2)) + ln([j['aB'],j['tB']],c('legB',D2),8)
    s+=ln([j['sh'],j['hip']]) + head(*j['head'])
    if 'kF' in j: s+=ln([j['hip'],j['kF'],j['aF']],c('legF',G)) + ln([j['aF'],j['tF']],c('legF',G),8)
    if 'eF' in j: s+=ln([j['sh'],j['eF'],j['hF']],c('armF',G),8)
    return s

def front(j, work=()):
    """Front-view figure (athlete faces the viewer: their LEFT is on the viewer's RIGHT).
       j: head, neck, hipc, shL, shR, hipL, hipR, kL,aL,fL, kR,aR,fR, eL,hL, eR,hR"""
    c=lambda k: L if k in work else G
    s=ln([j['shR'],j['shL']],G,9) + ln([j['neck'],j['hipc']]) + ln([j['hipR'],j['hipL']],G,9) + head(*j['head'])
    s+=ln([j['hipL'],j['kL'],j['aL']],c('legL')) + ln([j['aL'],j['fL']],c('legL'),8)
    s+=ln([j['hipR'],j['kR'],j['aR']],c('legR')) + ln([j['aR'],j['fR']],c('legR'),8)
    if 'eL' in j: s+=ln([j['shL'],j['eL'],j['hL']],c('armL'),8)
    if 'eR' in j: s+=ln([j['shR'],j['eR'],j['hR']],c('armR'),8)
    return s
def fpose(x, top=32, hip=118, w=20):
    """basic standing front pose centred at x"""
    return dict(head=(x,top), neck=(x,top+20), hipc=(x,hip), shL=(x+w,top+22), shR=(x-w,top+22), hipL=(x+9,hip), hipR=(x-9,hip))
