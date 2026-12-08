"""Coded illustrations (inline SVG + CSS hover animation). `out` maps slug -> svg markup."""
import math, re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
B7,B6,B2,B0,B4,B3,N9,N7,N5,N1,N0,N2,G5,G0,G2,G7,O5,O0,O2,O7='#254bc1','#2b5af9','#bed2ff','#eef4ff','#5f87ff','#9dbefd','#16294a','#334458','#516b86','#e2e8ef','#f2f5f8','#c7d2df','#249875','#eef8f3','#bfe6d3','#11664e','#f58a24','#fff5e9','#ffd7a3','#9b4a0b'
_ic={}
def _inner(n):
    if n not in _ic:
        s=re.sub(r'<!--.*?-->','',(root/f'assets/icons/{n}.svg').read_text(),flags=re.S); _ic[n]=' '.join(re.search(r'<svg[^>]*>(.*)</svg>',s,re.S).group(1).split())
    return _ic[n]
def ic(n,cx,cy,s,c=N7,cls=''): return f'<svg class="ic {cls}" x="{cx-s/2:.1f}" y="{cy-s/2:.1f}" width="{s}" height="{s}" viewBox="0 0 24 24" style="color:{c}">{_inner(n)}</svg>'
MARK=' '.join(re.search(r'<svg[^>]*>(.*)</svg>',(root/'assets/logo/hospital-mark.svg').read_text(),re.S).group(1).split())
def glow(cx,cy,r): return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#g)"/>'
def pw(t): return 28+len(t)*6.7
def pill(t,cx,cy,fill='#fff',stroke=N1,c=N9,cls='',w=None,icon=None,flag=None):
    w=w or pw(t)+(30 if flag else 22 if icon else 0); tx=cx+(15 if flag else 11 if icon else 0)
    extra=ic(icon,cx-w/2+22,cy,16,c) if icon else (FLAG[flag](cx-w/2+13,cy-8) if flag else '')
    return f'<g class="pill {cls}"><rect x="{cx-w/2:.1f}" y="{cy-16}" width="{w:.1f}" height="32" rx="16" fill="{fill}" stroke="{stroke}"/>{extra}<text x="{tx:.1f}" y="{cy+4.5}" text-anchor="middle" font-size="13" fill="{c}">{t}</text></g>'
def _fl(body): return lambda x,y: f'<svg x="{x:.1f}" y="{y:.1f}" width="22" height="16" viewBox="0 0 22 16"><clipPath id="fc"><rect width="22" height="16" rx="3"/></clipPath><g clip-path="url(#fc)">{body}</g><rect x=".5" y=".5" width="21" height="15" rx="2.5" fill="none" stroke="{N1}"/></svg>'
FLAG={'Mexico':_fl('<rect width="22" height="16" fill="#fff"/><rect width="7.3" height="16" fill="#006847"/><rect x="14.7" width="7.3" height="16" fill="#ce1126"/><circle cx="11" cy="8" r="1.6" fill="#a8763e"/>'),
 'Costa Rica':_fl('<rect width="22" height="16" fill="#002b7f"/><rect y="2.7" width="22" height="10.6" fill="#fff"/><rect y="5.3" width="22" height="5.4" fill="#ce1126"/>'),
 'Turkey':_fl('<rect width="22" height="16" fill="#e30a17"/><circle cx="8.5" cy="8" r="4" fill="#fff"/><circle cx="9.6" cy="8" r="3.2" fill="#e30a17"/><circle cx="13.2" cy="8" r="1.2" fill="#fff"/>'),
 'Thailand':_fl('<rect width="22" height="16" fill="#a51931"/><rect y="2.7" width="22" height="10.6" fill="#fff"/><rect y="5.3" width="22" height="5.4" fill="#2d2a4a"/>'),
 'South Korea':_fl('<rect width="22" height="16" fill="#fff"/><path d="M7.4 8a3.600 3.600 0 0 1 7.200 0z" fill="#cd2e3a"/><path d="M7.400 8a3.600 3.600 0 0 0 7.200 0z" fill="#0047a0"/>')}
def logo(cx,cy,s): m=s*.5; return f'<rect class="sh2" x="{cx-s/2}" y="{cy-s/2}" width="{s}" height="{s}" rx="{s*.27:.1f}" fill="#fff"/><svg x="{cx-m/2+s*.035:.1f}" y="{cy-m/2:.1f}" width="{m}" height="{m}" viewBox="0 0 417 420">{MARK}</svg>'
def wrap(name,body,cls='',vb='0 0 800 600'):
    if 'cyc' in cls: body=re.sub(r'(<path d="[^"]+" (?:fill="none" )?stroke="#2b5af9" stroke-width="2(?:\.5)?")/>',r'\1 class="dr" pathLength="1"/>',body)
    return f'<svg class="ill ill--{name} {cls}" xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{name.replace("-"," ")}"><defs><radialGradient id="g"><stop offset="0" stop-color="{B4}" stop-opacity=".22"/><stop offset="1" stop-color="{B4}" stop-opacity="0"/></radialGradient></defs>{body}</svg>'
