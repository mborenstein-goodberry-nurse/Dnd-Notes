# Live Session Integration — Pass 2: Change Classification and Reconciliation Planning

**Date:** December 20, 2026. All ten decisions owner-approved. Stage 8 final acceptance and local import/commit explicitly confirmed by Mason.

> [!warning] Restricted reconstruction material
> Preserve private evidence, raw source provenance, and historical cutoff S90 (legacy 94). Do not export as a player-facing packet.

## Verified intake

| Input | Git checkpoint | Files (visible export) |
| --- | --- | ---: |
| Production Reconciliation Initial | 6f7de7f | 2737 |
| Migration Reconciliation Initial | 4d85398 | 2849 |
| Common Ancestor | f5dab5dc79489e56becb6b90e1515b5acc8cab5e | 2853 total including 146 hidden configuration files |

Owner-provided Git worktree and status output shows both worktrees clean and one common ancestor. The ZIP archive's comment contains that exact common commit. All three archives passed integrity tests. Current branch archives intentionally omit hidden configuration files; 146 ancestor config paths excluded, no configuration contents compared. Owner provided hidden path change status: both branches modify .obsidian/app.json, Production modifies plugin history and adds two workspace files; SOD-Migration modifies graph settings and deletes two workspace files. No .gitignore changes. Keep configuration untouched; protect Production settings explicitly during graduation. Local ancestry owner-evidenced, no local Git action taken.

| Comparison category (line-ending-normalized, visible paths) | Count |
| --- | ---: |
| Unchanged | 2253 |
| Migration-only | 521 (377 modifications, 143 additions, 1 intentional deletion) |
| Production-only | 36 (6 modifications, 30 additions) |
| Independently overlapping | 70 (24 text-merge clean; 46 textual conflicts) |
| Total unique visible paths | 2880 |

Textual merge success is not semantic validation. Source archives preserved. No blanket selection of one branch.

## Approved decisions

1. Preserve independent additions/edits from both branches; preserve approved removal of empty Duskhaven; do not transfer .obsidian or .gitignore.
2. Grand Review register cutoff S90; separately dated post-cutoff recovered historical evidence and subsequent S91 gameplay integrated into current primary notes now.
3. Xerac original, resurrected younger incarnation, and S91 false lich are distinct observed/reported manifestations, no proven new independently surviving third Xerac. No broad quest completion or known army whereabouts.
4. Integrate detailed reviewed Diane and Weary builds and dated S91 resources/closing conditions. WIS +2 is confirmed; December 19 display WIS 16 not automatically increased again. Unrevealed surge results not decoded.
5. Integrate DAL-01–04, current equipment and S91 inventory; preserve uncertainty over axe custody and crystal relationships; no new retrospective count.
6. Retain private lore and divine distinctions, corrected two-soul account, reported Dwarven Forge control, disputed Equalizer War duration and later attributed revelations. No invented future event or Chosen succession.
7. Integrate all ten previously approved S91 groups, including watchers Unknown/Hostile and healing siphon, Grayson's direct service (not Chosen), Leshy injury, Krieg Abyss, distinct Gork soul/body, regional/planar evidence.
8. Retain 32 Quest and 80 Mystery inventory; seven S91 quests Active; retain Partially Answered necropolis experiments; advance direct S91 mystery anchors for Watchers, Experiments, Xerac's Iterations and Emptying Necropolis; retain S90 Death Gems and S82 Havoc as comparative/OOC-only developments.
9. Add campaign-wide Invisibility - Nonoffensive Spellcasting house rule; DM adjudicates nonoffensive boundary.
10. Migration-first staged patches and owner Live Review; Pass 3A characters/equipment/mechanics, 3B worldbuilding/history/divine, 3C journals/quests/mysteries/theories & independent changes, 4 validation. Preserve later transcript renumbering, Stage 9 audit, Stage 10 promotion/parity and retirement.

Owner clarified that all new approved revelations are integrated now. No repeat substantive review after graduation; reassess only residual outstanding factual questions against integrated Production.

## Change queue

