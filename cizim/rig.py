import math
# Original flat-colour figure: side view, joints in, SVG out. Light from the upper left.
SK,SKd='#f0b896','#d9966f';TP,TPd='#b8324a','#8f2338';LG,LGd='#2f3444','#1f2330';HR,HRd='#3a241c','#24150f';SH,SHd='#f4f4f6','#c9ccd4';OL='#1c1d24'
ST,STd,PAD,PADd,PL,PLd='#c3c8d1','#8b929e','#4a94f8','#2a68c8','#2b2e36','#17181d'
def lerp(a,b,t):return(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def limb(p,q,r1,r2,c,cd,side=1):
    dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy)or 1;ux,uy=dx/L,dy/L;nx,ny=-uy,ux;a=lambda P,r,s:(P[0]+nx*r*s,P[1]+ny*r*s)
    k=.28;m=lerp(p,q,k);mr=r1*1.06
    A,B,C,D=a(p,r1,1),a(q,r2,1),a(q,r2,-1),a(p,r1,-1);M1,M2=a(m,mr,1),a(m,mr,-1);f=lambda P:f'{P[0]:.1f} {P[1]:.1f}'
    d=f'M{f(A)}Q{f(M1)} {f(B)}A{r2} {r2} 0 0 0 {f(C)}Q{f(M2)} {f(D)}A{r1} {r1} 0 0 0 {f(A)}Z'
    s1,s2=(A,B) if side>0 else (D,C);i1,i2=a(p,r1*.35,side),a(q,r2*.3,side)
    sh=f'M{f(s1)}Q{f(M1 if side>0 else M2)} {f(s2)}L{f(i2)}L{f(i1)}Z'
    return f'<path d="{d}" fill="{c}" stroke="{OL}" stroke-width="2.6" stroke-linejoin="round"/><path d="{sh}" fill="{cd}" opacity=".55"/>'
def rect(x,y,w,h,c,cd=None,r=5,rot=0,o=None):
    t=f' transform="rotate({rot} {o[0] if o else x+w/2} {o[1] if o else y+h/2})"' if rot else ''
    return f'<g{t}><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{OL}" stroke-width="2.6"/>'+(f'<rect x="{x+1.6}" y="{y+h*.58}" width="{w-3.2}" height="{h*.42-1.6}" rx="{max(0,r-2)}" fill="{cd}" opacity=".7"/>' if cd else '')+'</g>'
def bar(pts,w,c=ST,cd=STd):
    d='M'+'L'.join(f'{x} {y}' for x,y in pts);k='fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return f'<path d="{d}" {k} stroke="{OL}" stroke-width="{w}"/><path d="{d}" {k} stroke="{c}" stroke-width="{w-4.6}"/><path d="{d}" {k} stroke="#fff" opacity=".45" stroke-width="{max(1,(w-5)*.3)}" transform="translate(-1 -1)"/>'
def shoe(a,ang):
    return f'<g transform="translate({a[0]:.1f} {a[1]:.1f}) rotate({ang})"><path d="M-9 -7Q-12 8 -9 13H25Q29 8 21 4Q12 1 8 -7Z" fill="{SH}" stroke="{OL}" stroke-width="2.6" stroke-linejoin="round"/><path d="M-10 9H27V13H-9Z" fill="{TP}"/><path d="M8 -1L12 -4M12 1L16 -2" stroke="{OL}" stroke-width="1.6"/></g>'
def leg(h,k,a,foot=0,far=False):
    c,cd=(LGd,LGd) if far else(LG,LGd);x=lerp(k,a,.86)
    return limb(x,a,7,6.5,SKd if far else SK,SKd)+shoe(a,foot)+limb(k,x,13,8.5,c,cd,-1)+limb(h,k,19,13.5,c,cd,-1)
def arm(s,e,w,far=False):
    c=SKd if far else SK;m=lerp(s,e,.45)
    return limb(e,w,7.5,5.5,c,SKd)+f'<circle cx="{w[0]}" cy="{w[1]}" r="7.5" fill="{c}" stroke="{OL}" stroke-width="2.4"/>'+limb(s,e,9,7.5,c,SKd)+limb(s,m,11,10,TPd if far else TP,TPd)
