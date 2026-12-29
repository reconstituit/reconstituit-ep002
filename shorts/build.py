"""python shorts/build.py tiktok <assets> <core> <out.mp4> [stills]: montaj vertical 1080x1920; clipurile verticale sunt în <assets>/sclips"""
import sys,os,re,subprocess,json,difflib,unicodedata,numpy as np,cv2,cairo,pyloudnorm as pyln
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
from scipy.ndimage import minimum_filter1d,uniform_filter1d
W_,A,CORE,OUT=sys.argv[1:5]; sys.path[:0]=["shorts","video",CORE+"/sound"]
import edl,tl,heist_tracks as HT,voice_chain as VC
E=dict(curat=edl.CURAT,fochist=edl.FOCHIST,tren=edl.TREN,tren_ig=dict(edl.TREN,end=edl.TIKTOK['end'])).get(W_,edl.TIKTOK); E=dict(E,end=("POVESTEA COMPLETĂ","E PE CANAL")) if W_=="tiktok_yt" else E; W_="tiktok" if W_=="tiktok_yt" else W_; W_="tren" if W_=="tren_ig" else W_; WV=json.load(open("shorts/voce.json")); SR=44100; FPS=30; W,H=1080,1920; rng=np.random.default_rng(4)
def load(p): return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"]),np.float32).astype(np.float64)
def loud(x):
    e=np.sqrt(np.convolve(x*x,np.ones(2205)/2205,"same")); q=e[e>e.max()*.12]; return 20*np.log10(np.sqrt(np.mean(q**2))+1e-9)
def fades(x,a,b):
    x=x.copy(); n,m=int(a*SR),int(b*SR); x[:n]*=np.linspace(0,1,n); 
    if m: x[-m:]*=np.linspace(1,0,m)
    return x
ir=rng.normal(size=int(.35*SR))*np.exp(-np.linspace(0,7,int(.35*SR))); ir=sosfilt(butter(2,[250,4500],"bandpass",fs=SR,output="sos"),ir); ir/=np.sqrt((ir**2).sum())
nrm=lambda w: "".join(c for c in unicodedata.normalize("NFD",w.lower()) if c.isalnum())
def tighten(x,keep=.15,th=.045):
    """taie pauzele lungi; întoarce sunetul și funcția timp vechi -> timp nou"""
    h=int(.01*SR); e=np.sqrt(np.convolve(x*x,np.ones(3*h)/(3*h),"same"))[::h]; q=e<e.max()*th; cut=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if (j-i)*.01>keep+.06: cut.append((i*h+int(keep*.55*SR),min(len(x),j*h-int(keep*.45*SR))))
            i=j
        else: i+=1
    out=[];p=0
    for a,b in cut:
        s=x[p:a].copy(); n=min(200,len(s)); s[-n:]*=np.linspace(1,0,n); s2=s
        if p: s2[:n]*=np.linspace(0,1,n)
        out.append(s2); p=b
    s=x[p:].copy(); n=min(200,len(s)); s[:n]*=np.linspace(0,1,n) if p else 1; out.append(s)
    def m(t): return t-sum(max(0,min(t,b/SR)-a/SR) for a,b in cut)
    return np.concatenate(out),m
def tempo(x,r):
    y=subprocess.run(["ffmpeg","-v","error","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af",f"atempo={r}","-f","f32le","-"],input=x.astype(np.float32).tobytes(),stdout=subprocess.PIPE).stdout; return np.frombuffer(y,np.float32).astype(np.float64)