def halo(x,y,r): return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="none" stroke="{B2}" stroke-width="3"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r+12}" fill="none" stroke="{B2}" stroke-dasharray="2 6"/>'
out={}
# ---- globe
cx,cy=400,300; b=glow(cx,cy,230)+f'<circle cx="{cx}" cy="{cy}" r="200" fill="none" stroke="{B2}" stroke-width="1.5"/>'
for rx,ry in ((200,74),(200,140),(74,200),(140,200)): b+=f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{N1}"/>'
b+=f'<circle cx="{cx}" cy="{cy}" r="250" fill="none" stroke="{N2}" stroke-dasharray="2 7"/>'
for i,(lb,a) in enumerate((('Mexico',-158),('Costa Rica',-98),('Turkey',-28),('Thailand',38),('South Korea',118))):
    t=math.radians(a); x,y=cx+200*math.cos(t),cy+200*math.sin(t); w=pw(lb)+30
    px=x+(w/2+18 if math.cos(t)>.2 else -(w/2+18) if math.cos(t)<-.2 else 0); py=y+((38 if math.sin(t)>0 else -38) if abs(math.cos(t))<=.2 else 0)
    d=f'M{cx} {cy} Q{(cx+x)/2+30*math.sin(t):.0f} {(cy+y)/2-30*math.cos(t):.0f} {x:.0f} {y:.0f}'
    b+=f'<g class="it{" rest" if i==0 else ""}" style="--i:{i}"><path d="{d}" fill="none" stroke="{B3}" stroke-width="1.5" stroke-dasharray="2 6"/><circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{B3}"/>{pill(lb,round(px),round(py),flag=lb)}<g class="on"><path d="{d}" fill="none" stroke="{B6}" stroke-width="2"/><circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="{B6}"/><rect x="{px-w/2-6:.0f}" y="{py-22:.0f}" width="{w+12:.0f}" height="44" rx="22" fill="none" stroke="{B2}" stroke-width="3"/>{pill(lb,round(px),round(py),stroke=B6,flag=lb)}</g></g>'
out['care-around-the-world']=wrap('globe',b+logo(cx,cy,100),'cyc cyc5')
# ---- claim
b=glow(560,300,260)+f'<g class="from"><rect class="sh1" x="96" y="160" width="236" height="280" rx="28" fill="#fff" stroke="{N5}" stroke-width="1.5" stroke-dasharray="5 6"/><circle cx="214" cy="226" r="32" fill="{N0}"/>{ic("user",214,226,24,N5)}<rect x="154" y="282" width="120" height="12" rx="6" fill="{N2}"/><rect x="174" y="306" width="80" height="10" rx="5" fill="{N1}"/><rect x="136" y="346" width="156" height="10" rx="5" fill="{N1}"/><rect x="136" y="366" width="120" height="10" rx="5" fill="{N1}"/>{pill("Not claimed",214,404,O0,O2,O7)}</g>'
b+=f'<path d="M344 300H358M434 300H448" stroke="{B3}" stroke-width="1.5" stroke-dasharray="2 5"/><path class="go a" d="M344 300H358" stroke="{B6}" stroke-width="2" pathLength="1"/><path class="go b" d="M434 300H448" stroke="{B6}" stroke-width="2" pathLength="1"/><circle cx="396" cy="300" r="34" fill="none" stroke="{B2}" stroke-width="3"/><g class="tick"><circle class="disc" cx="396" cy="300" r="26" fill="#fff" stroke="{B3}" stroke-width="1.5"/>{ic("check",396,300,22,B3,"mark")}</g>'
b+=f'<g class="to"><rect class="halo" x="452" y="152" width="252" height="296" rx="36" fill="none" stroke="{B2}" stroke-width="3"/><rect class="sh2 card" x="460" y="160" width="236" height="280" rx="28" fill="#fff" stroke="{B3}" stroke-width="1.5"/><circle cx="578" cy="226" r="32" fill="{B0}"/>{ic("user",578,226,24,B6)}<text x="578" y="290" text-anchor="middle" font-size="16" font-weight="500" fill="{N9}">Dr. Maya Chen</text><text x="578" y="310" text-anchor="middle" font-size="13" fill="{N5}">Dentist · Brooklyn, NY</text><rect x="500" y="336" width="156" height="10" rx="5" fill="{B0}"/><rect x="500" y="356" width="120" height="10" rx="5" fill="{B0}"/><g class="ver"><rect x="524" y="388" width="108" height="32" rx="16" fill="#fff" stroke="{N1}"/>{ic("badge-check",546,404,16,"currentColor")}<text x="560" y="408.5" font-size="13" fill="currentColor">Verified</text></g></g>'
b+=pill("Find your profile",214,500)+pill("Confirm it is you",396,500,B6,"none","#fff")+pill("Manage it",578,500)+f'<path d="M286 500h36M468 500h52" stroke="{B3}" stroke-width="1.5"/>'
out['claim-your-profile']=wrap('claim',b)
# ---- requests
b=glow(400,200,260)+f'<path d="M150 150V470" stroke="{B2}" stroke-width="1.5" stroke-dasharray="2 6"/>'
for i,(nm,sub,st,col) in enumerate((('Maya Chen','Dental implants · Tue, 10:30','New request',(B0,B2,B7)),('Daniel Ortiz','Cleaning · Wed, 14:00','Confirmed',(G0,G2,G7)),('Priya Nair','Consultation · Thu, 09:15','Pending',(O0,O2,O7)),('Tom Becker','Whitening · Fri, 16:45','Confirmed',(G0,G2,G7)))):
    y=112+i*92; w=pw(st)
    b+=f'<g class="it{" rest" if i==0 else ""}" style="--i:{i}"><rect class="sh1" x="190" y="{y}" width="452" height="76" rx="22" fill="#fff" stroke="{N1}"/><circle cx="228" cy="{y+38}" r="22" fill="{B0}"/>{ic("user",228,y+38,20,B6)}<text x="264" y="{y+32}" font-size="15" font-weight="500" fill="{N9}">{nm}</text><text x="264" y="{y+52}" font-size="13" fill="{N5}">{sub}</text><rect x="{626-w:.0f}" y="{y+22}" width="{w:.0f}" height="32" rx="16" fill="{col[0]}" stroke="{col[1]}"/><text x="{626-w/2:.0f}" y="{y+42.5}" text-anchor="middle" font-size="13" fill="{col[2]}">{st}</text><circle cx="150" cy="{y+38}" r="4" fill="{B2}"/><g class="on"><rect x="182" y="{y-8}" width="468" height="92" rx="30" fill="none" stroke="{B2}" stroke-width="3"/><rect x="190" y="{y}" width="452" height="76" rx="22" fill="none" stroke="{B6}" stroke-width="1.5"/><circle cx="150" cy="{y+38}" r="6" fill="{B6}"/></g></g>'
