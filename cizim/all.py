from rig import *
import sys
def ik(p,q,l1,l2,sg):
    dx,dy=q[0]-p[0],q[1]-p[1];d=max(1,math.hypot(dx,dy))
    if .9*(l1+l2)<d<l1+l2:q_=(d+.35)/(l1+l2);l1*=q_;l2*=q_
    dd=min(d,l1+l2-.5);x=(l1*l1-l2*l2+dd*dd)/(2*dd);y=math.sqrt(max(0,l1*l1-x*x));ux,uy=dx/d,dy/d
    return (p[0]+ux*x-uy*y*sg,p[1]+uy*x+ux*y*sg)
sh=lambda p,x,y:(p[0]+x,p[1]+y)
def body(h,s,hd,tilt,a,w,kb=-1,eb=1,foot=0,a2=None,w2=None,foot2=None,back='',mid='',front='',kb2=None,eb2=None,T=61,S=57,U=42,F=42,harm=False):
    """back: behind her, mid: between far and near side, front: over the near leg, under the near arm"""
    a2=a2 or sh(a,12,-3);w2=w2 or sh(w,7,-3);h2=sh(h,5,-2);s2=sh(s,4,-1);kb2=kb if kb2 is None else kb2;eb2=eb if eb2 is None else eb2
    o=back+leg(h2,ik(h2,a2,T,S,kb2),a2,foot if foot2 is None else foot2,True)+arm(s2,ik(s2,w2,U,F,eb2),w2,True)+mid+head(hd,tilt)+torso(s,h)+leg(h,ik(h,a,T,S,kb),a,foot)+front
    s1=sh(s,0,6);return o+arm(s1,ik(s1,w,U,F,eb),w)
circ=lambda c,r,col=PAD,ho=4:f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" fill="{col}" stroke="{OL}" stroke-width="2.6"/>'+(f'<circle cx="{c[0]}" cy="{c[1]}" r="{ho}" fill="{ST}" stroke="{OL}" stroke-width="1.6"/>' if ho else '')
plate=lambda c,r:circ(c,r,PL,0)+f'<circle cx="{c[0]}" cy="{c[1]}" r="{r*.68}" fill="none" stroke="#565b67" stroke-width="2.4"/>'+circ(c,r*.22,ST,0)
line=lambda pts,w=2.6,c=OL:f'<path d="M{"L".join(f"{x} {y}" for x,y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
BD='#ffb400'
def band(pts,w=7):return line(pts,w)+line(pts,w-3.4,BD)
def loop(h,a,kb=-1,t=.74,wd=34):
    k=ik(h,a,61,57,kb);c=lerp(h,k,t);dx,dy=k[0]-h[0],k[1]-h[1];L=math.hypot(dx,dy);n=(-dy/L*wd/2,dx/L*wd/2);p=[(c[0]-n[0],c[1]-n[1]),(c[0]+n[0],c[1]+n[1])];return line(p,12.5)+line(p,8.5,BD)
def pad(p,q,w=17):return line([p,q],w)+line([p,q],w-5,PAD)
# Everything she sits on, leans on or pushes with her legs is blue, so it stands out from the clothes
RO,ROd='#4a94f8','#2a68c8'
def roll_(c,r=17):return f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r}" fill="{RO}" stroke="{OL}" stroke-width="2.8"/><path d="M{c[0]-r*.72:.1f} {c[1]+r*.3:.1f}A{r*.8} {r*.8} 0 0 0 {c[0]+r*.72:.1f} {c[1]+r*.3:.1f}A{r*.95} {r*.95} 0 0 1 {c[0]-r*.72:.1f} {c[1]+r*.3:.1f}Z" fill="{ROd}"/><circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r*.3:.1f}" fill="{ST}" stroke="{OL}" stroke-width="2"/>'
def hpad(p,q,w=17):return line([p,q],w)+line([p,q],w-5,RO)
REV={}
def bench(x,y,w,l=285):return bar([(x+16,l),(x+16,y+8)],11)+bar([(x+w-16,l),(x+w-16,y+8)],11)+rect(x,y,w,17,PAD,PADd,8)
R={}
def add(n,a,b):R[n+'-1'],R[n+'-2']=svg(a),svg(b)
# ---- standing with dumbbells
def gob(h,s,hd,t,w,lp=0):
    a=(150,272);return body(h,s,hd,t,a,w,a2=(168,269),w2=sh(w,2,2),mid='',front=(loop(h,a) if lp else '')+dumb(sh(w,8,2),90,.95))
