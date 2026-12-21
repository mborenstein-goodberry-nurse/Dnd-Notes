# Stage 3 — Pass 6 Import Manifest

> [!warning] SOD-Migration only. Import after Passes 1–5 and Pass 1 Live Review fix.

**18 Markdown files:** thirteen historical PC profiles, five review/scope/register records (three replacements and two new). Zero new People/PC notes, no deletions or renames. No journal, source, item, quest, mystery, organization, place, asset or schema changes.

## Prerequisites (archive SHA-256)
- Grand Review Stage 3.zip: fcc1e977174b763b96a2fb315709698d8c0512c07c703a2d9463ed0857068cc6
- Grand_Review_Stage_3_Pass_1_Overlay.zip: 87402be74bcaab8466f55416a69129efd30560da9613b31229ab294cc6513af5
- Grand_Review_Stage_3_Pass_1_Live_Review_Fix.zip: eac8c0eb5ffcbff6824f0db226dd6aa668a1c17ae4f66a953fe8c926bc97e5f9
- Grand_Review_Stage_3_Pass_2_Overlay.zip: cda8f5732f3f47bc2f257b10ab25944e3bcb64679ef3762e4cf65595f8b11349
- Grand_Review_Stage_3_Pass_3_Overlay.zip: 436bcb61b153c4371da45ae05108175e8e1f9636f121201c88de673ac45ec293
- Grand_Review_Stage_3_Pass_4_Overlay.zip: 75416980c8841f5cf2589a478c1d65db71aa9aa7ae9c83579ef2367fe8950ca8
- Grand_Review_Stage_3_Pass_5_Overlay.zip: 8860592048d6df79f8294c01f5457acf54efd1cb05f8b37fcc7c3e4e8044f7d9

## Exact import paths

| Path | Action | Input SHA-256 (first 12) | Output SHA-256 (first 12) |
| --- | --- | --- | --- |
| Campaigns/Sands of Desolation/The Party/Amorpha.md | Replace | bf87add24c3f | cad0734d4a46 |
| Campaigns/Sands of Desolation/The Party/BearCrest.md | Replace | 6d3d52f760fa | 877b1b18e9b4 |
| Campaigns/Sands of Desolation/The Party/Cain.md | Replace | a53f71ab3158 | c7a5022a6408 |
| Campaigns/Sands of Desolation/The Party/Falatir.md | Replace | ddd34c5071e3 | ddbd37c740da |
| Campaigns/Sands of Desolation/The Party/Isabelle.md | Replace | ae11a581d676 | 1de31fb5d51e |
| Campaigns/Sands of Desolation/The Party/Jimminey.md | Replace | 73324ed3a9a8 | a11e98eb8c54 |
| Campaigns/Sands of Desolation/The Party/Jingles.md | Replace | 3a3bd8d691da | a7157c810523 |
| Campaigns/Sands of Desolation/The Party/Kona Threeman.md | Replace | 79d96426ce29 | 52d80eac7f09 |
| Campaigns/Sands of Desolation/The Party/Krieg.md | Replace | d5b6f21f6ce0 | 479e6c91e97b |
| Campaigns/Sands of Desolation/The Party/Linus Lightfoot.md | Replace | 8596abb91c7b | fae06b653224 |
| Campaigns/Sands of Desolation/The Party/Mirage.md | Replace | 8632bc723acf | 11cd8ca2c502 |
| Campaigns/Sands of Desolation/The Party/Noisy Owlbear.md | Replace | 5f4174ff6c36 | 06f9ebc0de5b |
| Campaigns/Sands of Desolation/The Party/Wasabi Meowgi.md | Replace | 6ca0fdbb2175 | be3c5b3b59de |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Character Continuity Register.md | Replace | 100275212f3a | 0e41e0c1cb85 |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md | Replace | 57310028e664 | 96b07f762422 |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md | Replace | 28d1d19ccf17 | 3fefc5018f53 |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 3 - Pass 6 Review.md | New | — | d620d55a7dfc |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 3 - Pass 6 Import Manifest.md | New | — | self-manifest |

## Static QA
- All 13 updated PC YAML frontmatters parse; status, type/subtype, player, class/subclass, levels, portraits and aliases unchanged. BearCrest race Unknown; approved relationship, status checkpoint and location edits verified.
- Original DataviewJS components preserved byte-for-byte in normalized text. Newly introduced explicit qualified links resolve against layered paths. Existing bare/legacy links and full technical audit remain for later stage.
- Verified targeted reciprocal relations and 108 unique continuity row IDs; one-shot and all journals/sources remain outside the overlay.
- No scenario/quest/mystery state changes. Local rendering and Git verification require owner Live Review.