b+=f'<circle cx="150" cy="84" r="36" fill="none" stroke="{B2}" stroke-width="3"/><circle cx="150" cy="84" r="28" fill="{B6}"/>{ic("inbox",150,84,22,"#fff")}{pill("12 new this week",560,78)}'
out['every-request-in-one-list']=wrap('requests',b,'cyc cyc4')
# ---- reviews
def rc(x,y,rot,nm,l1,l2,cls): return f'<g class="side {cls}"><g transform="rotate({rot} {x+135} {y+70})"><rect class="sh1" x="{x}" y="{y}" width="270" height="140" rx="24" fill="#fff" stroke="{N1}"/><circle cx="{x+40}" cy="{y+40}" r="20" fill="{B0}"/>{ic("user",x+40,y+40,18,B6)}<text x="{x+72}" y="{y+34}" font-size="14" font-weight="500" fill="{N9}">{nm}</text>'+''.join(ic("star",x+79+i*16,y+50,13,O5) for i in range(5))+f'<text x="{x+24}" y="{y+94}" font-size="13" fill="{N5}">{l1}</text><text x="{x+24}" y="{y+112}" font-size="13" fill="{N5}">{l2}</text></g></g>'
b=glow(400,300,280)+rc(40,150,5,'Daniel O.','Clear about costs before','the first visit.','l')+rc(496,330,-5,'Priya N.','Booked in two minutes,','seen the same week.','r')
b+=f'<g class="main"><rect x="262" y="172" width="276" height="256" rx="40" fill="none" stroke="{B2}" stroke-width="3"/><rect class="sh2" x="270" y="180" width="260" height="240" rx="32" fill="#fff" stroke="{B6}" stroke-width="1.5"/><text x="400" y="272" text-anchor="middle" font-size="64" font-weight="250" fill="{N9}">4.9</text>'+''.join(f'<g class="star" style="--i:{i}">{ic("star",348+i*26,310,22,O5)}</g>' for i in range(5))+f'<text x="400" y="354" text-anchor="middle" font-size="14" fill="{N5}">128 verified reviews</text>{pill("Verified patients",400,386,B0,B2,B7,icon="badge-check")}</g>'
out['reviews-patients-trust']=wrap('reviews',b)
# ---- verification
b=glow(400,300,280)+f'<path d="M232 330H362" stroke="{B6}" stroke-width="2"/><path d="M438 330H568" stroke="{N2}" stroke-width="1.5" stroke-dasharray="2 7"/><path class="go" d="M438 330H568" stroke="{B6}" stroke-width="2" pathLength="1"/><circle cx="200" cy="330" r="32" fill="{B6}"/>{ic("check",200,330,24,"#fff")}{halo(400,330,50)}<circle class="sh2" cx="400" cy="330" r="38" fill="#fff" stroke="{B6}" stroke-width="2"/>{ic("file-text",400,330,28,B6)}<circle class="sh1" cx="600" cy="330" r="32" fill="#fff" stroke="{N2}"/>{ic("shield",600,330,24,B3,"sh-off")}<g class="done"><circle cx="600" cy="330" r="32" fill="{G5}"/>{ic("check",600,330,24,"#fff")}</g>'
b+=f'<text x="200" y="392" text-anchor="middle" font-size="14" fill="{N7}">Documents sent</text><text x="400" y="424" text-anchor="middle" font-size="14" font-weight="500" fill="{N9}">In review</text><text x="600" y="392" text-anchor="middle" font-size="14" fill="{N5}">Verified</text><path d="M400 200V262" stroke="{B3}" stroke-width="1.5" stroke-dasharray="2 6"/><rect class="sh2" x="304" y="100" width="192" height="100" rx="20" fill="#fff" stroke="{N1}"/><rect x="320" y="116" width="40" height="40" rx="12" fill="{B0}"/>{ic("upload",340,136,20,B6)}<text x="372" y="133" font-size="14" font-weight="500" fill="{N9}">License.pdf</text><text x="372" y="151" font-size="12" fill="{N5}">Uploaded today</text><rect x="320" y="172" width="160" height="8" rx="4" fill="{B0}"/><rect class="bar" x="320" y="172" width="160" height="8" rx="4" fill="{B6}"/><g class="wait">{pill("1 to 2 business days",400,480,O0,O2,O7,icon="clock")}</g><g class="done">{pill("Verified",400,480,G5,"none","#fff",icon="badge-check")}</g>'
out['verification-step-by-step']=wrap('verify',b)
# ---- workspace
def wedge(cx,cy,a):
    t=math.radians(a); ux,uy=math.cos(t),math.sin(t); px,py=-uy,ux; P=lambda r,w:f'{cx+r*ux+w*px:.1f} {cy+r*uy+w*py:.1f}'
    return f'M{P(150,-34)}L{P(150,34)}L{P(40,12)}L{P(40,-12)}Z'
