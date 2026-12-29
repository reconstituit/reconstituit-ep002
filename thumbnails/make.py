"""python thumbnails/make.py: miniaturi ep. 002 (alb + roșu, om în plină faptă, 2–3 cuvinte)"""
import sys,cairo,cv2,numpy as np
R="thumbnails/src"; W,H=1280,720; I=(1,1,1); RD=(1,.13,.10); F="Anton"
def base(p,x,y,s,g=.70,sat=1.25,warm=0):
    im=cv2.imread(f"{R}/{p}"); h,w=im.shape[:2]; cw=int(w*s); ch=int(cw*9/16); X=int((w-cw)*x); Y=int((h-ch)*y); im=cv2.resize(im[Y:Y+ch,X:X+cw],(W,H),interpolation=cv2.INTER_AREA if cw>W else cv2.INTER_LANCZOS4)
    im=cv2.LUT(im,np.array([255*(i/255)**g for i in range(256)]).round().astype(np.uint8)); b=cv2.GaussianBlur(im,(0,0),26); im=cv2.addWeighted(im,1.32,b,-.32,0)
    hs=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); hs[...,1]=cv2.multiply(hs[...,1],sat); im=cv2.cvtColor(hs,cv2.COLOR_HSV2BGR); b=cv2.GaussianBlur(im,(0,0),1.6); return cv2.addWeighted(im,1.45,b,-.45,0)
def shade(im,x0,y0,rx,ry,a):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot((xx-x0)/rx,(yy-y0)/ry); k=1-a*np.clip(1.25-d,0,1)**.8; return (im*k[...,None]).clip(0,255).astype(np.uint8)
def go(n,im,T):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); a=np.ndarray((H,W,4),np.uint8,s.get_data())
    def draw(sh):
        for t,x,y,z,col,al in T:
            c.select_font_face(F,0,0); c.set_font_size(z); e=c.text_extents(t); X=x-(e.x_advance if al=="r" else e.x_advance/2 if al=="c" else 0); c.move_to(X,y); c.text_path(t); c.set_line_join(1)
            c.set_source_rgba(0,0,0,1); c.set_line_width(z*(.13 if sh else .055)); c.stroke_preserve(); c.set_source_rgba(*((0,0,0) if sh else col),1); c.fill()
    draw(True); s.flush(); k=cv2.GaussianBlur(a[...,3],(0,0),13).astype(np.float32)/255; im=(im*(1-.80*k)[...,None]).astype(np.uint8)
    c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.set_operator(cairo.OPERATOR_OVER); draw(False); s.flush(); al=a[...,3:4].astype(np.float32)/255; out=(im*(1-al)+a[...,:3]).clip(0,255).astype(np.uint8); cv2.imwrite(f"thumbnails/ep002_{n}.jpg",out,[1,94])
def low(im,y0=430,a=.72):   # jos mai întunecat, sub titlu
    k=1-a*np.clip((np.arange(H,dtype=np.float32)-y0)/(H-y0),0,1)**.8; return (im*k[:,None,None]).clip(0,255).astype(np.uint8)
go("4_veniti",low(base("striga_c.jpg",0,.15,1,.72,1.18)),[("VENIȚI",26,640,226,I,"l"),("REPEDE!",1254,640,226,RD,"r")])
go("5_erupt",low(base("striga_a.jpg",0,0,1,.72,1.18),400,.6),[("E RUPT!",1250,598,280,RD,"r")])
go("6_lazi",low(base("striga_c.jpg",0,.15,1,.72,1.18)),[("LIPSESC",26,646,212,I,"l"),("4 LĂZI!",1254,646,212,RD,"r")])
# 29 dec, 13:58: fapta în plină acțiune (ca la videourile care prind acum)
go("7_lada",shade(base("d8_throw.jpg",.62,.45,.74,.55,1.25),200,360,620,520,.55),[("80 DE",36,190,165,I,"l"),("FOCOASE",36,365,165,RD,"l")])
go("8_ciocan",low(base("h8_hammer.jpg",.75,.55,.86,.62,1.2),380,.55),[("NU ȘTIU",30,690,190,I,"l"),("CE E AICI",1252,690,190,RD,"r")])
go("9_deschisa",low(base("h8_open.jpg",.6,.6,.86,.62,1.2),60,0),[("CE AU",40,205,190,I,"l"),("FURAT?",40,400,190,RD,"l")])
go("10_jaf",low(base("striga_a.jpg",0,0,1,.72,1.18),330,.7),[("JAF ÎN",1250,455,190,I,"r"),("TREN",1250,680,235,RD,"r")])
