#!/usr/bin/env python3
"""Build Saad Solutions self-promo sample videos (vertical + horizontal).
All visuals drawn with Pillow; music synthesised with numpy. No stock/copyrighted assets.
Usage: python3 build_promo.py
"""
import math, os, subprocess, wave, struct
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAVY=(11,31,58); NAVY2=(6,18,36); GOLD=(201,162,39); GOLDL=(240,205,110); WHITE=(245,247,250); MUTED=(184,196,214)
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def font(bold,size): return ImageFont.truetype(FB if bold else FR, int(size))
FPS=24; SCENE=4.3; TRANS=0.6
SCENES=[
 dict(kicker="SAAD SOLUTIONS  •  SELF-PROMO SAMPLE", title="Your business,\nbeautifully online.", sub="Web  •  Apps  •  Data  •  Growth  •  Video", cap="One team for your digital build.", icon="orbit"),
 dict(kicker="01  •  WORDPRESS & WEB", title="Websites that\nwork as hard\nas you do.", sub="Fast, clean WordPress and custom websites that turn visits into enquiries.", cap="WordPress  •  Custom websites  •  Web apps", icon="browser"),
 dict(kicker="02  •  MOBILE APPS", title="Apps your users\nwill love to\nopen.", sub="Android and iOS experiences designed around real people, not just screens.", cap="Mobile app design & development", icon="phone"),
 dict(kicker="03  •  WEB SCRAPING & DATA", title="Messy web data,\nmade clean\nand usable.", sub="Structured extraction delivered in tidy, ready-to-use files.", cap="Scraping  •  Extraction  •  Automation", icon="data"),
 dict(kicker="04  •  SEO & META ADS", title="Be found.\nBe clicked.\nGrow.", sub="SEO and Facebook & Instagram campaigns you can actually measure.", cap="SEO audits  •  Meta ads management", icon="growth"),
 dict(kicker="05  •  AI VIDEO & UI/UX", title="Video that stops\nthe scroll.", sub="Promo video, Reels and interfaces people genuinely enjoy using.", cap="AI video  •  Reels  •  UI/UX design", icon="play"),
 dict(kicker="LET'S BUILD IT", title="Saad Solutions", sub="Tell us about your project — we will reply with a clear plan and next steps.", cap="Message Saad Solutions on Guru", icon="orbit", cta=True),
]
TOTAL=SCENE*len(SCENES)-TRANS*(len(SCENES)-1)

def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def lerp(a,b,t): return a+(b-a)*t

def base(w,h):
    y=np.linspace(0,1,h)[:,None]; x=np.linspace(0,1,w)[None,:]
    r=(NAVY2[0]*(1-y)+NAVY[0]*y+18*np.exp(-(((x-.85)**2+(y-.12)**2)/.08)))
    g=(NAVY2[1]*(1-y)+NAVY[1]*y+22*np.exp(-(((x-.85)**2+(y-.12)**2)/.08)))
    b=(NAVY2[2]*(1-y)+NAVY[2]*y+30*np.exp(-(((x-.85)**2+(y-.12)**2)/.08)))
    return Image.fromarray(np.dstack([r,g,b]).clip(0,255).astype('uint8'),'RGB').convert('RGBA')

BASES={}
def get_base(w,h):
    if (w,h) not in BASES: BASES[(w,h)]=base(w,h)
    return BASES[(w,h)].copy()

def wrap(draw,text,f,maxw):
    lines=[]
    for para in text.split('\n'):
        words=para.split(); cur=''
        for wd in words:
            t=(cur+' '+wd).strip()
            if draw.textlength(t,font=f)<=maxw or not cur: cur=t
            else: lines.append(cur); cur=wd
        lines.append(cur)
    return lines