def torso(s,h,back=1):
    # s shoulder, h hip; back=1 when she faces right
    dx,dy=h[0]-s[0],h[1]-s[1];L=math.hypot(dx,dy);ang=math.degrees(math.atan2(dy,dx))-90
    f=back
    P=lambda x,y:f'{x*f:.1f} {y*L:.1f}'
    d=f'M{P(-13,-.08)}C{P(-22,.2)} {P(-15,.55)} {P(-17,.86)}Q{P(-18,1.08)} {P(-4,1.12)}L{P(15,1.04)}C{P(17,.8)} {P(11,.62)} {P(16,.42)}C{P(24,.3)} {P(18,.05)} {P(8,-.1)}Q{P(-3,-.17)} {P(-13,-.08)}Z'
    sh=f'M{P(-13,-.08)}C{P(-22,.2)} {P(-15,.55)} {P(-17,.86)}Q{P(-18,1.08)} {P(-6,1.1)}C{P(-9,.7)} {P(-6,.3)} {P(-13,-.08)}Z'
    w=f'M{P(-17.5,.8)}L{P(15.5,.8)}L{P(15,1.04)}L{P(-4,1.12)}Q{P(-18,1.08)} {P(-17,.86)}Z'
    return f'<g transform="translate({s[0]} {s[1]}) rotate({ang:.1f})"><path d="{d}" fill="{TP}" stroke="{OL}" stroke-width="2.6" stroke-linejoin="round"/><path d="{sh}" fill="{TPd}" opacity=".6"/><path d="{w}" fill="{LG}" stroke="{OL}" stroke-width="2"/></g>'
CAP,CAPd='#f6f6f8','#cdd1da'
def head(c,ang=0,f=1):
    # no face on purpose: hair, ear and a cap with the ponytail through the back
    return f'''<g transform="translate({c[0]} {c[1]}) rotate({ang}) scale({f} 1)">
<path d="M-15 -10C-34 -13 -41 6 -34 27C-29 19 -24 11 -16 4Z" fill="{HR}" stroke="{OL}" stroke-width="2.4" stroke-linejoin="round"/>
<path d="M-28 -2Q-33 6 -32 16" stroke="#7b5444" stroke-width="2.2" fill="none" stroke-linecap="round"/>
<path d="M-9 12L-8 27H6L5 15Z" fill="{SKd}" stroke="{OL}" stroke-width="2.2"/>
<path d="M-12 -12Q-14 12 0 17Q9 20 13 13Q15.5 8 16 1Q16.500 -5 14.5 -10Z" fill="{SK}" stroke="{OL}" stroke-width="2.4" stroke-linejoin="round"/>
<path d="M-16 -11L3 -11C1 -6 -4 -4 -5 1Q-6 7 -9 11Q-17 7 -16 -11Z" fill="{HR}" stroke="{OL}" stroke-width="2.4" stroke-linejoin="round"/>
<ellipse cx="-4" cy="3" rx="3.4" ry="4.800" fill="{SK}" stroke="{OL}" stroke-width="2"/><path d="M-4.500 1Q-2.500 3 -4 5" stroke="{SKd}" stroke-width="1.500" fill="none"/>
<path d="M-18 -9C-20 -33 14 -34 16 -10Q0 -5 -18 -9Z" fill="{CAP}" stroke="{OL}" stroke-width="2.6" stroke-linejoin="round"/>
<path d="M-18 -9C-19 -19 -14 -25 -8 -27C-12 -20 -13 -13 -12 -7.500Z" fill="{CAPd}" opacity=".8"/><path d="M-1 -28Q6 -20 6 -8" stroke="{CAPd}" stroke-width="1.800" fill="none"/>
<path d="M4 -10Q15 -13 31 -7Q34 -4 30 -3.500Q18 -6 5 -4.500Q1 -7 4 -10Z" fill="{TP}" stroke="{OL}" stroke-width="2.400" stroke-linejoin="round"/>
<circle cx="-1" cy="-28.500" r="2.300" fill="{TP}" stroke="{OL}" stroke-width="1.800"/><circle cx="-18" cy="-6" r="3.800" fill="{TP}" stroke="{OL}" stroke-width="2"/></g>'''
def dumb(c,ang=0,s=1):
    return f'<g transform="translate({c[0]} {c[1]}) rotate({ang}) scale({s})">'+rect(-12,-3.5,24,7,ST,STd,2)+rect(-23,-12,12,24,PL,PLd,4)+rect(11,-12,12,24,PL,PLd,4)+'</g>'
def floor():return '<ellipse cx="160" cy="291" rx="132" ry="8" fill="#e6e8ed"/>'
def stack(x,y,h,n=9,sel=4):
    b=rect(x-7,y-14,56,h+22,ST,STd,6)+rect(x,y,42,h,'#e9ebef',None,3)
    ph=(h*.62)/n
    for i in range(n):b+=rect(x+4,y+h-ph*(n-i)-1,34,ph-1,PL,PLd,1.5)
    return b+f'<circle cx="{x+21}" cy="{y+h-ph*(n-sel)+ph/2-1}" r="3" fill="#ffcc33"/><path d="M{x+21} {y}V{y+h-ph*n}" stroke="{OL}" stroke-width="2"/>'
def svg(b):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-10 -20 340 320" width="960" height="900">{floor()}{b}</svg>'