for n,l in(('goblet',0),('hgoblet',1)):add(n,gob((150,158),(150,84),(156,48),0,(184,104),l),gob((112,212),(144,144),(160,111),6,(192,160),l))
def rdl(h,s,hd,t,w):
    a=(150,272);return body(h,s,hd,t,a,w,a2=(163,269),w2=sh(w,13,-2),mid=dumb(sh(w,13,0)),front='')+dumb(sh(w,0,4))+f'<circle cx="{w[0]}" cy="{w[1]}" r="7.5" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
add('rdl',rdl((150,156),(151,82),(157,46),0,(166,164)),rdl((116,166),(182,136),(214,118),48,(184,214)))
def curl(w,e=1):
    return body((150,156),(150,82),(156,46),0,(150,272),w,a2=(160,269),w2=sh(w,9,-2),eb=e,mid=dumb(sh(w,9,-2),90 if e else 0,.8))+dumb(w,0 if e==1 and w[1]>140 else 62,.85)+f'<circle cx="{w[0]}" cy="{w[1]}" r="7.5" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
add('biceps',curl((160,166)),curl((186,104)))
def bcurl(w,w2):
    a=(150,272);return body((150,156),(150,82),(156,46),0,a,w,a2=(166,269),w2=w2,back=band([(166,282),w2]))+band([(152,284),w])+rect(w[0]-5,w[1]-11,10,22,PL,PLd,4)+f'<circle cx="{w[0]}" cy="{w[1]}" r="7" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
add('hcurl',bcurl((166,164),(176,160)),bcurl((186,106),(176,160)))
def upr(w,e):
    a=(150,272);return body((150,156),(150,82),(156,46),0,a,w,a2=(166,269),eb=e)+band([(156,284),w])+rect(w[0]-5,w[1]-11,10,22,PL,PLd,4)+f'<circle cx="{w[0]}" cy="{w[1]}" r="7" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
add('hup',upr((166,164),1),upr((176,104),1))
def bsq(h,s,hd,t,w):
    a=(150,272);return body(h,s,hd,t,a,w,a2=(168,269),eb=1)+band([(154,284),(w[0]+2,w[1])])+rect(w[0]-5,w[1]-11,10,22,PL,PLd,4)+f'<circle cx="{w[0]}" cy="{w[1]}" r="7" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
add('hsquat',bsq((150,158),(150,84),(156,48),0,(172,88)),bsq((112,212),(144,144),(160,111),6,(170,146)))
def lun(h,s,hd,a2,f2,w):
    a=(178,272);return body(h,s,hd,0,a,w,a2=a2,foot2=f2,w2=sh(w,12,-3),mid=dumb(sh(w,12,0)))+dumb(sh(w,0,5))+f'<circle cx="{w[0]}" cy="{w[1]}" r="7.5" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
add('hlunge',lun((174,156),(174,82),(180,46),(188,269),0,(180,166)),lun((140,212),(142,138),(148,102),(66,258),52,(146,222)))
def bul(h,s,hd,w):
    a=(186,272);return body(h,s,hd,0,a,w,a2=(74,190),foot2=62,w2=sh(w,12,-3),back=bench(22,206,92),mid=dumb(sh(w,12,0)))+dumb(sh(w,0,5))+f'<circle cx="{w[0]}" cy="{w[1]}" r="7.5" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
add('bulg',bul((160,162),(164,88),(171,52),(170,172)),bul((138,210),(150,137),(160,102),(156,221)))
def opress(w,e):
    return body((150,156),(150,82),(156,46),0,(150,272),w,a2=(162,269),w2=(168,162),eb2=1,eb=e)+dumb(sh(w,0,-1),0,.9)+f'<circle cx="{w[0]}" cy="{w[1]}" r="7.5" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
add('hpress',opress((176,84),1),opress((156,8+6),-1))
# ---- seated machines, facing right
def seat(x=136,rec=0):return bar([(68,280),(262,280)],11)+bar([(x+14,280),(x+14,226)],11)+rect(x-28,120,17,96,PAD,PADd,8,-6)+rect(x-26,212,92,17,PAD,PADd,8)
def sit(w,eb,back,front='',a=(206,268),foot=0,hd=(142,90),t=0,s=(132,126),w2=None,mid='',harm=1,kb=-1):
    return body((136,200),s,hd,t,a,w,kb=kb,eb=eb,foot=foot,w2=w2,back=back,front=front,mid=mid)
