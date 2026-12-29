# CLAUDE.md: Reconstituit ep. 002 (Jaful din vagonul 13)
Regulile canalului: `reconstituit-core/CLAUDE.md` și `docs/adr/` (006 e obligatoriu). Aici: harta episodului.

| Ce | Unde |
|---|---|
| Fapte | `reconstituit-core/research/focoase-vagon13-fapte.md` |
| Povestea și textul rostit | `reconstituit-core/plans/ep002-poveste.md` → `voices/ep002/lines.json`, dialoguri `dialog.json`, efecte `sfx.json` |
| Vocea, efectele | `reconstituit-core`, `renders:voice/ep002`, `voice/ep002x`, `sfx/ep002` |
| Trenul 3D | `reconstituit-core/blender/train/` |

Livrare 1080p, fără 4K (proprietarul, 29 dec, 00:31). Fără teste: fiecare lucru se face o dată, bine. Autorii erau minori: fără nume, fără chip, doar mâini, umbre, siluete din spate. Verdictele nu sunt cunoscute: nimeni nu e declarat vinovat.

## Stadiu (29 dec, 02:30)
- Gata: vocea verificată, 98 de imagini, 21 de clipuri, grafica (24 de planuri), montajul pe timpi (146 de planuri, 8:53), mixul (`video/mix.py`, cu pista trenului separată).
- Rulează: travelling noapte `52402800601`, zi `52402813586`, cadre fixe 3D `planuri 52409696406` (core), clipuri LTX `52413554907`, `52414054355` (ep001 → `renders:ep002_clips`), adâncime `52414050202`.
- Urmează: clipurile 3D `r_gara:162 r_cimpie:120 r_stanesti:126 r_cade:162 r_final:210` (workflow `planuri`, `par=17`, după travelling-uri; fizica lăzilor e în `blender/train/lazi.json`), adâncime pentru `train/*.jpg` → `depth_train`, clipurile în `renders:clips`, randare 1080p, foi de contact, subtitrări, titlu și miniaturi.