def draw_icon(d,kind,cx,cy,s,t,alpha):
    # s = half-size; alpha 0..255 ; gold/white line icon inside ring
    a=alpha
    ring_r=s*1.18
    d.ellipse([cx-ring_r,cy-ring_r,cx+ring_r,cy+ring_r],outline=GOLD+(int(a*.35),),width=max(3,int(s*.03)))
    start=(t*70)%360
    d.arc([cx-ring_r,cy-ring_r,cx+ring_r,cy+ring_r],start,start+110,fill=GOLD+(a,),width=max(5,int(s*.055)))
    wdt=max(6,int(s*.07)); gold=GOLD+(a,); wh=WHITE+(a,); mut=MUTED+(a,)
    if kind=="browser":
        d.rounded_rectangle([cx-s,cy-s*.72,cx+s,cy+s*.72],radius=s*.12,outline=wh,width=wdt)
        d.line([cx-s,cy-s*.38,cx+s,cy-s*.38],fill=wh,width=wdt)
        for i,dx in enumerate([-0.78,-0.55,-0.32]):
            d.ellipse([cx+dx*s-9,cy-s*.55-9,cx+dx*s+9,cy-s*.55+9],fill=gold if i==0 else mut)
        d.rounded_rectangle([cx-s*.75,cy-s*.12,cx+s*.1,cy+s*.18],radius=10,fill=gold)
        for i in range(3):
            yy=cy+s*(.34+i*.16); d.line([cx-s*.75,yy,cx+s*(.55-i*.18),yy],fill=mut,width=max(5,int(s*.045)))
    elif kind=="phone":
        d.rounded_rectangle([cx-s*.52,cy-s,cx+s*.52,cy+s],radius=s*.16,outline=wh,width=wdt)
        d.line([cx-s*.18,cy-s*.78,cx+s*.18,cy-s*.78],fill=mut,width=wdt)
        d.rounded_rectangle([cx-s*.34,cy-s*.55,cx+s*.34,cy-s*.05],radius=12,fill=gold)
        for i in range(3):
            yy=cy+s*(.16+i*.22); d.line([cx-s*.34,yy,cx+s*.34,yy],fill=mut,width=max(5,int(s*.05)))
        d.ellipse([cx-10,cy+s*.78-10,cx+10,cy+s*.78+10],fill=gold)
    elif kind=="data":
        # table + magnifier
        d.rounded_rectangle([cx-s,cy-s*.75,cx+s*.55,cy+s*.75],radius=14,outline=wh,width=wdt)
        for i in range(1,4):
            yy=cy-s*.75+i*s*.375; d.line([cx-s,yy,cx+s*.55,yy],fill=mut,width=4)
        d.line([cx-s*.45,cy-s*.75,cx-s*.45,cy+s*.75],fill=mut,width=4)
        d.line([cx+s*.05,cy-s*.75,cx+s*.05,cy+s*.75],fill=mut,width=4)
        d.rounded_rectangle([cx-s*.9,cy-s*.62,cx-s*.55,cy-s*.45],radius=6,fill=gold)
        mx,my,mr=cx+s*.55,cy+s*.45,s*.42
        d.ellipse([mx-mr,my-mr,mx+mr,my+mr],outline=gold,width=wdt+2)
        d.line([mx+mr*.7,my+mr*.7,mx+mr*1.35,my+mr*1.35],fill=gold,width=wdt+4)
    elif kind=="growth":
        d.line([cx-s,cy+s*.8,cx+s,cy+s*.8],fill=mut,width=wdt)
        heights=[.35,.6,.95,1.35]
        for i,hh in enumerate(heights):
            x0=cx-s+i*s*.52
            d.rounded_rectangle([x0,cy+s*.8-hh*s,x0+s*.34,cy+s*.8],radius=8,fill=gold if i==3 else wh)
        pts=[(cx-s*.83,cy+s*.25),(cx-s*.31,cy-s*.05),(cx+s*.21,cy-s*.35),(cx+s*.73,cy-s*.85)]
        d.line(pts,fill=GOLDL+(a,),width=wdt+2,joint='curve')
        d.polygon([(cx+s*.95,cy-s*1.02),(cx+s*.55,cy-s*.98),(cx+s*.78,cy-s*.62)],fill=GOLDL+(a,))
    elif kind=="play":
        d.rounded_rectangle([cx-s,cy-s*.68,cx+s,cy+s*.68],radius=s*.14,outline=wh,width=wdt)
        d.ellipse([cx-s*.42,cy-s*.42,cx+s*.42,cy+s*.42],fill=gold)
        d.polygon([(cx-s*.13,cy-s*.22),(cx-s*.13,cy+s*.22),(cx+s*.26,cy)],fill=NAVY+(a,))
        for i in range(5):
            xx=cx-s*.75+i*s*.375; d.ellipse([xx-8,cy+s*.52-8,xx+8,cy+s*.52+8],fill=mut)
    else: # orbit / logo mark
        d.ellipse([cx-s*.55,cy-s*.55,cx+s*.55,cy+s*.55],fill=gold)
        d.ellipse([cx-s*.55,cy-s*.55,cx+s*.05,cy+s*.55],fill=(160,124,24,a))
        for ang in (25,):
            pts=[]
            for deg in range(0,361,4):
                th=math.radians(deg); ex=math.cos(th)*s*1.05; ey=math.sin(th)*s*.38
                ca,sa=math.cos(math.radians(-ang)),math.sin(math.radians(-ang))
                pts.append((cx+ex*ca-ey*sa,cy+ex*sa+ey*ca))
            d.line(pts,fill=wh,width=wdt)
        px,py=pts[int((t*40)%len(pts))]
        d.ellipse([px-16,py-16,px+16,py+16],fill=WHITE+(a,))

