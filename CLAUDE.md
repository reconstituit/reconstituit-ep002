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
- Lipsesc doar clipurile 3D din `reconstituit-core`: travelling noapte (run 52402800601), travelling zi (52402813586), scurtele r_gara r_cimpie r_stanesti r_cade r_final (52429939678). Se copiază în `renders:clips` (`ep002_inchisa_noapte_1080`, `ep002_deschisa_zi_1080`, `r_*`).
- Apoi: `randare` cu `tag=ep002-render-1`, `audit_text_imagine.py`, titlu, miniaturi, descriere.