def chest(w,lift):
    lev=lambda p:bar([(196,40),(196+(p[0]-196)*.6,96),p],9)
    return sit(w,1,stack(34,64,200,sel=4-lift*0)+bar([(55,50),(55,36),(196,36)],11)+seat()+lev(sh(w,7,-3)))+lev(sh(w,2,0))+rect(w[0]-5,w[1]-13,11,26,PAD,PADd,5)+f'<circle cx="{w[0]}" cy="{w[1]}" r="7.5" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
add('chest',chest((172,142),0),chest((212,142),1))
def shp(w,e):
    lev=bar([(64,150),(110,w[1]-6),(w[0]+16,w[1]-2)],9)
    return sit(w,e,stack(34,64,200)+seat()+lev)+bar([(w[0]-14,w[1]),(w[0]+18,w[1])],9)+f'<circle cx="{w[0]}" cy="{w[1]}" r="7.5" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
add('shoulder',shp((166,112),1),shp((152,46),-1))
def lat(w,by,e):
    m=stack(232,60,214)+bar([(253,46),(253,28),(176,28)],11)+bar([(142,280),(262,280)],11)+bar([(142,280),(142,222)],11)+rect(100,208,92,17,PAD,PADd,8)+line([(176,30),(176,by)])
    return body((136,196),(132,122),(144,86),-8,(200,268),w,eb=e,w2=(w[0]+18,w[1]),back=m,front=rect(174,166,42,21,RO,ROd,9)+bar([(214,180),(232,180)],9)+bar([(130,by+8),(142,by),(210,by),(222,by+8)],8))
add('lat',lat((154,44),44,-1),lat((160,120),120,1))
def lx(a,ft,sw=0):
    k=ik((136,200),a,61,57,-1);d=(a[0]-k[0],a[1]-k[1]);L=math.hypot(*d);n=(d[1]/L*sw,-d[0]/L*sw);roll=(a[0]+n[0]-d[0]/L*9,a[1]+n[1]-d[1]/L*9)
    return sit((160,188),1,stack(34,64,200)+seat(),a=a,foot=ft,mid=bar([(k[0]+4,k[1]+14),roll],9),front=roll_(roll)+circ((k[0]+4,k[1]+14),6,ST,0)+bar([(158,226),(158,196),(166,190)],8),w2=(166,186))
add('legext',lx((206,256),6,22),lx((254,190),-82,22));add('legcurl',lx((254,194),-80,-22),lx((186,256),16,-22))
def absm(s,hd,t,w,top):
    b=stack(34,64,200)+bar([(68,280),(262,280)],11)+bar([(150,280),(150,226)],11)+rect(108,150,17,66,PAD,PADd,8,-6)+rect(110,212,92,17,PAD,PADd,8)+bar([(104,196),top,(w[0]+3,w[1]-20),sh(w,3,2)],9)
    return body((136,200),s,hd,t,(204,268),w,back=b,front='',w2=sh(w,8,0))+bar([(w[0],w[1]-13),(w[0],w[1]+13)],9)+f'<circle cx="{w[0]}" cy="{w[1]}" r="7.5" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
add('abs',absm((132,126),(140,90),0,(166,100),(100,66)),absm((172,146),(198,122),46,(214,154),(150,86)))
def legp(a):
    d=(.7071,-.7071);h=(104,226);c=(a[0]+d[0]*17,a[1]+d[1]*17);n=(.7071,.7071);p=lambda t:(c[0]+n[0]*t,c[1]+n[1]*t);m=lambda t:(c[0]+d[0]*t,c[1]+d[1]*t)
    b=bar([(24,282),(292,282)],11)+bar([(122,280),(276,96)],13)+bar([(270,280),(270,104)],11)+bar([(60,280),(60,206)],11)+bar([(110,280),(112,250)],11)
    b+=pad((44,146),(84,234),20)+pad((88,246),(134,250),18)+bar([m(0),m(34)],12)+plate(m(30),30)
    return body(h,(66,162),(46,130),-34,a,(112,236),kb=-1,eb=-1,foot=-135,back=b,a2=sh(a,8,8),w2=(118,232),mid=line([p(-48),p(48)],15)+line([p(-48),p(48)],9.5,ST))