t=.12; SEG=[]; parts=[]
for line,a,b,text,shots,o in E["seg"]:
    p=next(q for q in (f"{A}/voice/{line}.mp3",f"{A}/svoice/{line}.mp3") if os.path.exists(q)); x=VC.chain(load(p),SR).astype(np.float64); ws=(WV.get(line) or tl.V.get(line) or {}).get("w") or []; b=min(b,len(ws)-1); tok=text.split()
    if line[0]=="X":
        if line=="X0": x=sosfilt(butter(4,[380,3000],"bandpass",fs=SR,output="sos"),x); x=np.tanh(x*3.2)/2.2
        else: x=x+fftconvolve(x,ir)[:len(x)]*.16
        e=np.abs(x)>np.abs(x).max()*.05; i0,i1=np.flatnonzero(e)[[0,-1]]; x=x[max(0,i0-800):i1+3000]; L=np.cumsum([0]+[len(w)+1.5 for w in tok]); T=[len(x)/SR*v/L[-1] for v in L]
    else:
        s0=max(0,ws[a][1]-.05) if a else 0.; s1=ws[b+1][1]-.03 if b+1<len(ws) else len(x)/SR; x=x[int(s0*SR):int(s1*SR)]; asr=[nrm(w) for w,_,_ in ws[a:b+1]]; st=[q[1]-s0 for q in ws[a:b+1]]; T=[None]*len(tok)
        for g in difflib.SequenceMatcher(None,asr,[nrm(w) for w in tok],False).get_matching_blocks():
            for k in range(g.size): T[g.b+k]=st[g.a+k]
        T[0]=T[0] if T[0] is not None else 0.; T.append(ws[b][2]-s0); k=1
        while k<len(T):
            if T[k] is None:
                j=k
                while T[j] is None: j+=1
                for q in range(k,j): T[q]=T[k-1]+(T[j]-T[k-1])*(q-k+1)/(j-k+1)
            k+=1
    x=fades(x,.006,.03); x,m=tighten(x); T=[m(v)/E["speed"] for v in T]; x=tempo(x,E["speed"]); x*=10**((-19-(1.5 if line[0]=="X" else 0)-loud(x))/20); d=len(x)/SR
    SEG.append(dict(t=t,d=d,tok=tok,T=T,shots=shots,o=o,line=line)); parts.append((t,x)); t+=d+(.05 if o.get("cont") else .13)
TOT=t+(.35 if W_=="short" else .6); N=int(TOT*SR); NF=int(TOT*FPS)
for i,s in enumerate(SEG): s["end"]=SEG[i+1]["t"]-.04 if i+1<len(SEG) else TOT
SH=[]
for s in SEG:
    s0=s["t"]-.04 if s is not SEG[0] else 0.; D=s["end"]-s0; w=np.cumsum([0]+[p[4] for p in s["shots"]]); w=w/w[-1]*D
    for q,p in enumerate(s["shots"]):
        if len(p)>5 and p[5]: w[q]=s["t"]+s["T"][next(i for i,c in enumerate(s["tok"]) if nrm(c)==nrm(p[5]))]-.05-s0
    for p,u,v in zip(s["shots"],w,w[1:]): SH.append(dict(a=s0+u,b=s0+v,id=p[0],x=p[1],z0=p[2],z1=p[3],y=None,ss=p[6] if len(p)>6 else edl.SS.get(p[0],.15),seg=s))
def _len(k):
    c=cv2.VideoCapture(f"{A}/sclips/{k}.mp4"); return (c.get(7)-1)/c.get(5)
for x in SH:   # niciun cadru înghețat: clipul începe mai devreme sau merge puțin mai lent
    L,D=_len(x["id"]),x["b"]-x["a"]; x["ss"]=max(0.,min(x["ss"],L-D)); x["rt"]=min(1.,(L-x["ss"])/D)
