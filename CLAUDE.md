# CLAUDE.md: Reconstituit ep. 002 (Jaful din vagonul 13)
Regulile canalului: `reconstituit-core/CLAUDE.md` și `docs/adr/` (006 e obligatoriu). Aici: harta episodului.

| Ce | Unde |
|---|---|
| Fapte | `reconstituit-core/research/focoase-vagon13-fapte.md` |
| Povestea și textul rostit | `reconstituit-core/plans/ep002-poveste.md` → `voices/ep002/lines.json`, dialoguri `dialog.json`, efecte `sfx.json` |
| Vocea, efectele | `reconstituit-core`, `renders:voice/ep002`, `voice/ep002x`, `sfx/ep002` |
| Trenul 3D | `reconstituit-core/blender/train/` |

Livrare 1080p, fără 4K (proprietarul, 29 dec, 00:31). Fără teste: fiecare lucru se face o dată, bine. Autorii erau minori: fără nume, fără chip, doar mâini, umbre, siluete din spate. Verdictele nu sunt cunoscute: nimeni nu e declarat vinovat.

## Stadiu (29 dec, 04:15)
- Gata: vocea, 98 de imagini + adâncime, 34 de clipuri, grafica, 14 cadre 3D fixe (`renders:train`, adâncime `depth_train`), mixul (`renders:audio/ep002.m4a`), subtitrarea (`episodes/publish/002-captions-ro.srt`).
- Travelling-urile (noapte, zi) sunt gata, verificate și copiate în `renders:clips`. Lipsesc doar clipurile scurte r_gara r_cimpie r_stanesti r_cade r_final (core, 52429939678, ultimele 2 din 17 părți la 10:06).
- Apoi: `randare` cu `tag=ep002-render-1`, `audit_text_imagine.py`, titlu, miniaturi, descriere.
- Verificare text–imagine făcută pe cadre (146 de planuri); toate imaginile corectate sunt în `renders:img` (07:00), adâncimea lor rulează (`depth`). Mai lipsesc numai clipurile 3D.
- Miniaturi: `thumbnails/ep002_1_vagon.jpg` (recomandată), `_2_sigiliu`, `_3_focoase`. Titlu, descriere, capitole: `episodes/publish/002-youtube.md`.

## Short „ciocanul” (cerut de proprietar, 29 dec, 10:50; TikTok + Instagram)
- Cârlig: ciocanul lovește lada cu focoase în primele 0,3 s; răsturnare: „doi frați, 15 și 12 ani”; final: „un focos tot lipsea”. ~35 s, cadre native verticale.
- `shorts/edl.py` (planuri), `shorts/build.py` (`tiktok <assets> <core> out.mp4 [secunde]`; assets = renders ep002 + `sclips/`, `svoice/`), prompturi și generare: `reconstituit-ep001/ep002s/`, imagini `images/scurt/`, voce `core voices/ep002s`, `r_cade_v` (3D vertical).
- Autorii erau minori: doar siluete și mâini. „Acuzația spune”, „ar fi fost”. Publicarea o face proprietarul.

## Regulă TikTok (29 dec 2026, 11:01–11:15)
TikTok a respins „cumpărătorul” la Promote, contestația la fel, iar clipul are zero vizualizări. Pe TikTok: **nicio armă, muniție sau focos în imagine, voce, text ori descriere.** Variante: tren `build.py curat` („Zece jandarmi”), Ciorogârla `reconstituit-ep001/shorts` `fochist` („Fochistul”). „Ciocanul” rămâne doar pentru Instagram.

## Final (29 dec, 11:52)
- **Episodul: Release `ep002-render-1`** (1080p, 8:53, −14 LUFS), verificat cap-coadă, trimis proprietarului. Așteaptă: titlul și miniatura.
- **„Fochistul” (TikTok, 44 s)**: `build.py fochist`, trimis. Urmează „Zece jandarmi” și „Ciocanul”, după `r_cade_v` (core 52492096884).
- Regulă (proprietarul, 11:32–11:37): primește doar filme complete, niciodată probe sau stadii.
- Miniaturi noi (proprietarul, 11:49: ideea cu ceferistul care strigă + o replică din video): `ep002_4_veniti`, `_5_erupt`, `_6_lazi`. **Aleasă (12:12): `_5_erupt` „E RUPT!”, fără test A/B.** Titlul: propus nr. 1, neconfirmat.
- **4K cerut (proprietarul, 12:15, înlocuiește „fără 4K”)**: `render.yml` tag `ep002-4k-1`, run 52499186131. `r_cade_v` (core 52492096884) anulat ca să elibereze locurile; se reia cu „rerun failed jobs” după 4K. Upload: varianta 4K, unlisted.
- **„Fochistul” publicat (29 dec, 12:28)** pe TikTok (`7724670820273999126`) și Instagram, de proprietar. Promote respins la 12:34: „Community Guidelines violation”, neeligibil pentru For You (motiv generic). La 12:44 clipul avea deja eticheta „Contains AI-generated media”, deci nu a mai fost șters. Primul clip, tot etichetat, a fost și el respins. „Zece jandarmi” nu se urcă pe TikTok până la rezultatul contestației / Account check.
- **Titlu ales (proprietarul, 13:57): „Cum au jefuit un tren păzit de jandarmi”**; miniatura rămâne `_5_erupt`. 4K gata: Release `ep002-4k-1`. Urmează: upload unlisted (proprietarul), apoi completarea în Studio.
- **Urcat unlisted (29 dec, ~14:10): `YzIQJ-E-KVM`** (https://youtu.be/YzIQJ-E-KVM), 4K. Titlu, descriere (`episodes/publish/002-descriere.txt`, 11 capitole), miniatura „E RUPT!” 2560x1440 (text ridicat), 19 etichete, playlist „Jafuri din România, reconstituite”, subtitrare RO, ecran de final 8:45–8:53 (abonare + ep. 001), nu e pentru copii, fără promovare plătită, AI use = Yes, locuri/concepte automate oprite. Public: doar la cererea proprietarului.
- **PUBLIC (proprietarul, 29 dec, 14:24):** `YzIQJ-E-KVM`; verificările de drepturi și de reguli fără probleme, 4K procesat.
