"""Cronologia ep. 002. Timpii planurilor sunt relativi la începutul replicii (secunde).
fel: v=clip din imagine, i=imagine 2.5D, s=clip 3D (tren), t=cadru 3D cu mișcare 2.5D, g=grafică."""
import json,os
D=os.path.dirname(os.path.abspath(__file__)); V=json.load(open(D+"/voice.json")); FPS=30
GAP=.40; LEAD=1.4; TITLE=4.8; END=9.0
PAUSE=dict(g9=.3,k2a=.3,a3=.3,X1=.7,a7=.9,b3=.6,b6=.55,b10=2.0,c1=.6,c4a=.6,c6=1.1,d2=.3,X2=.7,d3=.35,d4=.45,d5=.7,d8a=.7,d10=1.1,e6=.6,e8=.6,e9=1.0,f3=.35,f4=.7,f6=1.2,g2a=.7,g4=.3,X3=.45,g5=.8,g6a=.7,g8=.7,g10=1.2,h2=.8,h4=.7,h5=.7,h6=.7,h7=.7,h9=.7,h10=.6,h11=1.0,h13=1.2,i1=.35,i2=.8,i3=.6,i4=.6,i5=1.1,j1=.8,j3=.7,j3a=1.6,k4=1.0,k7=.7,k8=.8,k9=1.0,k10=1.5)
S={
"a1":[(0,"s","r_gara",{"date":"IULIE 2011","sub":"Giurgiu Nord, ora 15:30"}),(3.4,"i","a1_station",{"m":"right"})],
"a2":[(0,"v","a2_walk",{}),(2.9,"v","a2_stop",{})],
"a3":[(0,"t","r_sigiliu_rupt",{"m":"in"}),(1.35,"t","r_deschis",{"m":"in","dust":1})],
"X1":[(0,"v","x1_call",{"dlg":1})],
"a4":[(0,"t","r_lazi",{"m":"in","dust":1}),(2.3,"i","a4_fuze",{"m":"left","dust":1})],
"a5":[(0,"v","a5_gend",{}),(2.0,"g","zece",{})],
"a6":[(0,"i","a6_map",{"m":"in"})],
"a7":[(0,"i","a7_hand",{"m":"in"})],
"T":[(0,"t","r_titlu",{"m":"in","fog":1,"title":1})],
"b1":[(0,"g","harta1",{})],
"b2":[(0,"i","b2_factory",{"m":"in","fog":1,"date":"VINERI, 15 IULIE","sub":"Zărnești, județul Brașov"}),(4.3,"v","b2_load",{}),(7.6,"i","b2_papers",{"m":"in","dust":1})],
"b3":[(0,"i","b3_rocket",{"m":"in","dust":1}),(2.4,"g","racheta",{})],
"b3a":[(0,"t","r_amestec1",{"m":"right"}),(3.1,"t","r_amestec2",{"m":"left"})],
"b4":[(0,"v","b4_door",{}),(1.45,"t","r_sigiliu_zi",{"m":"in"})],
"b5":[(0,"v","b5_hand",{"flick":1})],
"b6":[(0,"i","b6_lantern",{"m":"in"}),(3.3,"v","b6_patrol",{})],
"b7":[(0,"g","doi",{})],
"b8":[(0,"s","ep002_inchisa_noapte_1080",{"long":1})],"b9":[],"b9a":[],"b10":[],
"c1":[(0,"t","r_predeal",{"m":"in","fog":1,"date":"SÂMBĂTĂ, 02:47","sub":"Predeal"})],
"c2":[(0,"s","r_cimpie",{})],
"c3":[(0,"g","harta2",{}),(2.6,"t","r_schimb",{"m":"left"})],
"c4":[(0,"s","r_stanesti",{"sub":"Stănești, județul Giurgiu"}),(4.0,"i","d6_field",{"m":"in"})],
"c4a":[(0,"i","c4a_clock",{"m":"in"}),(2.9,"t","r_giurgiu2",{"m":"right"})],
"c5":[(0,"g","opriri",{}),(4.6,"g","opriri2",{})],
"c6":[],
"d1":[(0,"i","d1_car",{"m":"in"}),(2.5,"v","d1_cans",{})],
"d2":[(0,"v","d2_look",{}),(2.1,"i","d2_note",{"m":"in"})],
"X2":[(0,"i","d2_door",{"src":"d2_look","m":"right","dlg":1})],
"d3":[(0,"i","d3_mec",{"m":"in","dust":1})],
"d4":[(0,"v","d4_face",{"dlg":1})],
"d5":[(0,"g","litri",{})],
"d6":[(0,"t","r_stanesti2",{"m":"in"}),(2.9,"i","d1_far",{"src":"d1_cans","m":"left"})],
"d7":[(0,"v","d7_road",{}),(1.8,"v","d7_heli",{})],
"d8":[(0,"g","ipoteza",{}),(2.3,"v","d8_jump",{"hyp":1}),(5.0,"i","d8_grip",{"m":"in","hyp":1}),(7.2,"v","d8_throw",{"hyp":1})],
"d8a":[(0,"t","r_vagon1",{"m":"in"})],
"d9":[(0,"i","d9_empty",{"m":"right"})],
"d10":[(0,"i","d10_cans",{"m":"in"})],
"e1":[(0,"v","e1_press",{"date":"DUMINICĂ, 17 IULIE"}),(2.7,"g","n64",{})],
"e1a":[(0,"i","e1a_truck",{"m":"right","fog":1}),(3.6,"g","mm122",{})],
"e2":[(0,"v","e2_mic",{"flash":1}),(3.0,"v","e2_general",{})],
"e3":[(0,"v","e3_paper",{})],"e4":[(0,"v","e4_paper",{})],"e5":[(0,"v","e5_paper",{})],"e6":[(0,"i","e6_paper",{"m":"in"})],
"e7":[(0,"v","e7_fax",{}),(2.6,"g","n80",{})],
"e8":[(0,"i","e8_crates",{"m":"in","dust":1,"flick":1})],
"e9":[(0,"i","e9_shadow",{"m":"in","dust":1}),(3.6,"i","e9_list",{"m":"in"})],
"f1":[(0,"i","f1_row",{"m":"in"})],
"f2":[(0,"i","f2_proc",{"m":"in"}),(1.78,"v","f2_tv",{"hyp2":1})],
"f3":[(0,"i","f3_face",{"m":"in"})],
"f4":[(0,"v","f4_talk",{"dlg":1})],
"f5":[(0,"i","f5_rails",{"m":"in"}),(1.3,"g","sud",{})],"f6":[(0,"g","nord",{})],
"g1":[(0,"v","g1_search",{"date":"LUNI, 18 IULIE","sub":"lângă Chitila"})],
"g2":[(0,"i","g2_well",{"m":"in","fog":1}),(3.1,"i","g2_down",{"m":"in","dust":1})],
"g2a":[(0,"i","g2a_lid",{"m":"right"})],
"g3":[(0,"i","g3_street",{"m":"in","flick":1}),(2.8,"i","g3_empty",{"m":"in","dust":1})],
"g4":[(0,"i","g4_bush",{"m":"right"}),(1.9,"i","g4_sack",{"m":"in"})],
"X3":[(0,"v","x3_radio",{"dlg":1})],
"g5":[(0,"g","n19",{})],
"g6":[(0,"i","g6_detector",{"m":"left","fog":1}),(3.9,"v","g6_hands",{})],
"g6a":[(0,"i","g6a_men",{"m":"in","fog":1})],
"g7":[(0,"i","g7_board",{"m":"in","dust":1}),(1.8,"g","harta3",{})],"g8":[],
"g9":[(0,"t","r_trece",{"m":"right","fog":1})],
"g10":[(0,"i","g10_track",{"m":"left","fog":1}),(1.3,"g","doua",{})],
"h1":[(0,"v","h1_raid",{}),(2.9,"i","h1_corr",{"m":"in","num":14,"at":.2,"cap":"oameni duși la audieri"}),(5.6,"i","h1_swab",{"m":"in"})],
"h2":[(0,"i","h2_snow",{"m":"in","snow":1})],
"h3":[(0,"i","h3_hall",{"m":"right","dust":1,"date":"AUGUST 2012"}),(2.4,"i","h3_file",{"m":"in","dust":1})],
"h4":[(0,"t","r_chitila",{"m":"in","fog":1,"sub":"stația Chitila"}),(3.4,"i","h4_clock",{"m":"in","fog":1})],
"h5":[(0,"i","h5_feet",{"m":"right"})],
"h6":[(0,"i","h6_wire",{"m":"in"}),(3.6,"i","h6_page",{"m":"in","dust":1})],
"h7":[(0,"s","r_cade",{})],
"h8":[(0,"v","h8_hammer",{}),(2.8,"i","h8_open",{"m":"in","fog":1})],
"h9":[(0,"v","h9_cart",{})],
"h10":[(0,"i","h10_sil",{"m":"in","fog":1})],
"h11":[(0,"g","varste",{})],
"h12":[(0,"i","h12_scale",{"m":"in","dust":1}),(3.4,"g","kile",{})],
"h12a":[(0,"i","h12a_open",{"m":"in","dust":1}),(1.2,"g","kile2",{})],
"h13":[(0,"i","h13_prints",{"m":"in","fog":1})],
"i1":[(0,"i","i1_house",{"m":"in","flick":1})],
"i2":[(0,"v","i2_tv",{"dlg":1})],
"i3":[(0,"i","i3_glass",{"m":"in"})],"i4":[(0,"i","i4_sack",{"m":"in"})],"i5":[(0,"i","i5_drag",{"m":"left"})],
"j1":[(0,"s","ep002_deschisa_zi_1080",{"long":1})],"j2":[],"j3":[],"j3a":[(1.2,"g","peste100",{})],
"k1":[(0,"v","k1_mec",{})],
"k2":[(0,"i","k2_door",{"m":"in"}),(2.5,"i","k2_bench",{"m":"left","dust":1})],
"k2a":[(0,"i","k2a_caps",{"m":"left"})],
"k3":[(0,"v","k3_corr",{"date":"NOIEMBRIE 2013"}),(3.8,"i","k3_shoulder",{"m":"in"})],
"k4":[(0,"i","k4_archive",{"m":"in","flick":1,"dust":1}),(2.9,"g","neaflat",{})],
"k5":[(0,"g","n1",{})],
"k6":[(0,"i","k6_pit",{"m":"in","date":"MARȚI, 19 IULIE 2011"}),(3.4,"v","k6_truck",{})],
"k7":[(0,"i","k7_desk",{"m":"in"})],
"k8":[(0,"i","k8_water",{"m":"in"}),(2.7,"i","k8_palm",{"m":"in"})],
"k9":[(0,"i","k9_bench",{"m":"right","dust":1}),(3.1,"i","k9_close",{"src":"b3_rocket","m":"left"})],
"k10":[(0,"s","r_final",{"max":6.5})],
"Z":[(0,"g","end2",{})],
}
AFTER=dict(a3=["X1"],d2=["X2"],g4=["X3"])
def build():
    ids=[k for k in V if k[0]!="X"]; t=LEAD; L={}; shots=[]; order=[]
    for k in ids:
        order+=[k]+AFTER.get(k,[])
        if k=="a7": order.append("T")
    order.append("Z")
    for n,k in enumerate(order):
        d=TITLE if k=="T" else END if k=="Z" else V[k]["d"]; L[k]=[t,d]; end=t+d+(0 if k in"TZ" else PAUSE.get(k,GAP)); st=0. if n==0 else t-.10
        for a,(r,kind,id_,o) in enumerate(S[k]): shots.append(dict(line=k,t0=round((st if a==0 and r==0 else t+r)*FPS),kind=kind,id=id_,o=o,L=t))
        t=end
    tot=round(t*FPS)
    for a,b in zip(shots,shots[1:]+[dict(t0=tot)]): a["t1"]=b["t0"]
    return L,shots,tot
def check():
    L,s,tot=build(); seen=set(); bad=0; real=mv=0
    for x in s:
        d=(x["t1"]-x["t0"])/FPS; lim=24 if x["o"].get("long") else 9.1 if x["line"]=="Z" else 6.6 if "max" in x["o"] else 5.02
        if d>lim or d<.7: print("DURATA",x["line"],x["id"],round(d,2)); bad+=1
        if x["id"] in seen: print("REPETAT",x["id"]); bad+=1
        seen.add(x["id"]); real+=d*(x["kind"]!="g"); mv+=d*(x["kind"] in "vs")
    print("planuri",len(s),"durata",f"{tot/FPS/60:.2f} min","realist %",round(100*real*FPS/tot,1),"clipuri %",round(100*mv*FPS/tot,1),"clipuri HF",sum(x["kind"]=="v" for x in s),"probleme",bad); return bad
if __name__=="__main__": check()
