# Sands of Desolation - Phase 3 Reconstruction Status

> **Reconstruction progress tracker.** This lists **reviewed historical checkpoints**, not the campaign's actual current Session 93 position. The Git commit/merge states must be updated only after those actions are confirmed locally.

| Batch | Sessions included | Review state | Evidence and handoff |
|---|---|---|---|
| 0 - Foundations | Session 0 and pre-campaign setup | Reviewed | [[Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch0_Change_Review|Batch 0 Review]] |
| 1 - First adventures | Sessions 1, 2, 2.5, 3 | **Reviewed; ready for SOD-Migration commit** | [[Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch1_Final_Closeout|Batch 1 Final Closeout]] |
| 2 - Towers of Icarus | Sessions 4-6 | **Player reviewed; final QC patch ready for import; commit unverified** | [[Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch2_Final_Closeout|Batch 2 Closeout]] |
| 3 - Early consequences | Sessions 7–9 | Historically reviewed; branch import/commit not reverified here | [[Reconstruction/Sands of Desolation/Phase 2/SOD_Phase_2_Master_Session_Evidence_Crosswalk|Evidence Crosswalk]] (no dedicated Batch 3 closeout found in this folder) |
| 4 - Caldera groundwork | Sessions 10–12 | Reviewed; import/commit not reverified here | [[Reconstruction/Sands of Desolation/Phase 3/SOD_Batch4_Worldbuilding_Pass2_Review|Batch 4 Worldbuilding Review]] |
| 5 - Next encounters | Sessions 13–15 | Reviewed; import/commit not reverified here | [[Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch5_Worldbuilding_Review|Batch 5 Worldbuilding Review]] |
| 6 - Gaps and revelations | Sessions 15.5–18 | Reviewed (Session 18 evidence remains sparse); import/commit not reverified here | [[Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch6_Worldbuilding_Review_and_Manifest|Batch 6 Review]] |
| 7 - Toward the Caldera | Sessions 19–21 | Reviewed; import/commit not reverified here | [[Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch7_Worldbuilding_Review_and_Manifest|Batch 7 Review]] |
| 8 - The Caldera | Sessions 22–24 | **Player-reviewed; final static audit passed; last import/commit not yet confirmed** | [[Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch8_Final_Closeout|Batch 8 Closeout]] |

| 9 - The Sovereign & Mausoleum | Sessions 25–28 | **Player-reviewed; final static audit passed; final import/commit not yet confirmed** | [[SOD_Phase3_Batch9_Final_Closeout|Batch 9 Closeout]] |

| 10 - Infinite Mausoleum | Sessions 29–32 (legacy 29, 30, 32, 33) | **Player-reviewed; final scoped static QA passed after corrective overlay; final import/commit pending** | [[SOD_Phase3_Batch10_Final_Closeout|Batch 10 Closeout]] · [[SOD_Phase3_Batch10_Clarification_Ledger|Clarification ledger]] |

| 11 - Mausoleum conclusion & Sirvana | Sessions 33–36 (legacy 35, 37, 39, 40) | **Player-reviewed; final scoped static QA passed after corrective overlay; import/commit pending** | [[SOD_Phase3_Batch11_Final_Closeout|Batch 11 Closeout]] · [[SOD_Phase3_Batch11_Clarification_Ledger|Clarification ledger]] |

| 12 - Sirvana unrest & reunification | Sessions 37–42 (39 and 41 gaps; rescue moved to 43) | **Supplemental player-reviewed; scoped static audit passed December 5; final documentation import, commit and sync pending; Zach follow-ups non-blocking** | [[Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch12_Supplemental_Closeout|Supplemental closeout]] |

| 13 - Helm summit & Arthur’s death | Sessions 43–46 | **Player/DM reviewed; supplemental integration and scoped static QA passed; actual final export verified; live rendering/commit/sync unverified** | [[SOD_Phase3_Batch13_Final_Closeout|Batch 13 closeout]] |

| 14 - Helm aftermath & Draconia | Sessions 47–49 | **Player/DM reviewed; actual final export verified; scoped static QA passed after closeout corrections; closeout import/commit/sync pending** | [[SOD_Phase3_Batch14_Final_Closeout|Batch 14 closeout]] · [[SOD_Phase3_Batch14_Final_Checks_Audit|Final audit]] |

## Supplemental historical clarifications — Batches 0–9 (November 2026)

DM Wiley's and player Emily's spoiler-limited retrospective clarifications for Sessions 0–28 have been collected in [[SOD_Phase3_Historical_DM_Clarifications_Nov2026|Historical DM Clarifications]]. The associated patch updates affected journals, character biographies, worldbuilding and mysteries, while marking tentative memories and direct-source conflicts. **Session 18 remains unreconstructed**; Wiley's Warrick recollection likely concerns Session 19. **Patch import and Git commit are not verified here**. This is a supplemental pass and does not change the review state of Batches 0–9; Batch 10 is tracked separately above.

## Historical workflow note: Batch 3 (Sessions 7–9)

1. Start from the **latest committed `SOD-Migration` branch**, not the original pre-migration journal ZIP.
2. Use the Phase 2 crosswalk to identify the evidence for Sessions 7-9, then review TXT/SRT against the journals, original sources, and Session 6 provenance; do not assume recording ordinals equal session numbers.
3. Keep chronological distinctions between what happened, what was known at the time, DM recap statements, original paper notes, and later player recollection.
4. Use path-qualified wikilinks with readable aliases, and link relevant creatures, items, spells, People, Places, quests, and mysteries.
5. Treat currently `Undiscovered` future quests as hidden until their discovery sessions. Maintain accurate worldbuilding frontmatter at each checkpoint.
6. End the next batch with a source/decision closeout like [[SOD_Phase3_Batch2_Final_Closeout|Batch 2's closeout]], not only an initial import review. Preserve PDFs, photographs and ledgers unchanged.
7. If Dataview looks inconsistent with correct source metadata, **restart Obsidian first**; then inspect queries or cached metadata only if necessary.

## Permanent evidence policy

Keep Phase 2 ledgers and the master crosswalk, original Google Docs PDF, Zach photographs, and the per-session collapsible OOC reconstruction provenance as historical evidence. Retain the permanent TXT/SRT archive under `Reconstruction/Sands of Desolation/Sources/Session Transcripts/`, grouped by campaign and original recording batches, in Production and SOD-Migration only. Intermediate ZIPs, scripts and troubleshooting pages are optional operational artifacts, not replacements for sources.

**World names:** Astodan = world; Astofen = elven kingdom; The Grand Eye = continent.

**Folder relocation:** The current Sands of Desolation reconstruction root is `Reconstruction/Sands of Desolation/`. Archived import manifests and instructions may retain their original pre-relocation paths; treat them as historical records, not current import destinations.
