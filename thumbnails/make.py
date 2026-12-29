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
go("1_vagon",shade(base("a.jpg",.75,.75,.97,.56,1.35),300,330,620,480,.35),[("JAF ÎN",44,300,196,I,"l"),("TREN",40,548,262,RD,"l")])
go("2_sigiliu",shade(base("b.jpg",1,.5,1,.60,1.25),250,330,560,520,.4),[("VAGONUL",36,300,168,I,"l"),("13",40,610,330,RD,"l")])
go("3_focoase",shade(base("c.jpg",.5,.3,1,.56,1.3),380,90,760,200,.4),[("80",30,192,186,RD,"l"),("DE FOCOASE",244,192,116,I,"l")])
