"""Montajul vertical „ciocanul” (TikTok, Instagram). Segment: (replică, primul cuvânt, ultimul [incl.], textul afișat, [planuri], opțiuni).
Plan: (clip, x 0..1, zoom de start, zoom de final, pondere, cuvântul de la care începe). Toate cadrele sunt native pe vertical."""
SS=dict(s_hammer=1.21,s_open=.3)   # de unde se citește clipul
TIKTOK=dict(name="tiktok_ciocanul",speed=1.06,head=("FOCOASE DE RACHETĂ","LOVITE CU CIOCANUL"),end=("EPISODUL COMPLET","PE YOUTUBE: RECONSTITUIT"),seg=[
("s1",0,99,"Într-o ladă plină cu focoase de rachetă, cineva lovește cu ciocanul. Și habar n-are ce e înăuntru.",[("s_hammer",.5,1.0,1.06,1.0),("s_open",.5,1.0,1.12,1.0,"focoase"),("s_hammer",.5,1.35,1.5,1.0,"cineva",.95),("s_palm",.5,1.0,1.12,1.0,"Și")],{}),
("s2",0,99,"Vara lui 2011. Dintr-un tren păzit de zece jandarmi dispar 80 de focoase.",[("s_train",.5,1.0,1.05,1.0),("s_guards",.5,1.0,1.08,1.0,"păzit"),("s_door",.5,1.0,1.1,1.0,"dispar")],{"big":("80","DE FOCOASE","80"),"tag":"IULIE 2011 · BRAȘOV–GIURGIU"}),
("h7",0,8,"O ladă cade pe pietre. Apoi încă una. Patru.",[("r_cade_v",.5,1.0,1.04,1.0)],{}),
("X1",0,0,"E rupt! Veniți repede! Aici!",[("s_door",.5,1.45,1.6,1.0,None,1.7)],{"dlg":1}),
("k7",0,4,"Elicoptere. Procurori militari. Servicii secrete.",[("s_heli",.5,1.0,1.1,1.0),("s_agents",.5,1.0,1.1,1.0,"Procurori"),("s_well",.5,1.0,1.1,1.0,"Servicii")],{}),
("s3",0,99,"Iar jandarmii? Acuzația spune că, trei ore, s-au uitat la televizor.",[("s_tv",.5,1.0,1.08,1.0),("s_tv",.5,1.45,1.6,1.0,"trei",2.0)],{"note":"Potrivit acuzației. Verdictul nu ne este cunoscut."}),
("s4",0,99,"După un an, procurorii spun cine ar fi fost hoții. Doi frați.",[("s_cart",.5,1.0,1.08,1.0),("s_cart",.5,1.4,1.5,1.0,"Doi",2.4)],{}),
("h11",0,5,"Unul avea 15 ani. Celălalt, 12.",[("s_cart",.5,1.75,2.0,1.0,None,3.2)],{"ani":1}),
("s5",0,99,"Ce au furat au aflat abia a doua zi. De la televizor.",[("s_news",.5,1.0,1.12,1.0)],{}),
("s6",0,99,"Dar, din 80 de focoase, unul tot lipsea.",[("s_palm",.5,1.35,1.6,1.0,None,1.8)],{"end":1}),
])
# „Zece jandarmi”: varianta TikTok, fără nicio armă sau muniție în imagine, voce ori text (TikTok a respins primul clip, 29 dec 2026)
CURAT=dict(name="tiktok_zece_jandarmi",speed=1.06,head=("10 JANDARMI","ȘI UN TREN JEFUIT"),end=("EPISODUL COMPLET","PE YOUTUBE: RECONSTITUIT"),seg=[
("t1",0,99,"Zece jandarmi păzeau trenul ăsta. Și totuși, din el au dispărut patru lăzi.",[("r_cade_v",.5,1.0,1.05,1.0,None,.55),("s_guards_n",.5,1.0,1.08,1.0,"păzeau"),("s_door",.5,1.0,1.08,1.0,"Și")],{"tag":"IULIE 2011 · BRAȘOV–GIURGIU"}),
("t2",0,99,"Înăuntru era încărcătură militară. Hoții nici măcar nu știau.",[("r_cade_v",.5,1.0,1.06,1.0,None,2.2)],{}),
("X1",0,0,"E rupt! Veniți repede! Aici!",[("s_door",.5,1.45,1.6,1.0,None,1.7)],{"dlg":1}),
("k7",0,4,"Elicoptere. Procurori militari. Servicii secrete.",[("s_heli",.5,1.0,1.1,1.0),("s_agents",.5,1.0,1.1,1.0,"Procurori"),("s_well",.5,1.0,1.1,1.0,"Servicii")],{}),
("s3",0,99,"Iar jandarmii? Acuzația spune că, trei ore, s-au uitat la televizor.",[("s_tv_n",.5,1.0,1.08,1.0),("s_tv_n",.5,1.45,1.6,1.0,"trei",2.0)],{"note":"Potrivit acuzației. Verdictul nu ne este cunoscut."}),
("e9",0,99,"Anchetatorii se gândesc la un furt pus la cale din interior. Cine altcineva putea ști ce e în vagonul 13?",[("s_agents",.5,1.35,1.5,1.0,None,1.4),("s_train",.5,1.0,1.06,1.0,"Cine")],{}),
("s4",0,99,"După un an, procurorii spun cine ar fi fost hoții. Doi frați.",[("s_cart",.5,1.0,1.08,1.0),("s_cart",.5,1.4,1.5,1.0,"Doi",2.4)],{}),
("h11",0,5,"Unul avea 15 ani. Celălalt, 12.",[("s_cart",.5,1.75,2.0,1.0,None,3.2)],{"ani":1}),
("s5",0,99,"Ce au furat au aflat abia a doua zi. De la televizor.",[("s_news",.5,1.0,1.12,1.0)],{"end":1}),
])
# „Fochistul”: varianta fără nicio armă în imagine, voce sau text (TikTok a respins „cumpărătorul”, 29 dec 2026). Clipuri native verticale: <assets>/sclips
FOCHIST=dict(name="fochistul",speed=1.08,head=("10 LUNI ÎNCHIS","PENTRU UN FURT NEFĂCUT"),end=("EPISODUL COMPLET","PE YOUTUBE: RECONSTITUIT"),seg=[
("k1",0,99,"A stat zece luni închis pentru un furt pe care nu-l făcuse. Iar urma hoților era deja la dosar.",[("k_cell",.5,1.0,1.10,1.0),("k_cell",.5,1.45,1.6,1.0,"pentru",2.0),("k_lab",.5,1.0,1.1,1.0,"Iar")],{}),
("k2",0,99,"Era fochistul unei unități militare. Omul de la cazane. Într-o noapte de ianuarie, cineva golește depozitul.",[("k_fire",.5,1.0,1.08,1.0),("k_fire",.5,1.4,1.55,1.0,"Omul",1.8),("k_depot",.5,1.0,1.12,1.0,"Într-o")],{"tag":"IANUARIE 2009 · CIOROGÂRLA"}),
("f_e1",0,13,"Procurorii cred că numai cineva familiarizat cu locul putea să umble așa la sigiliu.",[("k_seal",.5,1.0,1.12,1.0),("k_seal",.5,1.5,1.65,1.0,"putea",2.2)],{}),
("f_e6",9,20,"Întreba mereu ce mănâncă copiii lui. Răspunsul era același: margarină pe pâine.",[("k_phone",.5,1.0,1.1,1.0),("k_bread",.5,1.0,1.1,1.0,"Răspunsul")],{"note":"Așa a povestit el, ani mai târziu, la televizor."}),
("k3",0,99,"Aproape un an mai târziu, poliția prinde alți oameni. Iar urmele se potrivesc.",[("k_arrest",.5,1.0,1.1,1.0),("k_lab",.5,1.4,1.6,1.0,"Iar",.2)],{}),
("f_h2",0,15,"Ianuarie 2011. Un tribunal militar îi condamnă pe cei trei pentru furt. 15 ani. 14. 14.",[("k_court",.5,1.0,1.06,1.0),("k_court",.5,1.3,1.45,1.0,"15",1.9)],{"big":("15 ANI","PENTRU FURT","15")}),
("f_h4",0,14,"Abia în septembrie, judecătorii militari îi achită definitiv pe cei trei de acuzația de furt.",[("k_exit",.5,1.0,1.08,1.0),("k_exit",.5,1.35,1.5,1.0,"definitiv",2.0)],{"note":"Au rămas condamnări pentru călcarea consemnului."}),
("f_i1",0,15,"Fochistul a dat statul în judecată. A cerut 500.000 de euro. A primit zece mii.",[("k_cold",.5,1.0,1.08,1.0),("k_money",.5,1.0,1.12,1.0,"cerut"),("k_cold",.5,1.35,1.5,1.0,"primit",.8)],{"end":1}),
])
# „Trenul” (proprietarul, 29 dec 2026, 21:08): pornește direct cu trenul în mers, oamenii și mecanicul
TREN=dict(name="trenul",speed=1.07,head=("L-AU JEFUIT","CU 10 JANDARMI LA BORD"),end=("POVESTEA COMPLETĂ","E PE CANAL"),seg=[
("m1",0,99,"Un tren cu focoase de rachetă. Zece jandarmi. Și un mecanic care îl oprește în câmp.",[("r_vine_v",.5,1.0,1.04,1.0,None,1.35),("v_gend",.5,1.0,1.08,1.0,"Zece",.3),("v_mec",.5,1.0,1.08,1.0,"Și",.2)],{"tag":"IULIE 2011 · BRAȘOV–GIURGIU"}),
("d1",0,99,"La Stănești, lângă linie, așteaptă o mașină. Mecanicul duce spre ea niște canistre.",[("v_mec",.5,1.35,1.5,1.0,None,2.2),("v_cans",.5,1.0,1.1,1.0,"Mecanicul",.1)],{}),
("d2",0,99,"Jandarmii îl văd. Își notează numărul mașinii. Și atât.",[("v_nota",.5,1.0,1.12,1.0,None,.2)],{}),
("X1",0,0,"E rupt! Veniți repede! Aici!",[("s_door",.5,1.0,1.12,1.0,None,.3)],{"dlg":1}),
("m2",0,99,"La capătul drumului, ușa vagonului 13 e deschisă. Dinăuntru lipsesc patru lăzi.",[("r_langa_v",.5,1.0,1.04,1.0,None,.2),("s_door",.5,1.5,1.7,1.0,"Dinăuntru",2.2)],{"big":("4 LĂZI","CU FOCOASE","patru")}),
("d3",0,99,"A doua zi, mecanicul recunoaște.",[("v_sapca",.5,1.0,1.06,1.0,None,.1)],{}),
("d4",0,99,"Am oprit ca să vând motorină.",[("v_sapca",.5,1.35,1.5,1.0,None,1.6)],{"dlg":1}),
("d10",0,99,"Motorina explică oprirea. Nu explică furtul.",[("r_vine_v",.5,1.0,1.03,1.0,None,.2),("r_cade_v",.5,1.0,1.05,1.0,"Nu",.7)],{}),
("s4",0,99,"După un an, procurorii spun cine ar fi fost hoții. Doi frați.",[("s_cart",.5,1.0,1.08,1.0),("s_cart",.5,1.4,1.5,1.0,"Doi",2.4)],{}),
("h11",0,5,"Unul avea 15 ani. Celălalt, 12.",[("s_cart",.5,1.75,2.0,1.0,None,3.2)],{"ani":1}),
("s5",0,99,"Ce au furat au aflat abia a doua zi. De la televizor.",[("s_news",.5,1.0,1.12,1.0)],{"end":1}),
])
HIT0=.17   # clipa în care ciocanul atinge lada