add('legpress',legp((150,172)),legp((181,141)))
def row(s,hd,t,w):
    b=stack(258,64,206)+bar([(20,282),(300,282)],11)+bar([(60,280),(60,236)],11)+bar([(150,280),(150,236)],11)+rect(34,222,140,17,PAD,PADd,8)+rect(226,196,14,62,ST,STd,4,-14)+bar([(238,240),(262,262)],9)+circ((262,168),9,ST,3)+line([(262,168),sh(w,8,0)])
    return body((92,208),s,hd,t,(214,222),w,eb=1,foot=-76,back=b,a2=(218,217))+bar([(w[0]+4,w[1]-13),(w[0]+4,w[1]+13)],8)+f'<circle cx="{w[0]}" cy="{w[1]}" r="7.5" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
add('row',row((106,136),(122,102),8,(184,164)),row((88,134),(96,98),0,(128,170)))
def push(w):
    b=stack(236,60,214)+bar([(257,46),(257,28),(190,28)],11)+bar([(196,280),(284,280)],11)+circ((190,34),9,ST,3)+line([(190,40),(186,w[1])])
    return body((142,156),(146,82),(156,46),4,(140,272),w,a2=(156,269),eb=1,back=b,w2=sh(w,14,0))+bar([(w[0]-12,w[1]+2),(w[0]+26,w[1]+2)],8)+f'<circle cx="{w[0]}" cy="{w[1]}" r="7.5" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
add('triceps',push((184,108)),push((178,164)))
def bext(s,hd,t,w):
    b=bar([(40,282),(250,282)],11)+bar([(84,280),(168,176)],13)+bar([(180,280),(168,190)],11)+roll_((78,222),14)+bar([(76,250),(112,274)],10)
    return body((150,162),s,hd,t,(76,248),w,T=54,S=54,kb=-1,eb=1,foot=34,back=b,a2=(84,250),mid='',front=hpad((150,192),(176,166),25)+roll_((101,243),15),w2=sh(w,6,3))
add('back',bext((196,220),(208,254),128,(180,236)),bext((202,108),(226,82),40,(190,136)))
# ---- lying
def inc(w,e):
    b=bar([(60,282),(232,282)],11)+bar([(84,280),(120,232)],11)+bar([(176,280),(168,240)],11)+pad((76,140),(136,226),20)+pad((144,236),(196,232),20)
    return body((150,212),(104,153),(88,118),-36,(206,268),w,eb=e,back=b+dumb(sh(w,8,-3),0,.95),w2=sh(w,8,-3))+dumb(w,0,1)+f'<circle cx="{w[0]}" cy="{w[1]}" r="7.5" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
add('incline',inc((142,134),1),inc((134,74),-1))
def thr(h,s,hd,t,a=(214,272)):
    c=(h[0]+4,h[1]-32);return body(h,s,hd,t,a,(c[0]-12,c[1]+6),eb=-1,back=bench(24,206,78),a2=sh(a,12,-3),front='')+plate(c,34)
add('thrust',thr((144,240),(88,192),(66,164),-46),thr((158,194),(84,186),(52,176),-78))
def brd(h,lp=1):
    a=(196,272);s=(84,262);w=(h[0]-6,h[1]-22);return body(h,s,(46,262),-88,a,w,eb=-1,a2=(210,270),front=loop(h,a),back='')+dumb((h[0]+2,h[1]-25),90,.9)+f'<circle cx="{w[0]}" cy="{w[1]}" r="7.5" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
