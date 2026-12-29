"""Montajul vertical „ciocanul” (TikTok, Instagram). Segment: (replică, primul cuvânt, ultimul [incl.], textul afișat, [planuri], opțiuni).
Plan: (clip, x 0..1, zoom de start, zoom de final, pondere, cuvântul de la care începe). Toate cadrele sunt native pe vertical."""
SS=dict(s_hammer=0.,s_open=.3)   # de unde se citește clipul
TIKTOK=dict(name="tiktok_ciocanul",speed=1.06,head=("FOCOASE DE RACHETĂ","LOVITE CU CIOCANUL"),end=("EPISODUL COMPLET","PE YOUTUBE: RECONSTITUIT"),seg=[
("s1",0,99,"Într-o ladă plină cu focoase de rachetă, cineva lovește cu ciocanul. Și habar n-are ce e înăuntru.",[("s_hammer",.5,1.0,1.06,1.0),("s_open",.5,1.0,1.12,1.0,"focoase"),("s_hammer",.5,1.35,1.5,1.0,"cineva",1.6),("s_palm",.5,1.0,1.12,1.0,"Și")],{}),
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
HIT0=.30   # clipa în care ciocanul atinge lada