All counts exclude hidden configuration and normalize CRLF/LF only for text comparison. The complete overlap list follows; Pass 3A covers the 16 character/equipment overlaps and transfers 20 independent SOD additions. Remaining steps still require semantic resolution; independent changes are not conflicts. See [[Live Session Integration - Pass 3A Review]].

| Overlapping path | Initial integration allocation |
| --- | --- |
| Campaigns/Sands of Desolation/Diane - Character Reference.md | 3A — accepted and validated |
| Campaigns/Sands of Desolation/Mysteries/Gideon and the Sovereign's Alliance.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Mysteries/Gork’s Soul.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Mysteries/The Emptying Necropolis.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Mysteries/The Fox's Token.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Mysteries/The Necropolis Death Gems.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Mysteries/The Necropolis Experiments.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Mysteries/The Necrotic Spires.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Mysteries/The Rebuilding of the God of the Deep.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Mysteries/The Receding Seas of Astofen.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Mysteries/The Regenerative Material of the Necropolis.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Mysteries/The Watchers and the Four Tombs.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Mysteries/What Became of Havoc.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Mysteries/Xerac's Iterations.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Other/Arrows of Undead Slaying.md | 3A — accepted and validated |
| Campaigns/Sands of Desolation/Other/Lunitari's Opal Pendant.md | 3A — accepted and validated |
| Campaigns/Sands of Desolation/Other/The Fox's Cursed Coins.md | 3A — accepted and validated |
| Campaigns/Sands of Desolation/Player Knowledge & Theories/The Five Creators - Retrospective Working Notes.md | 3B — accepted and validated |
| Campaigns/Sands of Desolation/Player Knowledge & Theories/Trio Origin Theory.md | 3B — accepted and validated |
| Campaigns/Sands of Desolation/Quest Board/Defeat the Hell Pit.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Quest Board/Defeat the Necropolis.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Quest Board/Find and Return Arthur.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Quest Board/Free the Souls in Phoebe’s Gems.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Quest Board/Oppose the Undead in the Material Plane.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Quest Board/Restore Gork.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Quest Board/Sever the Planar Connection.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Session Journal/Krack a Lackin.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/Session Journal/Skull and Bones.md | 3C — accepted and validated |
| Campaigns/Sands of Desolation/The Party/Diane.md | 3A — accepted and validated |
| Campaigns/Sands of Desolation/The Party/Grayson.md | 3A — accepted and validated |
| Campaigns/Sands of Desolation/The Party/Hisirdoux.md | 3A — accepted and validated |
| Campaigns/Sands of Desolation/The Party/Krieg.md | 3A — accepted and validated |
| Campaigns/Sands of Desolation/The Party/Phoebe.md | 3A — accepted and validated |
| Campaigns/Sands of Desolation/The Party/Qhira.md | 3A — accepted and validated |
| Campaigns/Sands of Desolation/The Party/Shared Body.md | 3A — accepted and validated |
| Campaigns/Sands of Desolation/The Party/Veldrin.md | 3A — accepted and validated |
| Campaigns/Sands of Desolation/The Party/Weary.md | 3A — accepted and validated |
| Campaigns/Sands of Desolation/Weary - Character Reference.md | 3A — accepted and validated |
| Worlds/Astodan/History/Equalizer War.md | 3B — accepted and validated |
| Worlds/Astodan/Organizations/Arcana Unleashed.md | 3B — accepted and validated |
| Worlds/Astodan/People/Alathrax.md | 3B — accepted and validated |
| Worlds/Astodan/People/Anyone.md | 3B — accepted and validated |
| Worlds/Astodan/People/Boofie.md | 3A — accepted and validated |
| Worlds/Astodan/People/Drax.md | 3B — accepted and validated |
| Worlds/Astodan/People/Dread.md | 3B — accepted and validated |
| Worlds/Astodan/People/Everyone.md | 3B — accepted and validated |
| Worlds/Astodan/People/God of the Deep.md | 3B — accepted and validated |
| Worlds/Astodan/People/Gork.md | 3B — accepted and validated |
| Worlds/Astodan/People/Graves Hellborne.md | 3B — accepted and validated |
| Worlds/Astodan/People/Guile.md | 3B — accepted and validated |
| Worlds/Astodan/People/Havoc.md | 3B — accepted and validated |
| Worlds/Astodan/People/Hostility.md | 3B — accepted and validated |
| Worlds/Astodan/People/Leshy.md | 3A — accepted and validated |
| Worlds/Astodan/People/Narci.md | 3B — accepted and validated |
| Worlds/Astodan/People/Purity.md | 3B — accepted and validated |
| Worlds/Astodan/People/Skeletor.md | 3B — accepted and validated |
| Worlds/Astodan/People/Thrax.md | 3B — accepted and validated |
| Worlds/Astodan/People/Vigor.md | 3B — accepted and validated |
| Worlds/Astodan/People/Warrick.md | 3B — accepted and validated |
| Worlds/Astodan/People/Xerac.md | 3B — accepted and validated |
| Worlds/Astodan/Places/Astofen.md | 3B — accepted and validated |
| Worlds/Astodan/Places/City of Rust.md | 3B — accepted and validated |
| Worlds/Astodan/Places/Dwarven Forge.md | 3B — accepted and validated |
| Worlds/Astodan/Places/Hallowed Bastion.md | 3B — accepted and validated |
| Worlds/Astodan/Places/Luciferian Caldera.md | 3B — accepted and validated |
| Worlds/Astodan/Places/New Phyrexia.md | 3B — accepted and validated |
| Worlds/Astodan/Places/Tangambalanga.md | 3B — accepted and validated |
| Worlds/Astodan/Places/The Wastes.md | 3B — accepted and validated |
| Worlds/Astodan/Places/Tower of Icarus.md | 3B — accepted and validated |
| Worlds/Astodan/Places/Weary's Keep.md | 3B — accepted and validated |