add('hbridge',brd((156,254)),brd((150,214)))
def chair():return bar([(190,284),(190,226)],10)+bar([(262,284),(262,226)],10)+rect(178,214,96,15,'#c98f5a','#a06d3f',5)+bar([(266,216),(272,128)],10)+rect(262,130,16,40,'#c98f5a','#a06d3f',5)
def cru(s,hd,t,w):return body((140,262),s,hd,t,(212,198),w,eb=1,foot=-20,back=chair(),a2=(220,196),w2=sh(w,6,-2))
add('hcrunch',cru((66,264),(30,262),-88,(104,240)),cru((74,232),(46,208),-48,(124,206)))
def cro(s,hd,t,w,a,a2,f):return body((156,262),s,hd,t,a,w,eb=1,foot=f,a2=a2,foot2=0,w2=sh(w,8,-6),eb2=1)
add('hcross',cro((82,264),(46,262),-88,(56,244),(214,272),(228,270),0),cro((98,224),(74,196),-44,(76,184),(194,216),(236,270),10))
def psh(s,hd,t,h,w,e):return body(h,s,hd,t,(36,260),w,kb=-1,eb=e,foot=62,a2=(44,262),w2=sh(w,10,-3),foot2=62)
add('hpush',psh((222,194),(256,176),58,(147,220),(226,280),-1),psh((230,246),(264,232),58,(152,250),(226,280),-1))
def bent(w,e,lie=0):
    b=bench(176,214,100);return body((112,160),(178,122),(210,104),42,(118,272),w,eb=e,a2=(136,268),w2=(214,206),eb2=-1,back=b)+dumb(sh(w,0,3),0,.9)+f'<circle cx="{w[0]}" cy="{w[1]}" r="7.5" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
add('hrow',bent((178,206),-1),bent((152,164),1))
add('hkick',bent((166,172),1),bent((98,136),1))
def hs(s,hd,t,w):
    return body((84,262),s,hd,t,(196,266),w,eb=1,foot=-80,back=band([(212,262),sh(w,8,0)]),a2=(200,262))+band([(210,268),w])+rect(w[0]-5,w[1]-11,10,22,PL,PLd,4)+f'<circle cx="{w[0]}" cy="{w[1]}" r="7" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
add('hseat',hs((90,188),(100,152),2,(166,216)),hs((82,188),(88,151),-2,(108,226)))
# ---- seen from the front
def fshoe(a,d):return f'<g transform="translate({a[0]} {a[1]}) scale({d} 1)"><path d="M-10 -6Q-13 13 -4 14H12Q18 11 13 3L9 -6Z" fill="{SH}" stroke="{OL}" stroke-width="2.6" stroke-linejoin="round"/><path d="M-9 10H15V14H-6Z" fill="{TP}"/></g>'
def fleg(h,k,a,d):
    x=lerp(k,a,.86);return limb(x,a,7,6.5,SK,SKd)+fshoe(a,d)+limb(k,x,14,8.5,LG,LGd,-1)+limb(h,k,20,14.5,LG,LGd,-1)
def fhead(c):
    x,y=c;return f'''<g transform="translate({x} {y})"><path d="M10 -10C32 -12 37 8 30 31C26 21 20 12 12 6Z" fill="{HR}" stroke="{OL}" stroke-width="2.4" stroke-linejoin="round"/><path d="M-7 12V28H7V12Z" fill="{SKd}" stroke="{OL}" stroke-width="2.2"/>
<ellipse cx="-16.500" cy="3" rx="3.200" ry="4.800" fill="{SK}" stroke="{OL}" stroke-width="2"/><ellipse cx="16.500" cy="3" rx="3.200" ry="4.800" fill="{SK}" stroke="{OL}" stroke-width="2"/><path d="M-15 -8Q-16 12 0 19Q16 12 15 -8Z" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>
<path d="M-17 -8Q-17 0 -14.500 4Q-13 -3 -9 -7ZM17 -8Q17 0 14.500 4Q13 -3 9 -7Z" fill="{HR}" stroke="{OL}" stroke-width="2" stroke-linejoin="round"/>
<path d="M-18 -7C-20 -33 20 -33 18 -7Q0 -13 -18 -7Z" fill="{CAP}" stroke="{OL}" stroke-width="2.6" stroke-linejoin="round"/><path d="M-6 -26Q-9 -18 -8 -10M6 -26Q9 -18 8 -10" stroke="{CAPd}" stroke-width="1.800" fill="none"/><path d="M-18 -8Q0 -17 18 -8Q21 -3 16 -3Q0 -10 -16 -3Q-21 -3 -18 -8Z" fill="{TP}" stroke="{OL}" stroke-width="2.4" stroke-linejoin="round"/><circle cx="0" cy="-27" r="2.300" fill="{TP}" stroke="{OL}" stroke-width="1.800"/></g>'''
def ftorso(cx,y,L):
    q=lambda x,t:f'{cx+x} {y+t*L:.1f}'
    return f'<path d="M{q(-24,0)}Q{q(-12,-.1)} {q(0,-.08)}Q{q(12,-.1)} {q(24,0)}C{q(26,.3)} {q(15,.5)} {q(23,1)}Q{q(0,1.1)} {q(-23,1)}C{q(-15,.5)} {q(-26,.3)} {q(-24,0)}Z" fill="{TP}" stroke="{OL}" stroke-width="2.6" stroke-linejoin="round"/><path d="M{q(-24,0)}C{q(-26,.3)} {q(-15,.5)} {q(-23,1)}H{cx-13}C{q(-9,.6)} {q(-15,.3)} {q(-14,-.04)}Z" fill="{TPd}" opacity=".55"/><path d="M{q(-9,-.08)}Q{q(0,.06)} {q(9,-.08)}" fill="{SKd}" stroke="{OL}" stroke-width="2"/><path d="M{q(-21,.82)}Q{q(0,.9)} {q(21,.82)}L{q(23,1.02)}Q{q(0,1.12)} {q(-23,1.02)}Z" fill="{LG}" stroke="{OL}" stroke-width="2"/>'
