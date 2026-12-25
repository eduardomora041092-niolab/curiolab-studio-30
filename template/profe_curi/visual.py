"""Profe Curi E: visual-only reusable presenter layout. No audio generation."""
from pathlib import Path
import math
from PIL import Image,ImageDraw,ImageFont
import numpy as np
ASSET=Path(__file__).parent
FROM_ID=169
FORMAT='profe-curi-e'
W,H=1080,1920
POSES=('frente','presenta','senala')
def use_format(spec):
    return int(spec.ID)>=FROM_ID
def validate(spec):
    if not use_format(spec):return
    if getattr(spec,'VISUAL_FORMAT',None)!=FORMAT:
        raise ValueError('Profe Curi E required for new videos >=169; no fallback to old layout')
    if not callable(getattr(spec,'scene',None)):
        raise ValueError('A subject-specific projected 3D scene is required')
    cues=getattr(spec,'GESTURES',None)
    if not isinstance(cues,dict) or len(cues)<2 or len(cues)>len(spec.LINES)-2:
        raise ValueError('GESTURES: select at least two explanation scenes, not every scene')
    if any(not isinstance(i,int) or not 0<i<len(spec.LINES)-1 or not isinstance(pt,(list,tuple)) or len(pt)!=2 or any(not isinstance(c,(int,float)) for c in pt) or not (200<=pt[0]<=820 and 240<=pt[1]<=970) for i,pt in cues.items()):
        raise ValueError('GESTURES coordinates must be in the 1080x1920 original visual panel, not subtitles')
    if not all((ASSET/f'{n}.webp').is_file() for n in POSES):raise FileNotFoundError('Master presenter sprites missing')
def font(E,n):
    # Engine font has a supersampling factor; output uses native pixels.
    try:return ImageFont.truetype(E.FONT_B,n)
    except OSError:return ImageFont.truetype('DejaVuSans-Bold.ttf',n)
def rounded(im,box,r,fill,outline=None,width=1):
    ImageDraw.Draw(im).rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)
def wrap(d,text,f,maxw):
    out=[];line=''
    for w in text.split():
        candidate=(line+' '+w).strip()
        if d.textlength(candidate,font=f)>maxw and line:out.append(line);line=w
        else:line=candidate
    if line:out.append(line)
    return out
class PresenterTimeline:
    def __init__(self,E,spec,segs):
        validate(spec);self.E,self.spec,self.segs=E,spec,segs;self.source=E.Timeline(spec,segs);self.total=self.source.total
        self.sprites={name:Image.open(ASSET/f'{name}.webp').convert('RGBA') for name in POSES}
        self.bg=Image.new('RGBA',(W,H),'#0A1828');d=ImageDraw.Draw(self.bg)
        for y in range(H):
            k=y/H;d.line((0,y,W,y),fill=(8+int(8*k),20+int(14*k),34+int(22*k)))
        for x in range(0,W,90):d.line((x,0,x,H),fill='#132D3D')
        for y in range(0,H,90):d.line((0,y,W,y),fill='#132D3D')
        rounded(self.bg,(42,50,65,115),10,'#43E1D0')
        d.text((84,54),'CURIOLAB',font=font(E,53),fill='#FAFCFD')
        d.text((470,75),'STUDIO 30',font=font(E,28),fill='#87B2BD')
        rounded(self.bg,(778,58,995,110),25,'#102C37','#447A84',2)
        d.text((886,84),'CIENCIA',font=font(E,24),fill='#83E6D9',anchor='mm')
        rounded(self.bg,(48,180,998,1080),38,'#0C2032','#296D7B',4)
        rounded(self.bg,(75,206,972,1054),27,'#0B1B2A')
        self.mask=Image.new('L',(897,848),0);ImageDraw.Draw(self.mask).rounded_rectangle((0,0,896,847),radius=27,fill=255)
    def index(self,t):return self.source.index(t)
    def frame(self,t):
        E=self.E;i=self.source.index(t);a,b=self.source.bounds(i);u=max(0,t-a)
        # Crop science-only artwork: the original engine scene (without header/caption overlays).
        # Preserve object-specific geometry, preventing artificial 3D conversion of a flat drawing.
        raw=self.source.scene_img(i,t).crop((0,230,1080,1190))
        raw=raw.resize((897,848),Image.Resampling.LANCZOS).convert('RGBA');raw.putalpha(self.mask)
        im=self.bg.copy();im.alpha_composite(raw,(75,206));d=ImageDraw.Draw(im)
        point=self.spec.GESTURES.get(i)
        pose='senala' if point else ('frente' if i in (0,len(self.segs)-1) or i%2==0 else 'presenta')
        sprite=self.sprites[pose]
        height=535; width=round(height*sprite.width/sprite.height)
        scale=1+.015*math.sin(u*3.1);sprite=sprite.resize((round(width*scale),round(height*scale)),Image.Resampling.BICUBIC)
        x=25; y=1360-sprite.height+int(5*math.sin(u*3))
        if point:
            # User-approved visual cue: presenter faces upper-right. Keep finger aligned
            # with feature and away from caption; highlight in the actual scene coordinates.
            tx=75+point[0]*897/1080;ty=206+(point[1]-230)*848/960
            y=int(max(480,min(1360-sprite.height,ty-15)))
            x=int(max(20,min(160,tx-sprite.width-85)))
            radius=20+4*math.sin(u*3)
            d.ellipse((tx-radius,ty-radius,tx+radius,ty+radius),outline='#F2D174',width=4)
        im.alpha_composite(sprite,(x,y));d=ImageDraw.Draw(im)
        d.text((510,1170),'PROFE CURI',font=font(E,38),fill='#E5F8FA')
        d.text((510,1232),'OBSERVA' if point else 'CURIOLAB',font=font(E,25),fill='#62D9CB')
        rounded(im,(510,1280,960,1287),3,'#234958')
        rounded(im,(510,1280,510+max(3,round(450*t/self.total)),1287),3,'#5FE8D1')
        # Full captions in a dedicated lower-safe band, never on the hands.
        rounded(im,(50,1376,966,1585),30,'#0B1725','#315967',3)
        d=ImageDraw.Draw(im);text=self.segs[i]['text'];sz=47
        f=font(E,sz);lines=wrap(d,text,f,850)
        while len(lines)>3 and sz>32:
            sz-=1;f=font(E,sz);lines=wrap(d,text,f,850)
        if len(lines)>3:raise ValueError('Caption too long for approved safe zone')
        lh=sz+12; cy=1481-(len(lines)-1)*lh/2
        for j,line in enumerate(lines):d.text((508,cy+j*lh),line,font=f,fill='#FFFFFF',anchor='mm')
        return im.convert('RGB')