cx,cy=400,300; b=glow(cx,cy,220)+f'<circle cx="{cx}" cy="{cy}" r="150" fill="none" stroke="{B2}" stroke-width="1.5"/><circle cx="{cx}" cy="{cy}" r="222" fill="none" stroke="{N2}" stroke-dasharray="2 7"/>'
ring=[('inbox','Requests',-90),('star','Reviews',-30),('calendar','Calendar',30),('credit-card','Billing',90),('users','Team',150),('user','Profile',210)]
for i,(icn,lb,a) in enumerate(ring):
    t=math.radians(a); x,y=cx+150*math.cos(t),cy+150*math.sin(t); lx=x if a in(-90,90) else cx+(182+pw(lb)/2+12)*math.cos(t)/abs(math.cos(t)) ; ly=y-78 if a==-90 else y+62 if a==90 else y
    b+=f'<g class="it{" rest" if i==0 else ""}" style="--i:{i}"><g class="on"><path class="wedge" d="{wedge(cx,cy,a)}" fill="{B6}" fill-opacity=".1"/>{halo(x,y,44)}</g><circle class="sh1" cx="{x:.0f}" cy="{y:.0f}" r="32" fill="#fff" stroke="{N1}"/>{ic(icn,round(x),round(y),24,N7)}{pill(lb,round(lx),round(ly))}<g class="on"><circle cx="{x:.0f}" cy="{y:.0f}" r="32" fill="{B6}"/>{ic(icn,round(x),round(y),24,"#fff")}{pill(lb,round(lx),round(ly),B6,"none","#fff")}</g></g>'
out['your-practice-one-workspace']=wrap('workspace',b+logo(cx,cy,100),'cyc cyc6')
# ---- find care
cx,cy,J,y0=400,456,312,132; b=glow(cx,cy,220); N=[('message-square','AI chat',120),('search','Search',260),('shield','Insurance',400),('map-pin','Near me',540),('star','Reviews',680)]
def fd(x): return f'M{x} {y0+46}L{cx} {J}' if x==cx else f'M{x} {y0+46}C{x} {y0+150} {cx} {J-110} {cx} {J}'
b+=''.join(f'<path d="{fd(x)}" fill="none" stroke="{B3}" stroke-width="1.5"/>' for _,_,x in N)+f'<path d="M{cx} {J}V{cy-54}" stroke="{B6}" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="82" fill="none" stroke="{B2}" stroke-width="1.5"/><circle cx="{cx}" cy="{cy}" r="104" fill="none" stroke="{B2}" stroke-dasharray="2 6"/>'
for i,(icn,lb,x) in enumerate(N):
    b+=f'<g class="it{" rest" if i==2 else ""}" style="--i:{i}"><circle class="sh1" cx="{x}" cy="{y0}" r="44" fill="#fff" stroke="{N1}"/>{ic(icn,x,y0,26,B6)}<text x="{x}" y="{y0-58}" text-anchor="middle" font-size="14" fill="{N7}">{lb}</text><circle cx="{x}" cy="{y0+46}" r="3.5" fill="{B6}"/><g class="on"><path d="{fd(x)}" fill="none" stroke="{B6}" stroke-width="2.5"/><circle cx="{x}" cy="{y0}" r="52" fill="none" stroke="{B2}" stroke-width="3"/><circle cx="{x}" cy="{y0}" r="44" fill="{B6}"/>{ic(icn,x,y0,26,"#fff")}</g></g>'