def render_scene(idx,local,w,h):
    sc=SCENES[idx]; vert=h>w
    img=get_base(w,h)
    # drifting soft orbs
    ov=Image.new('RGBA',(w,h),(0,0,0,0)); od=ImageDraw.Draw(ov)
    for i,(ox,oy,r) in enumerate([(0.12,0.18,0.22),(0.9,0.78,0.26),(0.78,0.08,0.14)]):
        cx=(ox+0.02*math.sin(local*0.7+i*2))*w; cy=(oy+0.02*math.cos(local*0.6+i))*h; rr=r*min(w,h)
        od.ellipse([cx-rr,cy-rr,cx+rr,cy+rr],fill=(201,162,39,16) if i!=1 else (70,120,200,20))
    img=Image.alpha_composite(img,ov.filter(ImageFilter.GaussianBlur(60)))
    d=ImageDraw.Draw(img)
    p_in=ease(local/0.7); p_sub=ease((local-0.25)/0.7)
    # header
    m=int(w*0.075) if vert else int(w*0.055)
    hf=font(True, 30 if vert else 28)
    d.ellipse([m,52,m+34,86],fill=GOLD); d.arc([m-6,58,m+40,80],200,340,fill=WHITE,width=4)
    d.text((m+52,54),"SAAD SOLUTIONS",font=hf,fill=WHITE)
    sf=font(False,24 if vert else 22)
    label="SAMPLE / SELF-PROMO"
    d.text((w-m-d.textlength(label,font=sf),58),label,font=sf,fill=MUTED)
    # layout anchors
    if vert:
        icon_cx,icon_cy,icon_s=w/2, int(h*0.255), 185
        tx,ty,align=m,int(h*0.42),'left'; maxw=w-2*m
        title_size=92; sub_size=42
    else:
        icon_cx,icon_cy,icon_s=int(w*0.27),int(h*0.52),215
        tx,ty,align=int(w*0.47),int(h*0.24),'left'; maxw=w-tx-m
        title_size=88; sub_size=38
    pop=0.85+0.15*ease(local/0.6)
    draw_icon(d,sc['icon'],icon_cx,icon_cy+ (1-p_in)*40,icon_s*pop,local,int(255*p_in))
    # kicker
    kf=font(True,32 if vert else 30)
    slide=(1-p_in)*46
    d.rounded_rectangle([tx,ty+slide,tx+64,ty+slide+8],radius=4,fill=GOLD+(int(255*p_in),))
    d.text((tx,ty+26+slide),sc['kicker'],font=kf,fill=GOLDL+(int(255*p_in),))
    # title
    tf=font(True,title_size)
    lines=wrap(d,sc['title'],tf,maxw)
    y=ty+86+slide
    for ln in lines:
        d.text((tx,y),ln,font=tf,fill=WHITE+(int(255*p_in),)); y+=title_size*1.08
    # sub
    subf=font(False,sub_size); y+=18
    for ln in wrap(d,sc['sub'],subf,maxw):
        d.text((tx,y+(1-p_sub)*30),ln,font=subf,fill=MUTED+(int(255*p_sub),)); y+=sub_size*1.32
    if sc.get('cta'):
        bf=font(True,36 if vert else 34)
        txt="guru.com/freelancers/saad-solutions"
        bw=d.textlength(txt,font=bf)+64; bh=82; by=y+26
        d.rounded_rectangle([tx,by,tx+bw,by+bh],radius=41,fill=GOLD+(int(255*p_sub),))
        d.text((tx+32,by+20),txt,font=bf,fill=NAVY+(int(255*p_sub),))
    # caption pill (burned-in caption)
    cf=font(True,38 if vert else 34)
    cap=sc['cap']; cw=d.textlength(cap,font=cf)+72; ch=84
    cx0=(w-cw)/2; cy0=h-(210 if vert else 150)
    d.rounded_rectangle([cx0,cy0,cx0+cw,cy0+ch],radius=42,fill=(4,12,26,215),outline=GOLD+(180,),width=2)
    d.text(((w-d.textlength(cap,font=cf))/2,cy0+20),cap,font=cf,fill=WHITE)
    return img.convert('RGB')