### Independent Production change queue

| Path | Allocation |
| --- | --- |
| Campaigns/Bullets and Broncos/Session Journal/Session 98.md | 3C — exact transfer validated |
| Campaigns/Bullets and Broncos/Session Journal/Session 99.md | 3C — exact transfer validated |
| Campaigns/Sands of Desolation/Other/Necropolis Elemental Crystal Fragment.md | 3A — exact addition |
| Campaigns/Sands of Desolation/Player Knowledge & Theories/The Missing Army Theory.md | 3A — exact addition |
| Campaigns/Sands of Desolation/Session Journal/Lich, Please.md | 3A — exact addition |
| Campaigns/Sands of Desolation/Session Journal/Thornwick Fingered Gideon... TO DEATH!!!.md | 3C — exact transfer validated |
| Reconstruction/Bullets and Broncos/Transcripts/2026-11-27 22-34-38 (transcribed on 04-Dec-2026 11-20-16).txt | 3C — exact transfer validated |
| Reconstruction/Bullets and Broncos/Transcripts/2026-11-27 22-35-03 (transcribed on 27-Nov-2026 23-19-11).srt | 3C — exact transfer validated |
| Reconstruction/Bullets and Broncos/Transcripts/2026-11-27 22-35-03 (transcribed on 27-Nov-2026 23-19-11).txt | 3C — exact transfer validated |
| Reconstruction/Bullets and Broncos/Transcripts/2026-11-27 23-05-18 (transcribed on 27-Nov-2026 23-39-48).srt | 3C — exact transfer validated |
| Reconstruction/Bullets and Broncos/Transcripts/2026-11-27 23-05-18 (transcribed on 27-Nov-2026 23-39-48).txt | 3C — exact transfer validated |
| Reconstruction/Bullets and Broncos/Transcripts/Session 99 2026-12-19 (transcribed on 20-Dec-2026 02-42-35).srt | 3C — exact transfer validated |
| Reconstruction/Bullets and Broncos/Transcripts/Session 99 2026-12-19 (transcribed on 20-Dec-2026 02-42-35).txt | 3C — exact transfer validated |
| Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record.md | 3A — exact addition |
| Reconstruction/Sands of Desolation/Phase 3/check_sod_session_dashboard.py | 3C — exact transfer validated |
| Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-15 - Production Supplemental Update.md | 3A — exact addition |
| Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-16 - Production Supplemental Update.md | 3A — exact addition |
| Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/Emily and Mason Theorize 2026-12-16 (transcribed on 17-Dec-2026 00-30-54).srt | 3A — exact addition |
| Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/Emily and Mason Theorize 2026-12-16 (transcribed on 17-Dec-2026 00-30-54).txt | 3A — exact addition |
| Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/Emily's Hints 2025 Q4.txt | 3A — exact addition |
| Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/Emily's Hints 2026 Q1.txt | 3A — exact addition |
| Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/Session 91 Emily's Input.txt | 3A — exact addition |
| Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/The Demon Royale.jpg | 3A — exact addition |
| Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/Wiley and Emily lore clarifications 2026-12-15 (transcribed on 16-Dec-2026 00-17-04).srt | 3A — exact addition |
| Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/Wiley and Emily lore clarifications 2026-12-15 (transcribed on 16-Dec-2026 00-17-04).txt | 3A — exact addition |
| Reconstruction/Sands of Desolation/Sources/Session Transcripts/Session 91 Onwards/Session 91 (transcribed on 19-Dec-2026 04-19-16).srt | 3A — exact addition |
| Reconstruction/Sands of Desolation/Sources/Session Transcripts/Session 91 Onwards/Session 91 (transcribed on 19-Dec-2026 04-19-16).txt | 3A — exact addition |
| Reconstruction/Sands of Desolation/Sources/Session Transcripts/Session 91 Onwards/Session 91 Supplemental (transcribed on 19-Dec-2026 01-03-21).srt | 3A — exact addition |
| Reconstruction/Sands of Desolation/Sources/Session Transcripts/Session 91 Onwards/Session 91 Supplemental (transcribed on 19-Dec-2026 01-03-21).txt | 3A — exact addition |
| Tharaxion Stormcrest Character Sheet.pdf | 3C — exact transfer validated |
| Tharaxion Stormcrest Roll20 Reference.md | 3C — exact transfer validated |
| The Wanderer's Guide to the Multiverse/Classes/Cleric/Cleric.md | 3C — exact transfer validated |
| The Wanderer's Guide to the Multiverse/Spells/Feeblemind.md | 3C — exact transfer validated |
| Worlds/Astodan/Places/The Demon Royale.md | 3A — exact addition |
| z_Assets/Session 91 Starting Battle Map.png | 3A — exact addition |
| z_Templates/1. Story World Templates/Notes/Session Journal.md | 3C — exact transfer validated |