def cue(s,word): i=next(i for i,w in enumerate(s["tok"]) if nrm(w)==nrm(word)); return s["t"]+s["T"][i]
HIT=[edl.HIT0]+[cue(s,s["o"]["big"][2]) for s in SEG if s["o"].get("big")]+[s["t"]+s["d"]-1.9 for s in SEG if s["o"].get("end")]
print(W_,"durata",round(TOT,2),"planuri",len(SH),"cel mai lung",round(max(x["b"]-x["a"] for x in SH),2)); [print(f"{x['a']:6.2f}-{x['b']:6.2f} {x['id']} de la {x['ss']:.2f} viteza {x['rt']:.2f}") for x in SH]
# ---------------- sunet
def bp(x,a,b): return sosfilt(butter(2,[a,b],"bandpass",fs=SR,output="sos"),x)
def mix():
    v=np.zeros(N); act=np.zeros(N); fx=np.zeros(N)
    def put(b,x,t,g=1.): i=max(0,int(t*SR)); n=min(len(x),N-i); b[i:i+n]+=x[:n]*g
    for a,x in parts: put(v,x,a); act[int(a*SR):int(a*SR)+len(x)]=1
    me=pyln.Meter(SR); v*=10**((-16-me.integrated_loudness(v))/20)
    m=getattr(HT,"heist" if W_=="tiktok" else "vault_run")(TOT+9)[:N]; m=m*10**((-16-me.integrated_loudness(m))/20); du=fftconvolve(act,np.ones(int(.3*SR))/int(.3*SR),"same").clip(0,1); m=fades(m,.02,.5)*10**((-10.5+4*(1-du))/20)
    q=np.arange(int(2.2*SR))/SR; f=34+38*np.exp(-q*8); h=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-q*2.6)*np.minimum(1,q/.006); h=np.tanh(h*1.8)*.6
    for c in HIT: put(fx,h,c-.02,.55)
    S=([] if W_!="tiktok" else [("hammer_crate",0,edl.HIT0-.05,-15),("hammer_crate",0,.70,-16),("tick","s_palm",.2,-33)])+[("train_pass","s_train",0,-22),("train_ride","v_mec",0,-24),("train_ride","v_gend",0,-24),("summer_field","v_nota",0,-32),("steps_leaves","v_cans",0,-28),("train_ride","r_usa",0,-22),("train_ride","r_mers",0,-22),("tick","v_sapca",.1,-34),("steps_ballast","s_guards",0,-29),("wagon_door","s_door",.05,-25),("tick","s_tv",.1,-36),("police_radio","s_agents",0,-30),("cart","s_cart",0,-27),("phone_line","s_news",0,-38),("cell_door","k_cell",.12,-15),("furnace","k_fire",0,-27),("wind_forest","k_depot",0,-29),("tick","k_seal",.1,-34),("phone_line","k_phone",0,-33),("lab_hum","k_lab",0,-34),("snow_steps","k_arrest",0,-29),("police_radio","k_arrest",.3,-35),("court_room","k_court",0,-33),("paper","k_money",.3,-32)]
    for n,w,o,lv in S:
        q=[x for x in SH if re.sub("_n$","",x["id"])==w] if w else [SH[0]]
        if not q: continue
        x=q[0]; y=load(f"{A}/sfx/{n}.mp3")[:int((x["b"]-x["a"]+.5)*SR)]; y=fades(y,.004,min(.35,len(y)/SR/3)); y*=10**((lv-loud(y))/20); put(fx,y,x["a"]+o)
    y=load(f"{A}/sfx/crate_ballast.mp3")[:int(1.1*SR)]; y=fades(y,.003,.4); y*=10**((-20-loud(y))/20); c0=None
    for c0 in [x for x in SH if x["id"]=="r_cade_v"]:
        for o,g in((1.30,1.),(2.75,.9),(3.85,1.)):
            if 0<=o-c0["ss"]<c0["b"]-c0["a"]: put(fx,y,c0["a"]+o-c0["ss"],g)
    y=load(f"{A}/sfx/hammer_crate.mp3")[:int(.9*SR)]; y=fades(y,.003,.3); y*=10**((-19-loud(y))/20); (put(fx,y,cue(SEG[0],"ciocanul")+.08) if W_=="tiktok" else None)
    q=np.arange(int(1.7*SR))/SR; y=bp(rng.normal(size=len(q)),70,900)*(.35+.65*(.5+.5*np.sin(2*np.pi*11.5*q))**3); y=fades(y,.15,.5); y*=10**((-27-loud(y))/20); [put(fx,y,x["a"]-.1) for x in SH if x["id"]=="s_heli"]
    for i,x in enumerate(SH):
        if i and i%3==0: y=load(f"{A}/sfx/whoosh.mp3")[:int(.7*SR)]; y=fades(y,.01,.3); y*=10**((-31-loud(y))/20); put(fx,y,x["a"]-.22)
    st=np.stack([v+m+fx]*2,1); w=int(.011*SR); r=sosfilt(butter(1,300,"highpass",fs=SR,output="sos"),np.roll(m+.6*fx,w))*.35; st[:,0]+=r; st[:,1]-=r; c=10**(-1.8/20); st*=10**((-14-me.integrated_loudness(st))/20)
    for _ in range(2):
        pk=np.abs(st).max(1); g=uniform_filter1d(minimum_filter1d(np.minimum(1,c/np.maximum(pk,1e-9)),441),441); st*=g[:,None]; st*=10**((-14-me.integrated_loudness(st))/20)
    st=np.clip(st,-c,c); wavfile.write("/tmp/%s.wav"%W_,SR,(st*32767).astype(np.int16)); print("LUFS",round(me.integrated_loudness(st),2),"voce",round(me.integrated_loudness(v),1),"muzică",round(me.integrated_loudness(m),1),"efecte",round(me.integrated_loudness(fx),1))
