# Stage 4 — Pass 1 Live Review fix manifest

> [!warning] Restricted review workspace
> Apply to SOD-Migration over Grand_Review_Stage_4_Pass_1_Overlay.zip. Retain historical cutoff S90. No Production changes.

**Archive:** Grand_Review_Stage_4_Pass_1_Live_Review_Fix.zip  
**Contents:** 30 Markdown files (29 replacements, one new manifest). All 25 regional Place notes, one Place template, three review records and this manifest. Apply relative to vault root; compare hashes if subsequent local changes exist.

| Path | Operation | Before SHA-256 (12) | After SHA-256 (12) |
| --- | --- | --- | --- |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md | Replace | 33ec191fd29b | 8e3d3e91eb90 |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md | Replace | 66f9e494921e | e73d0af8f099 |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Worldbuilding Continuity Register.md | Replace | 5c39d8598280 | dd88eca33ff1 |
| Worlds/Astodan/Places/Arbiters of Reason.md | Replace | 8d0d64f6a086 | d1d92412af35 |
| Worlds/Astodan/Places/Astofen.md | Replace | e632f68c8c6e | f6a3a085c7e6 |
| Worlds/Astodan/Places/City of Rust.md | Replace | e1230e0f5342 | 1db3b137d4c5 |
| Worlds/Astodan/Places/Draconian Empire.md | Replace | 4f1bf4284492 | ea1dbe8449ab |
| Worlds/Astodan/Places/Duskhaven.md | Replace | 46e9277e26b5 | 51b9f55d620a |
| Worlds/Astodan/Places/Dwarven Forge.md | Replace | 8b2ab8051f92 | ac514756f621 |
| Worlds/Astodan/Places/Emerald Mines.md | Replace | 990d9bcd9282 | 4fffd16d58af |
| Worlds/Astodan/Places/Emerald Mountains.md | Replace | 697adac3aa51 | cf6d33a3c9d7 |
| Worlds/Astodan/Places/Foo Fighters.md | Replace | b920e37237a5 | 313119009f82 |
| Worlds/Astodan/Places/Gilded Lands.md | Replace | 1e43d2e0be87 | ea309f96b3d9 |
| Worlds/Astodan/Places/Grey Mountains.md | Replace | 1bda8bf68694 | 9adee32ae78c |
| Worlds/Astodan/Places/Griffin Empire.md | Replace | 6cb2c24c4a71 | 4b449194043e |
| Worlds/Astodan/Places/Heralds of Draconia.md | Replace | 5d38145910a5 | 60ad38533f30 |
| Worlds/Astodan/Places/Iron Peninsula.md | Replace | faffabd4b26f | 36c4b3ae60a4 |
| Worlds/Astodan/Places/New Phyrexia.md | Replace | 37ad5e7ac1c8 | de7c116bcca7 |
| Worlds/Astodan/Places/Resurgence.md | Replace | bcdc12999448 | f0e5a992750e |
| Worlds/Astodan/Places/Sirvanna Proper.md | Replace | f447d0834172 | 3afe371318bb |
| Worlds/Astodan/Places/Sirvanna.md | Replace | 74daf367eed3 | 14595b36082c |
| Worlds/Astodan/Places/Sun Home.md | Replace | b1b91fa65178 | d24b3dcca18e |
| Worlds/Astodan/Places/Templars of Fate.md | Replace | ba8795e597ea | 45097879e702 |
| Worlds/Astodan/Places/The Dominion.md | Replace | 711b1ffbf617 | f525797bd961 |
| Worlds/Astodan/Places/The Grand Eye.md | Replace | b8e9b541f1b4 | e56e4318aa1c |
| Worlds/Astodan/Places/The Wastes.md | Replace | 26df7adc0796 | 57e06d8d7cdf |
| Worlds/Astodan/Places/Waveland.md | Replace | 26875b11c492 | f394c287a385 |
| Worlds/Astodan/Places/Woods of Wonder.md | Replace | 59d22b2c4dab | 0173b9ba9280 |
| z_Templates/1. Story World Templates/Things/Place.md | Replace | 2b96a002066d | 1e8ba30098db |
| Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 4 - Pass 1 Live Review Fix Manifest.md | New | — | self-manifest |

## Validation and scope

- Exact NPC alias control added to all 25 reviewed Place infoboxes and the Place creation template. All Place YAML values and alias arrays exactly preserved. No hidden aliases revealed or new schema fields. Remaining records/templates queued pass by pass.
- City of Rust Campaign History & Knowledge section was empty; now contains five qualified historical entries. Source anchors: original world briefing PDF p. 47; Equalizer War historical naming/provenance and Batch 4 decision; Session 27 Leaving the Battlefield; Batch 12 permanent record Source 11, unnumbered expedition, corroborated by Session 37 Duality of Mason; Session 52 Lore Galore; Session 63 We Go Under Mourn. Source 11 is retrospective player recollection with DM confirmation of chronology, not dated gameplay proof of entry. Session 27 planar referent uncertain. Distinct Shadowfell city, no inferred manufacturing site or confirmed Material Plane city visit.
- The City of Rust description and all metadata preserved; no new status checkpoint. All inserted history links resolve to existing source/record paths.
- All non-City regional notes differ only by the Alias infobox line and callout separator. Template differs only by the same addition. 88 continuity IDs preserved.
- Archive CRC, unique paths and member bytes verified; no deletions, renames, journals, source changes, other note types, artwork, quest/mystery changes or Production updates.
- Owner-side rendering and Git verification pending.
