# Stage 3 — Pass 7 Import Manifest

> [!warning] SOD-Migration only. Import after Passes 1–6 and Pass 1 and Pass 6 Live Review fixes.

**13 Markdown files:** eight substantive replacements (four trio, three NPC, one mystery evidence), three review replacements, two new review records. Zero new character profiles, no deletions or renames. No journal, source, item, quest or mystery state, organization, place, asset, schema or one-shot changes.

## Prerequisites (archive SHA-256)
- Grand Review Stage 3.zip: fcc1e977174b763b96a2fb315709698d8c0512c07c703a2d9463ed0857068cc6
- Grand_Review_Stage_3_Pass_1_Overlay.zip: 87402be74bcaab8466f55416a69129efd30560da9613b31229ab294cc6513af5
- Grand_Review_Stage_3_Pass_1_Live_Review_Fix.zip: eac8c0eb5ffcbff6824f0db226dd6aa668a1c17ae4f66a953fe8c926bc97e5f9
- Grand_Review_Stage_3_Pass_2_Overlay.zip: cda8f5732f3f47bc2f257b10ab25944e3bcb64679ef3762e4cf65595f8b11349
- Grand_Review_Stage_3_Pass_3_Overlay.zip: 436bcb61b153c4371da45ae05108175e8e1f9636f121201c88de673ac45ec293
- Grand_Review_Stage_3_Pass_4_Overlay.zip: 75416980c8841f5cf2589a478c1d65db71aa9aa7ae9c83579ef2367fe8950ca8
- Grand_Review_Stage_3_Pass_5_Overlay.zip: 8860592048d6df79f8294c01f5457acf54efd1cb05f8b37fcc7c3e4e8044f7d9
- Grand_Review_Stage_3_Pass_6_Overlay.zip: aa3193d0ed332eb6c9272cf2e8164a9e301c6582c4a15bfb23924082ffc334f3
- Grand_Review_Stage_3_Pass_6_Live_Review_Fix.zip: b8a740651c5a5b3d7ae5369c357a39a5ba10797136c15249ad907391c434adf8

## Exact import paths

| Path | Action | Input SHA-256 (first 12) | Output SHA-256 (first 12) |
| --- | --- | --- | --- |
| Campaigns/Sands of Desolation/Mysteries/Who Is Billy.md | Replace | 1d251009930d | ce0ea09e652e |
| Campaigns/Sands of Desolation/Other/Arthur Morgan.md | Replace | 738127cebbff | e517eb5a9690 |
| Campaigns/Sands of Desolation/Other/Damien Castellanos.md | Replace | 8c2cfe978c5d | 4b59b389c29f |
| Campaigns/Sands of Desolation/Other/Soren.md | Replace | 3852c68daa1e | 60f1d9a45f62 |
| Campaigns/Sands of Desolation/The Party/Shared Body.md | Replace | d04138951d86 | 8cea465cc0c8 |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Character Continuity Register.md | Replace | 0e41e0c1cb85 | dd7355d0ec26 |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md | Replace | 4ca4fb2018f2 | 47aaa354c879 |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md | Replace | 3fefc5018f53 | 8ce925060058 |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 3 - Pass 7 Review.md | New | — | 11180a48440e |
| Worlds/Astodan/People/Duke Ingrail.md | Replace | 4c0f55d06f13 | da4d5603876d |
| Worlds/Astodan/People/Graves Hellborne.md | Replace | 290f37a112fb | d008625417c7 |
| Worlds/Astodan/People/Sylas.md | Replace | 19131ee43686 | 16873acc3700 |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 3 - Pass 7 Import Manifest.md | New | — | self-manifest |

## Static QA
- All eight substantive YAML frontmatters parse. Statuses, class/subclass, historical level, roster anchor, location, player, attitude, aliases and images retained; Arthur unspecified alignment. Mystery status Resolved unchanged.
- Original fenced components and DataviewJS identical. New bare and qualified wikilinks checked against the layered vault paths. Existing legacy issues remain for comprehensive audit.
- Eleven meaningful reciprocal pairs verified; no public Intrix or Quintex relationship rows. 112 unique continuity IDs. No source, journal, one-shot, quest state, mystery state, item or asset changes.
- ZIP CRC, exact file list and written file content verified. Local Obsidian rendering and Git verification require owner Live Review.