def farm(s,w,sg):return arm(s,ik(s,w,40,38,sg),w)
def abd(kx,ax):
    c=160;b=stack(139,20,120,6)+bar([(70,282),(250,282)],11)+rect(122,86,76,112,PAD,PADd,12)+rect(108,196,104,20,PAD,PADd,9)+bar([(160,280),(160,216)],12)
    o=b+fhead((c,66))+ftorso(c,98,92)
    for d in(-1,1):
        k=(c+d*kx,220);a=(c+d*ax,268);o+=bar([(c+d*20,250),(c+d*(kx+18),250),(c+d*(kx+18),226)],9)+fleg((c+d*14,196),k,a,d)+rect(c+d*(kx+21)-9,197,18,44,RO,ROd,8)
    return o+farm((c-22,108),(c-46,190),1)+farm((c+22,108),(c+46,190),-1)
add('abd',abd(19,17),abd(58,64))
def stp(c,l,rr,drop):
    y=drop;o=fhead((c,40+y))+ftorso(c,72+y,86);ks=[]
    for d,x in((-1,l),(1,rr)):
        h=(c+d*13,160+y);a=(x,270);k=ik(h,a,58,57,-d);ks.append(k);o+=fleg(h,k,a,d)
    p=lambda i,d:(lerp((c+d*13,160+y),ks[i],.72));A,B=p(0,-1),p(1,1);q=f'M{A[0]-17} {A[1]}Q{c} {(A[1]+B[1])/2+9} {B[0]+17} {B[1]}'
    o+=f'<path d="{q}" fill="none" stroke="{OL}" stroke-width="13" stroke-linecap="round"/><path d="{q}" fill="none" stroke="{BD}" stroke-width="9" stroke-linecap="round"/>'
    return o+farm((c-22,82+y),(c-5,124+y),1)+farm((c+22,82+y),(c+7,120+y),-1)
add('hstep',stp(140,116,164,16),stp(174,116,234,22))
# ---- machine versions of the dumbbell moves
hand=lambda w:f'<circle cx="{w[0]}" cy="{w[1]}" r="7.5" fill="{SK}" stroke="{OL}" stroke-width="2.4"/>'
def smith(h,s,hd,t,w):
    a=(150,272);b=bar([(100,283),(256,283)],11)+bar([(226,283),(226,8),(176,8)],11)+bar([(182,283),(182,8)],9)
    return body(h,s,hd,t,a,w,a2=(163,269),w2=sh(w,5,-2),back=b)+plate((182,w[1]+1),24)+hand((182,w[1]+1))
add('mrdl',smith((150,156),(151,82),(157,46),0,(180,158)),smith((112,168),(178,136),(210,118),48,(182,212)))
def hack(q):
    u=(.42,.907);m=lambda p,k,n=0:(p[0]+u[0]*k-u[1]*n,p[1]+u[1]*k+u[0]*n);h=m((160,150),q);s=m(h,-74);a=(214,246);w=m(s,16,-30)
    b=bar([(40,283),(280,283)],11)+bar([(50,40),(152,262)],12)+bar([(50,40),(50,283)],11)+bar([(152,262),(152,283)],11)+plate(m(h,-20,44),25)
    b+=line([m(s,-16,22),m(h,16,22)],21)+line([m(s,-16,22),m(h,16,22)],16,RO)+bar([(236,283),(238,250)],10)+pad((196,274),(250,250),17)
    r=m(s,-3,-13);return body(h,s,m(s,-37,-2),-20,a,w,kb=-1,eb=1,foot=-24,a2=sh(a,9,-5),w2=sh(w,5,-2),back=b)+roll_(r,9)+hand(w)
