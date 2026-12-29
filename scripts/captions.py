"""Subtitrare RO din cronologie: textul scris corect, timpii din transcriere."""
import sys,re; sys.path.insert(0,"video"); import tl
L,_,_=tl.build(); D={k:re.sub(r"^\[[^\]]*\] ","",v["t"]) for k,v in tl.V.items() if k in ("X1","X2","X3","d4","f4","i2")}
R=[("Iulie, două mii unsprezece","Iulie 2011"),("August, două mii doisprezece","August 2012"),("În august, două mii doisprezece","În august 2012"),("două mii treisprezece","2013"),("al treisprezecelea","al 13-lea"),("vagonul treisprezece","vagonul 13"),
("o sută douăzeci și doi de milimetri","122 de milimetri"),("șaizeci și patru","64"),("Optzeci","80"),("Șaptezeci de litri","70 de litri"),("La două noaptea","La 2 noaptea"),("La trei și jumătate după-amiaza","La 15:30"),("alte unsprezece vagoane","alte 11 vagoane"),("Nouăsprezece","19"),("Trebuiau să fie douăzeci","Trebuiau să fie 20"),("paisprezece oameni","14 oameni"),("peste o sută de","peste 100 de"),("cam douăzeci și cinci","cam 25"),("Douăzeci de focoase","20 de focoase"),("vreo paisprezece kilograme","vreo 14 kilograme"),("cincisprezece ani","15 ani"),("Celălalt, doisprezece","Celălalt, 12"),("unsprezece zile","11 zile"),("Zece jandarmi","10 jandarmi")]
def num(x):
    for a,b in R: x=x.replace(a,b)
    return x
def wt(x):  # greutatea la timp = lungimea rostită (cifrele înapoi în cuvinte)
    for a,b in R[::-1]: x=x.replace(b,a)
    return len(x)
f=lambda t:"%02d:%02d:%02d,%03d"%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
out=[];rows=[]
for k in sorted((k for k in L if k in tl.V),key=lambda k:L[k][0]):
    t,d=L[k]; x=num(D.get(k) or tl.V[k]["t"]); P=[]; cur=""
    for s in re.split(r"(?<=[.!?,:;]) ",x):
        if len(cur)+len(s)>74 or (cur and cur[-1] in ".!?" and len(cur)>28 and (len(s)>12 or s[-1] not in ".!?")): P.append(cur); cur=s
        else: cur=(cur+" "+s).strip()
    P.append(cur); P=[p for p in P if p]; n=sum(map(wt,P)); a=t
    for p in P: b=a+d*wt(p)/n; rows.append((a,b,("– " if k in D else "")+p)); a=b
for i,(a,b,p) in enumerate(rows):
    if len(p)>42: w=p.split(); j=min(range(1,len(w)),key=lambda j:abs(len(" ".join(w[:j]))-len(p)/2)); p=" ".join(w[:j])+"\n"+" ".join(w[j:])
    out.append(f"{i+1}\n{f(a)} --> {f(b)}\n{p}\n")
open("episodes/publish/002-captions-ro.srt","w").write("\n".join(out)); print(len(out),max(len(l) for o in out for l in o.split("\n")))
