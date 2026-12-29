"""python shorts/cover.py <clip> <secunda> <linia roșie> <linia albă> <out.jpg>: copertă verticală, text în zona vizibilă din grila Instagram (3:4)"""
import sys,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
c=cv2.VideoCapture(sys.argv[1]); c.set(0,float(sys.argv[2])*1000); _,f=c.read(); h,w=f.shape[:2]; cw=int(h*9/16); x=(w-cw)//2 if w>cw else 0; f=cv2.resize(f[:,x:x+min(cw,w)],(1080,1920),interpolation=cv2.INTER_LANCZOS4)
f=np.float32(cv2.convertScaleAbs(f,alpha=1.35,beta=10)); y=np.linspace(0,1,1920)[:,None,None]; f*=1-.7*np.clip((y-.56)/.2,0,1); im=Image.fromarray(np.uint8(f.clip(0,255))[...,::-1].copy()); d=ImageDraw.Draw(im); A="/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
def t(s,y,col):
    z=300
    while d.textlength(s,font=ImageFont.truetype(A,z))>950: z-=2
    g=ImageFont.truetype(A,z); b=d.textbbox((0,0),s,font=g); d.text(((1080-b[2]-b[0])/2,y-b[1]),s,font=g,fill=col,stroke_width=13,stroke_fill=(0,0,0)); return y+b[3]-b[1]+46
t(sys.argv[4],t(sys.argv[3],1180,(255,42,32)),(255,255,255)); im.save(sys.argv[5],quality=93)