add('hack',hack(0),hack(56))
def mbi(w):
    e=ik((132,132),w,42,42,1);p=(172,166)
    m=bar([(196,280),(196,196)],11)+bar([p,sh(w,6,0)],9)
    return sit(w,1,stack(34,64,200)+seat()+m,front=line([(150,152),(206,192)],19)+line([(150,152),(206,192)],14,RO))+circ(p,6,ST,0)+bar([(w[0],w[1]-12),(w[0],w[1]+12)],8)+hand(w)
add('mbi',mbi((204,170)),mbi((180,106)))
def inp(w,e):
    b=stack(18,64,206)+bar([(60,282),(232,282)],11)+bar([(39,50),(39,30),(112,30)],11)+bar([(84,280),(120,232)],11)+bar([(176,280),(168,240)],11)+pad((76,140),(136,226),20)+pad((144,236),(196,232),20)
    lv=bar([(112,30),(150,52),sh(w,2,-2)],9)
    return body((150,212),(104,153),(88,118),-36,(206,268),w,eb=e,back=b+lv,w2=sh(w,8,-3))+bar([(w[0]-8,w[1]-10),(w[0]+8,w[1]+10)],9)+hand(w)
add('minc',inp((146,132),1),inp((166,96),1))
def legp1(a):
    d=(.7071,-.7071);h=(104,226);c=(a[0]+d[0]*17,a[1]+d[1]*17);n=(.7071,.7071);p=lambda t:(c[0]+n[0]*t,c[1]+n[1]*t);m=lambda t:(c[0]+d[0]*t,c[1]+d[1]*t)
    b=bar([(24,282),(292,282)],11)+bar([(122,280),(276,96)],13)+bar([(270,280),(270,104)],11)+bar([(60,280),(60,206)],11)+bar([(110,280),(112,250)],11)
    b+=pad((44,146),(84,234),20)+pad((88,246),(134,250),18)+bar([m(0),m(34)],12)+plate(m(30),30)
    return body(h,(66,162),(46,130),-34,a,(112,236),kb=-1,eb=-1,foot=-135,back=b,a2=(176,268),foot2=0,w2=(118,232),mid=line([p(-48),p(48)],15)+line([p(-48),p(48)],9.5,ST))
add('legone',legp1((150,172)),legp1((181,141)))
def lowr(s,hd,t,w):
    b=stack(258,64,206)+bar([(76,282),(300,282)],11)+bar([(130,280),(130,226)],11)+rect(96,212,82,17,PAD,PADd,8)+bar([(214,280),(214,150),(186,150)],10)+bar([(236,280),(236,236),sh(w,12,0)],9)
    return body((132,200),s,hd,t,(206,268),w,eb=1,back=b,w2=sh(w,9,-3),mid=rect(170,112,17,62,RO,ROd,8))+bar([(w[0]+3,w[1]-13),(w[0]+3,w[1]+13)],8)+circ((236,236),6,ST,0)+hand(w)
add('lowrow',lowr((140,127),(150,92),3,(208,178)),lowr((134,126),(143,91),0,(150,178)))
if __name__=='__main__':
    ns=sorted({k[:-2] for k in R})
    open('a.html','w').write('<body style="margin:0;background:#fff;font:13px Arial">'+''.join(f'<span style="display:inline-block;width:392px;border:1px solid #eee;box-sizing:border-box"><b>{n}</b><br>'+''.join(R[f'{n}-{i}'].replace('width="960" height="900"','width="192" height="180"') for i in(1,2))+'</span>' for n in ns))
    from playwright.sync_api import sync_playwright as P
    with P() as p:
        g=p.chromium.launch().new_page(viewport={'width':1570,'height':900},device_scale_factor=1.25);g.goto('file://'+__import__("os").path.abspath("a.html")+'');g.screenshot(path='a.png',full_page=True)
    print(len(ns),ns)