b+=f'<circle cx="{cx}" cy="{J}" r="10" fill="#fff" stroke="{B2}" stroke-width="3"/><circle cx="{cx}" cy="{J}" r="5" fill="{B6}"/>'+logo(cx,cy,108)
out['one-place-to-find-care']=wrap('find',b,'cyc cyc5')
# ---- insurance
Y=300; xs=[96,216,336,456]; ys=[Y+26,Y-26,Y+26,Y-26]; d=f'M16 {Y+26}L{xs[0]} {ys[0]}'
for i in range(1,4): mx=(xs[i-1]+xs[i])/2; d+=f'C{mx} {ys[i-1]} {mx} {ys[i]} {xs[i]} {ys[i]}'
d+=f'C520 {Y-26} 540 {Y} 588 {Y}'; b=glow(676,Y,230)+f'<path d="{d}" fill="none" stroke="{B3}" stroke-width="1.5"/><path class="go" d="{d}" fill="none" stroke="{B6}" stroke-width="2" pathLength="1"/>'
for i,n in enumerate(('aetna','cigna','unitedhealthcare','medicare')): b+=f'<g class="tile" style="--i:{i}"><circle class="sh1" cx="{xs[i]}" cy="{ys[i]}" r="52" fill="#fff" stroke="{N1}"/><image href="assets/logos-insurers/{n}.png" x="{xs[i]-36}" y="{ys[i]-16}" width="72" height="32" preserveAspectRatio="xMidYMid meet"/></g>'
b+=f'<circle cx="676" cy="{Y}" r="88" fill="none" stroke="{B2}" stroke-width="1.5"/><circle cx="676" cy="{Y}" r="112" fill="none" stroke="{B2}" stroke-dasharray="2 6"/>'+logo(676,Y,120)+pill("10,000+ plans",xs[1],Y-112)+f'<g class="wait">{pill("Checking your plan",676,Y+140,"#fff",N1,N5)}</g><g class="done">{pill("In network",676,Y+140,G5,"none","#fff",icon="check")}</g>'
out['insurance-checked-in-one-place']=wrap('insurance',b)
# ---- locations
cx,cy,R=400,452,250; b=glow(cx,cy,220)+f'<circle cx="{cx}" cy="{cy}" r="150" fill="none" stroke="{N1}"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{B2}" stroke-width="1.5"/><circle cx="{cx}" cy="{cy}" r="{R+78}" fill="none" stroke="{N2}" stroke-dasharray="2 7"/>'
for i,(lb,a) in enumerate((('Jersey City',-150),('Queens',-120),('Brooklyn',-90),('Manhattan',-60),('Bronx',-30))):
    t=math.radians(a); x,y=cx+R*math.cos(t),cy+R*math.sin(t); lx,ly=cx+(R+64)*math.cos(t),cy+(R+64)*math.sin(t)
    if a==-90: lx,ly=x,y-74
    b+=f'<g class="it{" rest" if a==-90 else ""}" style="--i:{i}"><path d="M{cx} {cy}L{x:.0f} {y:.0f}" stroke="{B3}" stroke-width="1.5" stroke-dasharray="2 6"/><circle class="sh1" cx="{x:.0f}" cy="{y:.0f}" r="28" fill="#fff" stroke="{N1}"/>{ic("map-pin",round(x),round(y),22,B6)}{pill(lb,round(lx),round(ly))}<g class="on"><path d="M{cx} {cy}L{x:.0f} {y:.0f}" stroke="{B6}" stroke-width="2"/>{halo(x,y,44)}<circle cx="{x:.0f}" cy="{y:.0f}" r="34" fill="{B6}"/>{ic("map-pin",round(x),round(y),26,"#fff")}{pill(lb,round(lx),round(ly),B6,"none","#fff")}</g></g>'
b+=f'<rect class="sh2" x="{cx-48}" y="{cy-48}" width="96" height="96" rx="26" fill="#fff"/>{ic("building",cx,cy,36,B6)}'+pill("5 locations",cx,cy+78)
out['every-location-on-one-profile']=wrap('locations',b,'cyc cyc5')
# ---- booking
b=glow(400,300,300)+pill("30 min visit",400,62,icon="clock",c=N9)+f'<rect class="sh2" x="170" y="100" width="460" height="372" rx="28" fill="#fff" stroke="{N1}"/><text x="198" y="142" font-size="18" font-weight="500" fill="{N9}">December</text>{ic("chevron-left",558,136,18,N5)}{ic("chevron-right",594,136,18,N5)}'
T=['09:00','10:30','13:00','15:30']; av={(0,1):None,(1,1):0,(1,2):None,(2,0):1,(3,2):2,(3,3):None,(4,1):3,(5,0):None}
for dd,dn in enumerate(('Mon','Tue','Wed','Thu','Fri','Sat')):
    x=198+dd*70; b+=f'<text x="{x+31}" y="178" text-anchor="middle" font-size="12" fill="{N5}">{dn}</text><text x="{x+31}" y="200" text-anchor="middle" font-size="15" fill="{N9}">{8+dd}</text>'
    for tt in range(4):
        y=224+tt*56
        if (dd,tt) in av:
            k=av[(dd,tt)]; base=f'<rect x="{x}" y="{y}" width="62" height="44" rx="14" fill="{B0}" stroke="{B2}"/><text x="{x+31}" y="{y+27}" text-anchor="middle" font-size="13" fill="{B7}">{T[tt]}</text>'
            b+= base if k is None else f'<g class="it{" rest" if k==0 else ""}" style="--i:{k}">{base}<g class="on"><rect x="{x-6}" y="{y-6}" width="74" height="56" rx="20" fill="none" stroke="{B2}" stroke-width="3"/><rect x="{x}" y="{y}" width="62" height="44" rx="14" fill="{B6}"/><text x="{x+31}" y="{y+27}" text-anchor="middle" font-size="13" fill="#fff">{T[tt]}</text></g></g>'
        else: b+=f'<rect x="{x}" y="{y}" width="62" height="44" rx="14" fill="{N0}"/><rect x="{x+23}" y="{y+21}" width="16" height="2" rx="1" fill="{N2}"/>'