# ---------------- imagine
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); C=cairo.Context(surf); BUF=np.ndarray((H,W,4),np.uint8,surf.get_data()); WH=(1,1,1); RED=(1,.16,.12); ORG=(1,.60,.14)
eo=lambda u: 1-(1-min(1,max(0,u)))**3
def tw(s,z,f="Anton"): C.select_font_face(f,0,0); C.set_font_size(z); return C.text_extents(s).x_advance
def txt(s,x,y,z,col=WH,a=1.,al="c",f="Anton",ol=.13):
    w=tw(s,z,f); C.move_to(x-(w/2 if al=="c" else w if al=="r" else 0),y); C.text_path(s); C.set_line_join(1); C.set_source_rgba(0,0,0,.92*a); C.set_line_width(z*ol); C.stroke_preserve(); C.set_source_rgba(*col,a); C.fill()
def punch(t0,t,cx,cy,k=.35):
    s=1+k*np.exp(-(t-t0)*13); C.save(); C.translate(cx,cy); C.scale(s,s); C.translate(-cx,-cy)
for s in SEG:   # grupuri de subtitrare
    G=[];cur=[]
    for i,w in enumerate(s["tok"]):
        cur.append(i); n=len(" ".join(s["tok"][j] for j in cur)); nx=len(s["tok"][i+1]) if i+1<len(s["tok"]) else 0
        if w[-1] in ".,!?:" or len(cur)==3 or n+nx+1>17: G.append(cur); cur=[]
    if cur: G.append(cur)
    for a in range(len(G)-1,0,-1):   # fără cuvinte de 1–2 litere singure
        if len(G[a])==1 and len(s["tok"][G[a][0]])<=2 and a+1<len(G): G[a+1]=G[a]+G[a+1]; del G[a]
    for a in range(len(G)-1,0,-1):   # ultimul cuvânt scurt nu rămâne singur
        if len(G[a])==1 and len(s["tok"][G[a][0]])<=6 and s["tok"][G[a-1][-1]][-1] not in ".,!?:" and len(" ".join(s["tok"][j] for j in G[a-1]+G[a]))<=20: G[a-1]+=G[a]; del G[a]
    s["G"]=G