def frame_at(time,w,h):
    # scene starts
    starts=[i*(SCENE-TRANS) for i in range(len(SCENES))]
    idx=max(i for i,s in enumerate(starts) if time>=s)
    local=time-starts[idx]
    img=render_scene(idx,local,w,h)
    if idx+1<len(SCENES) and local>SCENE-TRANS:
        nxt=render_scene(idx+1,local-(SCENE-TRANS),w,h)
        a=ease((local-(SCENE-TRANS))/TRANS)
        img=Image.blend(img,nxt,a)
    # progress bar
    d=ImageDraw.Draw(img); m=int(w*0.075) if h>w else int(w*0.055)
    y=h-64; d.rounded_rectangle([m,y,w-m,y+8],radius=4,fill=(255,255,255,60))
    d.rounded_rectangle([m,y,m+(w-2*m)*min(1,time/TOTAL),y+8],radius=4,fill=GOLD)
    return img

def make_music(path,dur):
    sr=44100; n=int(sr*dur); t=np.arange(n)/sr; out=np.zeros(n)
    # uplifting progression C - G - Am - F (frequencies), 2 bars each loop ~ chord every 3.31s
    chords=[[130.81,164.81,196.00,261.63],[98.00,146.83,196.00,246.94],
            [110.00,164.81,220.00,261.63],[87.31,174.61,220.00,261.63]]
    chord_len=dur/8
    for ci in range(8):
        ch=chords[ci%4]; s=int(ci*chord_len*sr); e=min(n,int((ci+1)*chord_len*sr)); tt=t[s:e]-t[s]
        env=np.minimum(1,tt/0.4)*np.minimum(1,(chord_len-tt)/0.4)
        pad=sum(np.sin(2*np.pi*f*tt)*0.055+np.sin(2*np.pi*f*2*tt)*0.012 for f in ch)
        out[s:e]+=pad*env
        # arpeggio 8ths
        step=chord_len/8
        for k in range(8):
            f=ch[k%4]*2; ss=s+int(k*step*sr); ee=min(n,ss+int(step*1.8*sr)); ttt=t[ss:ee]-t[ss]
            out[ss:ee]+=np.sin(2*np.pi*f*ttt)*0.07*np.exp(-ttt*4)
    # soft pulse (kick-like sine drop) on beats, 120bpm
    beat=0.5
    for b in np.arange(0.0,dur,beat):
        ss=int(b*sr); ee=min(n,ss+int(0.18*sr)); tt=t[ss:ee]-t[ss]
        out[ss:ee]+=np.sin(2*np.pi*(90-180*tt)*tt)*0.16*np.exp(-tt*14)
    # gentle hats (filtered noise ticks) offbeat
    rng=np.random.default_rng(7)
    for b in np.arange(0.25,dur,beat):
        ss=int(b*sr); ee=min(n,ss+int(0.05*sr)); tt=t[ss:ee]-t[ss]
        noise=np.diff(rng.standard_normal(ee-ss+1))
        out[ss:ee]+=noise*0.025*np.exp(-tt*60)
    fade=np.minimum(1,t/0.5)*np.minimum(1,(dur-t)/1.2)
    out=out*fade; out=out/max(0.001,np.max(np.abs(out)))*0.82
    stereo=np.column_stack([out,out])
    with wave.open(path,'wb') as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes((stereo*32767).astype('<i2').tobytes())

def build(w,h,outname,music):
    out=os.path.join(ROOT,'video',outname)
    cmd=['ffmpeg','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(FPS),'-i','-',
         '-i',music,'-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','medium',
         '-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',out]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    frames=int(TOTAL*FPS)
    for i in range(frames):
        img=frame_at(i/FPS,w,h)
        proc.stdin.write(img.tobytes())
        if i%120==0: print(outname,i,'/',frames,flush=True)
    proc.stdin.close(); proc.wait()
    print('done',out,proc.returncode)

if __name__=='__main__':
    os.makedirs(os.path.join(ROOT,'video'),exist_ok=True)
    music='/tmp/saad_promo_music.wav'; make_music(music,TOTAL)
    print('duration',TOTAL)
    build(1080,1920,'saad-solutions-promo-vertical-1080x1920.mp4',music)
    build(1920,1080,'saad-solutions-promo-horizontal-1920x1080.mp4',music)