b+=f'<path d="M400 472V502" stroke="{B3}" stroke-width="1.5" stroke-dasharray="2 6"/>'+pill("Time confirmed",400,520,G5,"none","#fff",icon="check")
out['book-a-time-that-works']=wrap('booking',b,'cyc cyc4')
# ---- dental
cx,cy,R=400,300,170; b=glow(cx,cy,220)+f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{B2}" stroke-width="1.5"/><circle cx="{cx}" cy="{cy}" r="{R+66}" fill="none" stroke="{N2}" stroke-dasharray="2 7"/>'
for i,(lb,a) in enumerate((('Implants',-90),('Veneers',-18),('Crowns',54),('Whitening',126),('Braces',198))):
    t=math.radians(a); x,y=cx+R*math.cos(t),cy+R*math.sin(t); dd=R+34+pw(lb)/2*abs(math.cos(t))+16*abs(math.sin(t)); lx,ly=cx+dd*math.cos(t),cy+dd*math.sin(t)
    b+=f'<g class="it{" rest" if i==0 else ""}" style="--i:{i}"><circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#fff" stroke="{B4}" stroke-width="2"/>{pill(lb,round(lx),round(ly))}<g class="on"><path d="M{cx} {cy}L{x:.0f} {y:.0f}" stroke="{B6}" stroke-width="2"/><circle cx="{x:.0f}" cy="{y:.0f}" r="18" fill="none" stroke="{B2}" stroke-width="3"/><circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="{B6}"/>{pill(lb,round(lx),round(ly),B6,"none","#fff")}</g></g>'
b+=f'<circle class="sh2" cx="{cx}" cy="{cy}" r="58" fill="#fff"/><g class="tooth"><svg x="{cx-28}" y="{cy-27}" width="56" height="56" viewBox="0 0 40 40"><path d="M9.71 2C4.57 2 2 7.14 2 14.86C2 27.71 7.14 38 12.29 38C16.14 38 16.14 30.29 20 30.29C23.86 30.29 23.86 38 27.71 38C32.86 38 38 27.71 38 14.86C38 7.14 35.43 2 30.29 2C26.43 2 25.14 4.57 20 4.57C14.86 4.57 13.57 2 9.71 2Z" fill="{B6}"/><path d="M8 15C8 10.500 9.500 7.500 12 7" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="2.200" stroke-linecap="round"/></svg></g><path class="spark s1" d="M{cx+38} {cy-52}q2 12 14 14q-12 2 -14 14q-2 -12 -14 -14q12 -2 14 -14z" fill="{B4}"/><path class="spark s2" d="M{cx-44} {cy-34}q1 6 7 7q-6 1 -7 7q-1 -6 -7 -7q6 -1 7 -7z" fill="{B3}"/>'+pill("Local and abroad",cx,cy+96)
out['dental-care-one-search']=wrap('dental',b,'cyc cyc5')
# ---- patient and provider
P=[(267,205,'patients/patient-07-woman-denim-jacket-smiling','p'),(373,205,'doctors/doctor-12-female-doctor-arms-crossed-clinic',''),(214,311,'patients/patient-04-man-arms-crossed-leaning-wall',''),(426,311,'doctors/doctor-07-mature-male-doctor-at-desk',''),(267,417,'doctors/doctor-08-doctor-crossed-arms-stethoscope',''),(373,417,'patients/patient-18-woman-smiling-outdoors','d')]
b=f'<defs><clipPath id="tile"><rect width="94" height="94" rx="24"/></clipPath><pattern id="hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><rect width="8" height="8" fill="#fff"/><path d="M0 0H8" stroke="{N0}" stroke-width="3"/></pattern></defs>'
for (x,y) in [(107+106*i,99) for i in range(5)]+[(161,205),(479,205),(108,311),(532,311),(161,417),(479,417)]+[(107+106*i,523) for i in range(5)]:
    b+=f'<rect x="{x}" y="{y}" width="94" height="94" rx="24" fill="url(#hatch)" stroke="{N2}" stroke-dasharray="3 3" opacity="{.45 if y in (99,523) else .9}"/>'
for x,y,src,k in P: b+=f'<g class="tile {k}"><rect class="glowr" x="{x-4}" y="{y-4}" width="102" height="102" rx="28" fill="none" stroke="{B2}" stroke-width="3"/><rect class="sh2" x="{x}" y="{y}" width="94" height="94" rx="24" fill="#fff"/><g transform="translate({x} {y})" clip-path="url(#tile)"><image href="assets/photos/thumbs/{src}.jpg" width="94" height="94" preserveAspectRatio="xMidYMid slice"/></g></g>'
b+=f'<rect class="sh2" x="320" y="311" width="94" height="94" rx="24" fill="#fff"/><svg x="345.300" y="334" width="48" height="48" viewBox="0 0 417 420">{MARK}</svg>'
b+=f'<g class="tag tp"><path d="M256 240l-5 14-3-8-8-2z" fill="{B6}"/>{pill("Patient",178,278,N0,N1,N9)}</g><g class="tag td"><path d="M466 514l5 14 3-8 8-2z" fill="{N7}"/>{pill("Doctor",540,544,N0,N1,N9)}</g>'
out['patient-and-provider']=wrap('pp',b,vb='-65 36 861 646')

