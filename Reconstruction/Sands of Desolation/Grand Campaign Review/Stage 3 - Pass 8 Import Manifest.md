# Stage 3 — Pass 8 Import Manifest

> [!warning] SOD-Migration only; apply after Passes 1–7 and Pass 1/6 Live Review fixes.

**23 Markdown files:** 15 PC profiles, 3 reciprocal corrections (2 NPCs and Damien), 3 review record replacements, 2 new review records. No new character profiles, no deletes/renames, no journal/source/item/quest/mystery state/artwork/schema/one-shot changes.

## Prerequisite archives (SHA-256)

- Grand Review Stage 3.zip: fcc1e977174b763b96a2fb315709698d8c0512c07c703a2d9463ed0857068cc6
- Grand_Review_Stage_3_Pass_1_Overlay.zip: 87402be74bcaab8466f55416a69129efd30560da9613b31229ab294cc6513af5
- Grand_Review_Stage_3_Pass_1_Live_Review_Fix.zip: eac8c0eb5ffcbff6824f0db226dd6aa668a1c17ae4f66a953fe8c926bc97e5f9
- Grand_Review_Stage_3_Pass_2_Overlay.zip: cda8f5732f3f47bc2f257b10ab25944e3bcb64679ef3762e4cf65595f8b11349
- Grand_Review_Stage_3_Pass_3_Overlay.zip: 436bcb61b153c4371da45ae05108175e8e1f9636f121201c88de673ac45ec293
- Grand_Review_Stage_3_Pass_4_Overlay.zip: 75416980c8841f5cf2589a478c1d65db71aa9aa7ae9c83579ef2367fe8950ca8
- Grand_Review_Stage_3_Pass_5_Overlay.zip: 8860592048d6df79f8294c01f5457acf54efd1cb05f8b37fcc7c3e4e8044f7d9
- Grand_Review_Stage_3_Pass_6_Overlay.zip: aa3193d0ed332eb6c9272cf2e8164a9e301c6582c4a15bfb23924082ffc334f3
- Grand_Review_Stage_3_Pass_6_Live_Review_Fix.zip: b8a740651c5a5b3d7ae5369c357a39a5ba10797136c15249ad907391c434adf8
- Grand_Review_Stage_3_Pass_7_Overlay.zip: 512c723621fd346ae7dd75b1fba3164de474613a01a173c827309c372c2efce0

## Exact import paths

| Path | Action | Input SHA-256 (first 12) | Output SHA-256 (first 12) |
| --- | --- | --- | --- |
| Campaigns/Sands of Desolation/Other/Damien Castellanos.md | Replace | 4b59b389c29f | dfdf1f6aa2c9 |
| Campaigns/Sands of Desolation/The Party/Aldren.md | Replace | 728399469c7e | 626723cabbf0 |
| Campaigns/Sands of Desolation/The Party/Caspian.md | Replace | b173b2286d03 | ccc08c388e87 |
| Campaigns/Sands of Desolation/The Party/Diane.md | Replace | 67540e4a6de6 | c47df73cdb70 |
| Campaigns/Sands of Desolation/The Party/Goose.md | Replace | 13cd025c07ea | 65751692efb7 |
| Campaigns/Sands of Desolation/The Party/Grayson.md | Replace | 35346aabceb4 | 421774a9c113 |
| Campaigns/Sands of Desolation/The Party/Hisirdoux.md | Replace | 094d8dec3981 | 7c1067bc9a44 |
| Campaigns/Sands of Desolation/The Party/Jonks.md | Replace | 2ce6afa12409 | 69989267a5f8 |
| Campaigns/Sands of Desolation/The Party/Ozzy.md | Replace | 569beef5967e | b173b0f4985f |
| Campaigns/Sands of Desolation/The Party/Phoebe.md | Replace | e8471a40391b | 856064a98fc0 |
| Campaigns/Sands of Desolation/The Party/Qhira.md | Replace | ee6dec5c954f | c00ad91abc1e |
| Campaigns/Sands of Desolation/The Party/Thornwick.md | Replace | a11657284552 | df25e4e2ecb4 |
| Campaigns/Sands of Desolation/The Party/Veldrin.md | Replace | 455c1f04f32b | 02f074bf748d |
| Campaigns/Sands of Desolation/The Party/Waffles.md | Replace | 7d2c319d9177 | 5fcefe150caa |
| Campaigns/Sands of Desolation/The Party/Weary.md | Replace | 220a4124f897 | 858fbee801d7 |
| Campaigns/Sands of Desolation/The Party/Wynn.md | Replace | ed4fa98b6bfb | 0cd608bf70be |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Character Continuity Register.md | Replace | dd7355d0ec26 | 12e07bf7a216 |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md | Replace | 47aaa354c879 | 07fb31ff8084 |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md | Replace | 8ce925060058 | 7a7bc8de68e9 |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 3 - Pass 8 Review.md | New | — | 68fd26f8c20d |
| Worlds/Astodan/People/Frail Grim.md | Replace | 4a8044af4494 | d2ac10337abc |
| Worlds/Astodan/People/Narci.md | Replace | fa383d50a3ae | 8bf56e3cc34f |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 3 - Pass 8 Import Manifest.md | New | — | self-manifest |

## Static QA
- All 18 substantive YAML frontmatters parse; 15 PC profiles retain player, image, location and status checkpoint. 13 Active / 2 Player Departed; group counts 7 / 6 / 2 unassigned. Unknown levels retained; explicit owner-confirmed class split and approved metadata.
- Fenced blocks on all substantive replacements byte-identical to layered inputs; existing dashboard predicates put Player Departed characters in Other and historical party members without code changes. New wikilinks resolved by path/name/known alias against layered files. Existing link issues reserved for Pass 9.
- 117 unique continuity IDs checked; private patron and romance excluded from Waffles/Aldren relationship metadata. All changed paths within approved scope. No new character profiles.
- ZIP archive validated after creation; local Obsidian rendering and Git/import checkpoint require owner Live Review.