Migration-only changes preserved by using Migration as the integration base. Duskhaven remains absent; no deletion needed for this overlay. No original archive, Git worktree, or live vault changed directly.

## Pass 3B checkpoint

Pass 3A: Mason approved all spot checks and reported importing the overlay into SOD-Migration. Local commit not explicitly confirmed at this checkpoint. Pass 3B reconciles the 32 allocated worldbuilding/history/divine overlaps; 48/70 overlaps prepared or accepted cumulatively, 22 pending. The 20/36 independent Production changes already carried forward in 3A remain intact; 16 pending for 3C. See [[Live Session Integration - Pass 3B Review]].

## Pass 3C checkpoint

Mason approved 3B and reports everything added to SOD-Migration. 3C reconciles the last 22 overlaps and preserves all 16 remaining independent Production changes exactly. Cumulative 70/70 overlaps reconciled in overlays; 36/36 independent Production changes carried forward (20 in 3A). All independent Migration changes retained, including intentional Duskhaven deletion; targeted later evidence updates documented in 3A. Pending 3C Live Review/import/commit and Pass 4 verification against actual worktrees. Not a Git merge or independent verification of commits. [[Live Session Integration - Pass 3C Review]].

## Pass 4 final disposition

Mason approved and committed 3C; local read-only verification passed on December 20, 2026. 70/70 overlaps, 36/36 independent Production changes, and 521/521 independent Migration changes accounted for. The verified visible trees are Production 2,737 files at intake 6f7de7f and integrated SOD-Migration 2,887 files at fe014db. All missing/extra/different/unexpected mode counts zero; original common ancestor and tracked configuration unchanged; both worktrees clean. Live Session Integration complete at this checkpoint, not promoted. See [[Live Session Integration - Pass 4 Validation Record]].