# ---- helpers for the profile, conversation and schedule set
def photo(x,y,s,src,rx=None,idn='c'):
    rx=rx or s*.26; return f'<clipPath id="{idn}"><rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{rx:.0f}"/></clipPath><image href="assets/photos/thumbs/{src}.jpg" x="{x}" y="{y}" width="{s}" height="{s}" preserveAspectRatio="xMidYMid slice" clip-path="url(#{idn})"/><rect x="{x}" y="{y}" width="{s}" height="{s}" rx="{rx:.0f}" fill="none" stroke="{N1}"/>'
def badge(cx,cy,r=13):
    k=r*2.3/24; return f'<g transform="translate({cx-12*k:.1f} {cy-12*k:.1f}) scale({k:.3f})"><path d="M3.85 8.62a4 4 0 0 1 4.78-4.77 4 4 0 0 1 6.74 0 4 4 0 0 1 4.78 4.78 4 4 0 0 1 0 6.74 4 4 0 0 1-4.77 4.78 4 4 0 0 1-6.75 0 4 4 0 0 1-4.78-4.77 4 4 0 0 1 0-6.76Z" fill="{B6}" stroke="#fff" stroke-width="2.200"/><path d="m8.800 12.200 2.300 2.300 4.300-4.600" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>'
def tx(t,x,y,s=14,c=N9,w=400,a='middle'): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{s}" font-weight="{w}" fill="{c}">{t}</text>'
# ---- get discovered
b=glow(400,300,270)+f'<g class="back"><rect x="282" y="150" width="252" height="316" rx="28" fill="#fff" stroke="{N1}" transform="rotate(5 408 308)"/></g>'
b+=f'<g class="card"><rect class="ring" x="264" y="126" width="272" height="348" rx="34" fill="none" stroke="{B2}" stroke-width="3"/><rect class="sh1" x="270" y="132" width="260" height="336" rx="28" fill="#fff"/>{photo(352,164,96,"doctors/doctor-05-young-female-general-doctor",idn="dc")}<g class="bdg">{badge(444,256)}</g>{tx("Dr. Emily Carter",400,300,20,N9,500)}{tx("Family medicine",400,324,14,N5)}<path d="M302 348H498" stroke="{N1}"/><g class="row r1">{ic("map-pin",316,372,16,N5)}{tx("Toronto",332,377,13,N7,400,"start")}</g><g class="row r2">{ic("globe",316,400,16,N5)}{tx("English, Spanish",332,405,13,N7,400,"start")}</g><g class="st">{pill("Accepting new patients",400,438,G0,G2,G7,w=196)}</g></g>'
b+=f'<g class="srch"><rect class="sh2" x="150" y="96" width="300" height="48" rx="24" fill="#fff" stroke="{N1}"/>{ic("search",178,120,18,B6)}<g class="typ">{tx("Find the best care available globally",196,125,14,N7,400,"start")}</g><rect class="caret" x="196" y="110" width="1.500" height="20" fill="{B6}"/></g><g class="ver">{pill("Verified",590,236,"#fff",N1,N9,icon="badge-check")}</g><g class="ver2"><rect class="sh2" x="534" y="218" width="112" height="36" rx="18" fill="#fff" stroke="{B2}" stroke-width="1.500"/>{badge(556,236,8)}{tx("Verified",572,241,14,N9,500,"start")}</g>'
out['get-discovered']=wrap('disc',b)
# ---- start a conversation
b=glow(400,300,270)+f'<path d="M236 292C300 180 420 150 520 196" fill="none" stroke="{B3}" stroke-width="1.5" stroke-dasharray="2 6"/><path class="go" d="M236 292C300 180 420 150 520 196" fill="none" stroke="{B6}" stroke-width="2" pathLength="1"/>'
b+=f'<g class="pa"><rect class="sh1" x="150" y="210" width="172" height="196" rx="28" fill="#fff"/>{photo(170,224,132,"patients/patient-07-woman-denim-jacket-smiling",rx=14,idn="pc")}{tx("Patient",236,384,14,N7)}</g>'
b+=f'<g class="pr"><rect class="ring" x="444" y="104" width="184" height="208" rx="34" fill="none" stroke="{B2}" stroke-width="3"/><rect class="sh1" x="450" y="110" width="172" height="196" rx="28" fill="#fff"/>{photo(470,124,132,"doctors/doctor-07-mature-male-doctor-at-desk",rx=14,idn="rc")}<g class="bdg">{badge(596,250,14)}</g>{tx("Your practice",536,284,14,N7)}</g>'
b+=f'<g class="bub"><path d="M356 452l-22 26 46-26z" fill="{B6}"/><rect x="330" y="352" width="318" height="104" rx="24" fill="{B6}"/>{tx("Let’s find the right care.",358,396,19,"#fff",500,"start")}{tx("A conversation starts here.",358,424,14,"#dbe6ff",400,"start")}</g>'
b+=f'<g class="dots"><rect class="sh2" x="150" y="430" width="92" height="48" rx="24" fill="#fff" stroke="{N1}"/>'+''.join(f'<circle class="d{i}" cx="{178+i*18}" cy="454" r="4" fill="{B4}"/>' for i in range(3))+f'</g>{pill("New connection",226,170,"#fff",N1,N9)}'
out['start-a-conversation']=wrap('chat',b)
# ---- a clearer schedule
b=glow(400,300,270)+f'<rect class="sh1" x="170" y="96" width="336" height="372" rx="28" fill="#fff"/>'+''.join(f'<rect x="{x}" y="82" width="10" height="30" rx="5" fill="{B2}"/>' for x in (238,428))
b+=tx("September",202,158,22,N9,400,"start")+tx("2026",474,158,14,N5,400,"end")
for i,d in enumerate("MTWTFSS"): b+=tx(d,214+i*41.5,200,12,N5,500)
for n in range(1,31):
    k=n; col=k%7; row=k//7; x=214+col*41.5; y=240+row*44
    if n==16: b+=f'<g class="day"><rect class="ring" x="{x-21:.1f}" y="{y-26}" width="42" height="42" rx="13" fill="none" stroke="{B2}" stroke-width="3"/><rect x="{x-16:.1f}" y="{y-21}" width="32" height="32" rx="9" fill="{B6}"/>{tx(16,x,y,14,"#fff",500)}</g>'
    else: b+=tx(n,x,y,14,N7)