CL={}
def source(x):
    k=x["id"]
    if k not in CL:
        c=cv2.VideoCapture(f"{A}/sclips/{k}.mp4"); fr=[]; q=c.get(5)
        while True:
            r,f=c.read()
            if not r: break
            fr.append(f)
        if not fr: raise SystemExit("lipsă "+k)
        CL.clear(); CL[k]=(fr,q)
    return CL[k]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); vg=1-.42*np.clip(np.hypot((xx-W/2)/(W*.95),(yy-H*.46)/(H*.72))-.35,0,1); vg*=1-.38*np.clip((yy-H*.52)/(H*.18),0,1)*np.clip((H*.86-yy)/(H*.12),0,1); vg*=1-.28*np.clip(1-yy/(H*.30),0,1); VG=cv2.merge([(vg*255).astype(np.uint8)]*3)
GR=[cv2.GaussianBlur(np.random.default_rng(i).normal(0,9,(H//2,W//2)).astype(np.float32),(0,0),.7) for i in range(6)]; GR=[cv2.resize(g,(W,H)).clip(-9,9) for g in GR]; GP=[cv2.merge([np.maximum(g,0).astype(np.uint8)]*3) for g in GR]; GM=[cv2.merge([np.maximum(-g,0).astype(np.uint8)]*3) for g in GR]
LUT=np.array([255*((i/255)**.72*.92+.08*(3*(i/255)**2-2*(i/255)**3)) for i in range(256)]).round().astype(np.uint8)
cache={}
def frame(n):
    t=n/FPS; i=next((i for i,x in enumerate(SH) if t<x["b"]),len(SH)-1); x=SH[i]
    if cache.get("i")!=i: cache.update(i=i,s=source(x))
    s,j=cache["s"]; u=(t-x["a"])/(x["b"]-x["a"]); X=x["x"] if not isinstance(x["x"],tuple) else x["x"][0]+(x["x"][1]-x["x"][0])*(3*u*u-2*u**3); z=(x["z0"]+(x["z1"]-x["z0"])*u)*(1+.09*np.exp(-(t-x["a"])*15)*(i>0)); hit=min((t-c for c in HIT if t>=c),default=9)
    im=s[min(len(s)-1,int(((t-x["a"])*x["rt"]+x["ss"])*j))]; cx=X*im.shape[1]
    h,w=im.shape[:2]; ch=h/z; cw=ch*W/H; cx=min(max(cx,cw/2),w-cw/2); cy=h*(x["y"] or (.5 if z<1.3 else .47)); cy=min(max(cy,ch/2),h-ch/2); sh=9*np.exp(-hit*9); dx,dy=sh*np.sin(t*91),sh*np.cos(t*77); k=H/ch
    f=cv2.warpAffine(im,np.float32([[k,0,W/2-cx*k+dx],[0,k,H/2-cy*k+dy]]),(W,H),flags=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); f=cv2.LUT(f,LUT); f=cv2.multiply(f,VG,scale=1/255)
    if hit<.12 and t>.2: f=cv2.convertScaleAbs(f,alpha=1+.4*(1-hit/.12),beta=14*(1-hit/.12))
    g=n%6; f=cv2.subtract(cv2.add(f,GP[g]),GM[g])
    C.save(); C.set_operator(cairo.OPERATOR_CLEAR); C.paint(); C.restore(); C.set_operator(cairo.OPERATOR_OVER); draw(t,x["seg"]); surf.flush(); a=BUF[...,3]; al=cv2.merge([255-a]*3); return cv2.add(cv2.multiply(f,al,scale=1/255),cv2.cvtColor(BUF,cv2.COLOR_BGRA2BGR))
def draw(t,s):
    o=s["o"]; lab="DIALOG RECONSTITUIT" if o.get("dlg") else "RECONSTITUIRE"; C.set_source_rgba(0,0,0,.38); w=tw(lab,30,"Barlow Condensed"); C.rectangle(56,168,w+56,48); C.fill(); C.arc(78,192,6,0,7); C.set_source_rgba(*ORG,.9); C.fill(); C.move_to(94,202); C.set_source_rgba(1,1,1,.85); C.show_text(lab)
    if t<2.9:   # cârligul, vizibil din primul cadru
        a=1 if t<2.6 else 1-(t-2.6)/.3; punch(0,t,W/2,430,.04); z=min(190,190*960/tw(E["head"][0],190)); txt(E["head"][0],W/2,420,z,RED,a); z2=min(120,120*960/tw(E["head"][1],120)); txt(E["head"][1],W/2,420+z2*1.22,z2,WH,a); C.restore()
    q=t-s["t"]
    if o.get("big"):
        c=cue(s,o["big"][2])
        if t>=c-.03: punch(c-.03,t,W/2,440+o.get("by",0),.5); z=min(330,330*900/tw(o["big"][0],330)); txt(o["big"][0],W/2,520+o.get("by",0),z,RED,1,ol=.09); txt(o["big"][1],W/2,650+o.get("by",0),100,WH); C.restore()
    if o.get("tag") and t<s["t"]+2.0 and t>=2.9: txt(o["tag"],W/2,300,44,WH,eo((t-max(2.9,s["t"]))/.2),f="Barlow Condensed",ol=.16)
    if o.get("ani"):
        for wd,l,xx_ in (("15","15 ANI",300),("12","12 ANI",780)):
            c=cue(s,wd)
            if t>=c-.03: punch(c-.03,t,xx_,520,.5); txt(wd,xx_,560,300,RED,ol=.09); txt("ANI",xx_,680,100,WH); C.restore()
    if o.get("note"): txt(o["note"],W/2,330,52,WH,eo(q/.25),f="Barlow Condensed",ol=.16)
    if o.get("end"):
        c=s["t"]+s["d"]-1.9
        if t>=c: punch(c,t,W/2,400,.2); z=min(118,118*930/tw(E["end"][0],118)); txt(E["end"][0],W/2,390,z,WH); z2=min(118,118*930/tw(E["end"][1],118)); txt(E["end"][1],W/2,390+z2*1.25,z2,RED); C.restore()
    for g,G in enumerate(s["G"]):
        a=s["T"][G[0]]; b=s["T"][s["G"][g+1][0]] if g+1<len(s["G"]) else s["d"]+.12
        if a-.03<=q<b-.03 or (g==0 and -.05<q<a):
            ws=[s["tok"][i].upper() for i in G]
            if o.get("dlg"): ws[0]=("„" if g==0 else "")+ws[0]; ws[-1]+=("”" if g==len(s["G"])-1 else "")
            z=112; full=" ".join(ws); z=min(z,z*930/tw(full,z)); x=W/2-tw(full,z)/2; k=1+.10*np.exp(-(q-a+.03)*18); C.save(); C.translate(W/2,1300); C.scale(k,k); C.translate(-W/2,-1300)
            for i,w in zip(G,ws): on=q>=s["T"][i]-.03 and (i+1>G[-1] or q<s["T"][i+1]-.03); txt(w,x,1330,z,ORG if on else WH,1,"l"); x+=tw(w+" ",z)
            C.restore(); break
if len(sys.argv)>5:
    for v in sys.argv[5:]: cv2.imwrite(f"/tmp/st_{W_}_{float(v):05.1f}.jpg",frame(int(float(v)*FPS)))
    sys.exit()
mix(); w=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","/tmp/%s.wav"%W_,"-vf","scale=out_color_matrix=bt709:out_range=tv","-c:v","libx264","-preset","medium","-crf","17","-maxrate","16M","-bufsize","32M","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:a","aac","-b:a","256k","-movflags","+faststart","-shortest",OUT],stdin=subprocess.PIPE)
for n in range(NF): w.stdin.write(frame(n).tobytes())
w.stdin.close(); sys.exit(w.wait())
