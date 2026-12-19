# Stage 4 — Pass 1 import manifest

> [!warning] Restricted review workspace
> Apply on SOD-Migration only after all Stage 3 overlays. Historical cutoff S90 / legacy S94; no newer Production change.

**Archive:** Grand_Review_Stage_4_Pass_1_Overlay.zip  
**Contents:** 27 Markdown files — 22 replacements and 5 additions (including this manifest). Of those, 19 existing Place files and one new Place, one existing Map metadata alias, and six review records (two replacements, four additions including the independently approved roadmap addendum). No removals or renames.

This overlay is relative to the vault root. Apply after confirming the Stage 4 initial snapshot and local Git checkpoint. If any target has subsequent local changes, compare and reconcile instead of blindly overwriting. The manifest records SHA-256 prefixes for exact pre/post comparison; the self-manifest does not hash itself.

| Vault-relative path | Operation | Before SHA-256 (12) | After SHA-256 (12) |
| --- | --- | --- | --- |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Live Session Integration - Roadmap Addendum.md | New | — | 8c68dee02ea9 |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md | Replace | 2bf36666faa5 | 33ec191fd29b |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md | Replace | f6ba88b72509 | 66f9e494921e |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 4 - Pass 1 Review.md | New | — | 835ce02b84e8 |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Worldbuilding Continuity Register.md | New | — | 5c39d8598280 |
| Worlds/Astodan/Maps/Astrodan.md | Replace | f83f889412d8 | 396040c6efb1 |
| Worlds/Astodan/Places/Arbiters of Reason.md | Replace | f9d812507332 | 8d0d64f6a086 |
| Worlds/Astodan/Places/Astofen.md | Replace | 52b4b115f760 | e632f68c8c6e |
| Worlds/Astodan/Places/City of Rust.md | Replace | 78bcad68dcf0 | e1230e0f5342 |
| Worlds/Astodan/Places/Draconian Empire.md | New | — | 4f1bf4284492 |
| Worlds/Astodan/Places/Dwarven Forge.md | Replace | dc5e1a968c58 | 8b2ab8051f92 |
| Worlds/Astodan/Places/Emerald Mines.md | Replace | cce1f8f13217 | 990d9bcd9282 |
| Worlds/Astodan/Places/Emerald Mountains.md | Replace | ee726c901278 | 697adac3aa51 |
| Worlds/Astodan/Places/Gilded Lands.md | Replace | 05d8f75666f7 | 1e43d2e0be87 |
| Worlds/Astodan/Places/Griffin Empire.md | Replace | 2b4d8c7cb73f | 6cb2c24c4a71 |
| Worlds/Astodan/Places/Heralds of Draconia.md | Replace | 2bd039e1ac39 | 5d38145910a5 |
| Worlds/Astodan/Places/New Phyrexia.md | Replace | 36f4ac830c11 | 37ad5e7ac1c8 |
| Worlds/Astodan/Places/Resurgence.md | Replace | 2785772db4c7 | bcdc12999448 |
| Worlds/Astodan/Places/Sirvanna Proper.md | Replace | 04b854ac837d | f447d0834172 |
| Worlds/Astodan/Places/Sirvanna.md | Replace | af39b5da06da | 74daf367eed3 |
| Worlds/Astodan/Places/Sun Home.md | Replace | b043733538d7 | b1b91fa65178 |
| Worlds/Astodan/Places/Templars of Fate.md | Replace | 1bd1018a90b8 | ba8795e597ea |
| Worlds/Astodan/Places/The Dominion.md | Replace | 6a929843aeac | 711b1ffbf617 |
| Worlds/Astodan/Places/The Grand Eye.md | Replace | 01b693eaa9bc | b8e9b541f1b4 |
| Worlds/Astodan/Places/The Wastes.md | Replace | 09dc44ae97f3 | 26df7adc0796 |
| Worlds/Astodan/Places/Woods of Wonder.md | Replace | dfee45e1860e | 59d22b2c4dab |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 4 - Pass 1 Import Manifest.md | New | — | self-manifest |

## Static QA

- Fresh baseline ZIP integrity and unique paths verified; all 36 files from Stage 3 Pass 9 match exactly.
- All 65 Place YAML frontmatters in merged view parse and use supported types/status/attitude values. All 56 wikilink parent locations resolve to a unique Place; no cycles. Two literal Astodan world-label roots retained, remaining unsupported parents blank.
- All literal wikilinks in the 26 substantive patch members resolve using qualified paths or exact Markdown basename (YAML quote escaping normalized; no dynamic Dataview evaluation). Worldbuilding Continuity Register table pipes escaped, WB001–WB088 unique and sequential. 25 regional Place records dispositioned.
- Existing Place changes confined to approved metadata fields and narrow prose; all existing fenced code blocks unchanged. New Draconian Empire uses current Place template; no geographic position or current leadership assigned. Map body, artwork, Leaflet ID and asset references preserved exactly.
- Review addendum reproduced byte for byte from the separate approved Session 91 integration roadmap ZIP. All other post-cutoff gameplay and source updates excluded.
- Final package CRC, unique member path inventory and member bytes checked. No journals, original source files, artwork, quest/mystery outcomes, organization/character/mechanical notes or schemas modified. No deletions/renames.
- Obsidian live rendering and local Git/import remain owner-side verification, not asserted by static QA.

## Live Review

Check The Grand Eye nesting, City of Rust within The Wastes, New Phyrexia as a direct child of The Grand Eye, Emerald Mines within Emerald Mountains, distinct Draconian Empire and Heralds records, regional status checkpoints and historical alias, and the map under its new alias. Review the restricted continuity register and roadmap addendum. Commit only after the owner confirms rendering and the expected changes.