b+=f'<g class="appt"><rect class="sh1" x="372" y="352" width="300" height="124" rx="24" fill="#fff" stroke="{N1}"/>{photo(394,374,52,"patients/patient-03-man-laughing-studio-grey",idn="ac")}{tx("Appointment requested",460,394,15,N9,500,"start")}{tx("Sep 16 · 10:30 AM",460,416,13,N5,400,"start")}<g class="s1">{pill("Ready for your team",470,448,B0,B2,B7,w=152)}</g><g class="s2">{pill("Confirmed",438,448,G5,"none","#fff",w=110,icon="check")}</g></g>'
b+=f'<g class="next">{pill("One clear next step",214,424,"#fff",N1,N9,w=168)}</g>'
out['a-clearer-schedule']=wrap('sched',b)

# ---- your next step, mapped out: the route draws itself from the airport to the clinic
ROUTE="M196 452C250 432 300 418 322 400S352 318 384 300S520 268 560 248S590 200 628 178"
blocks=''.join(f'<rect x="{x}" y="{y}" width="46" height="30" rx="9" fill="#e8ecf4"/>' for y in range(116,500,52) for x in range(150+((y//52)%2)*26,700,70))
b=f'<clipPath id="mapc"><rect x="130" y="100" width="540" height="400" rx="28"/></clipPath><g clip-path="url(#mapc)"><rect x="130" y="100" width="540" height="400" fill="#f6f8fc"/>{blocks}'
b+='<path d="M130 330L670 250M250 100L290 500M470 100L520 500" stroke="#fff" stroke-width="16"/><path d="M130 420L670 340" stroke="#fff" stroke-width="10"/>'
b+='<rect x="476" y="118" width="46" height="30" rx="9" fill="#d6ead9"/><rect x="302" y="274" width="46" height="30" rx="9" fill="#d6ead9"/><rect x="414" y="430" width="46" height="30" rx="9" fill="#d6ead9"/>'
b+=f'<path d="M560 500C570 440 620 400 670 380V500Z" fill="#dce9f8"/><path d="M552 500C562 436 616 394 670 372" fill="none" stroke="#fff" stroke-width="5"/></g><rect x="130" y="100" width="540" height="400" rx="28" fill="none" stroke="{N1}"/>'
b+=tx("BARCELONA",360,140,12,N5,500)+tx("OLD TOWN",430,408,11,N5,500)+tx("MEDITERRANEAN SEA",622,470,8,N5,500)
b+=f'<path d="{ROUTE}" fill="none" stroke="{B2}" stroke-width="6" stroke-linecap="round" stroke-dasharray="1 12"/><path class="route" d="{ROUTE}" pathLength="1" fill="none" stroke="{B6}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
b+=f'<circle cx="196" cy="452" r="14" fill="#fff" stroke="{N1}"/><circle cx="196" cy="452" r="6" fill="{B6}"/>'+tx("FROM THE AIRPORT",222,476,10,N5,500,"start")
b+=f'<g class="dest"><circle class="pulse" cx="628" cy="178" r="20" fill="{B6}" fill-opacity=".18"/><circle cx="628" cy="178" r="16" fill="{B6}" stroke="#fff" stroke-width="3"/><path d="M628 171v14M621 178h14" stroke="#fff" stroke-width="2.500" stroke-linecap="round"/></g>'
b+=f'<g class="tip"><rect class="sh1" x="500" y="212" width="150" height="56" rx="14" fill="#fff"/>{tx("Your clinic",516,236,14,B6,500,"start")}{tx("Care destination",516,254,11,N5,400,"start")}</g>'
out['your-next-step-mapped-out']=wrap('map',b)
