# Sands of Desolation - Phase 3 Reconstruction Status

> **Reconstruction progress tracker.** This lists **reviewed historical checkpoints**, not the latest live session (currently normalized 90, legacy 94). The Git commit/merge states must be updated only after those actions are confirmed locally.

| Batch | Sessions included | Review state | Evidence and handoff |
|---|---|---|---|
| 0 - Foundations | Session 0 and pre-campaign setup | Reviewed | [[Reconstruction/Sands of Desolation/Batch Records/Batch 00 - Reconstruction Record#Source 01|Batch 0 Review]] |
| 1 - First adventures | Sessions 1, 2, 2.5, 3 | **Reviewed; ready for SOD-Migration commit** | [[Reconstruction/Sands of Desolation/Batch Records/Batch 01 - Reconstruction Record#Source 02|Batch 1 Final Closeout]] |
| 2 - Towers of Icarus | Sessions 4-6 | **Player reviewed; final QC patch ready for import; commit unverified** | [[Reconstruction/Sands of Desolation/Batch Records/Batch 02 - Reconstruction Record#Source 10|Batch 2 Closeout]] |
| 3 - Early consequences | Sessions 7–9 | Historically reviewed; branch import/commit not reverified here | [[Reconstruction/Sands of Desolation/Phase 2/SOD_Phase_2_Master_Session_Evidence_Crosswalk|Evidence Crosswalk]] (no dedicated Batch 3 closeout found in this folder) |
| 4 - Caldera groundwork | Sessions 10–12 | Reviewed; import/commit not reverified here | [[Reconstruction/Sands of Desolation/Batch Records/Batch 04 - Reconstruction Record#Source 05|Batch 4 Worldbuilding Review]] |
| 5 - Next encounters | Sessions 13–15 | Reviewed; import/commit not reverified here | [[Reconstruction/Sands of Desolation/Batch Records/Batch 05 - Reconstruction Record#Source 06|Batch 5 Worldbuilding Review]] |
| 6 - Gaps and revelations | Sessions 15.5–18 | Reviewed (Session 18 evidence remains sparse); import/commit not reverified here | [[Reconstruction/Sands of Desolation/Batch Records/Batch 06 - Reconstruction Record#Source 07|Batch 6 Review]] |
| 7 - Toward the Caldera | Sessions 19–21 | Reviewed; import/commit not reverified here | [[Reconstruction/Sands of Desolation/Batch Records/Batch 07 - Reconstruction Record#Source 08|Batch 7 Review]] |
| 8 - The Caldera | Sessions 22–24 | **Player-reviewed; final static audit passed; last import/commit not yet confirmed** | [[Reconstruction/Sands of Desolation/Batch Records/Batch 08 - Reconstruction Record#Source 13|Batch 8 Closeout]] |

| 9 - The Sovereign & Mausoleum | Sessions 25–28 | **Player-reviewed; final static audit passed; final import/commit not yet confirmed** | [[Reconstruction/Sands of Desolation/Batch Records/Batch 09 - Reconstruction Record#Source 13|Batch 9 Closeout]] |

| 10 - Infinite Mausoleum | Sessions 29–32 (legacy 29, 30, 32, 33) | **Player-reviewed; final scoped static QA passed after corrective overlay; final import/commit pending** | [[Reconstruction/Sands of Desolation/Batch Records/Batch 10 - Reconstruction Record#Source 09|Batch 10 Closeout]] · [[Reconstruction/Sands of Desolation/Batch Records/Batch 10 - Reconstruction Record#Source 06|Clarification ledger]] |

| 11 - Mausoleum conclusion & Sirvana | Sessions 33–36 (legacy 35, 37, 39, 40) | **Player-reviewed; final scoped static QA passed after corrective overlay; import/commit pending** | [[Reconstruction/Sands of Desolation/Batch Records/Batch 11 - Reconstruction Record#Source 09|Batch 11 Closeout]] · [[Reconstruction/Sands of Desolation/Batch Records/Batch 11 - Reconstruction Record#Source 05|Clarification ledger]] |

| 12 - Sirvana unrest & reunification | Sessions 37–42 (39 and 41 gaps; rescue moved to 43) | **Supplemental player-reviewed; scoped static audit passed December 5; final documentation import, commit and sync pending; Zach follow-ups non-blocking** | [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 09|Supplemental closeout]] |

| 13 - Helm summit & Arthur’s death | Sessions 43–46 | **Player/DM reviewed; supplemental integration and scoped static QA passed; actual final export verified; live rendering/commit/sync unverified** | [[Reconstruction/Sands of Desolation/Batch Records/Batch 13 - Reconstruction Record#Source 11|Batch 13 closeout]] |

| 14 - Helm aftermath & Draconia | Sessions 47–49 | **Player/DM reviewed; actual final export verified; scoped static QA passed after closeout corrections; closeout import/commit/sync pending** | [[Reconstruction/Sands of Desolation/Batch Records/Batch 14 - Reconstruction Record#Source 08|Batch 14 closeout]] · [[Reconstruction/Sands of Desolation/Batch Records/Batch 14 - Reconstruction Record#Source 07|Final audit]] |

## Supplemental historical clarifications — Batches 0–9 (November 2026)

DM Wiley's and player Emily's spoiler-limited retrospective clarifications for Sessions 0–28 have been collected in [[SOD_Phase3_Historical_DM_Clarifications_Nov2026|Historical DM Clarifications]]. The associated patch updates affected journals, character biographies, worldbuilding and mysteries, while marking tentative memories and direct-source conflicts. **Session 18 remains unreconstructed**; Wiley's Warrick recollection likely concerns Session 19. **Patch import and Git commit are not verified here**. This is a supplemental pass and does not change the review state of Batches 0–9; Batch 10 is tracked separately above.

## Historical workflow note: Batch 3 (Sessions 7–9)

1. Start from the **latest committed `SOD-Migration` branch**, not the original pre-migration journal ZIP.
2. Use the Phase 2 crosswalk to identify the evidence for Sessions 7-9, then review TXT/SRT against the journals, original sources, and Session 6 provenance; do not assume recording ordinals equal session numbers.
3. Keep chronological distinctions between what happened, what was known at the time, DM recap statements, original paper notes, and later player recollection.
4. Use path-qualified wikilinks with readable aliases, and link relevant creatures, items, spells, People, Places, quests, and mysteries.
5. Treat currently `Undiscovered` future quests as hidden until their discovery sessions. Maintain accurate worldbuilding frontmatter at each checkpoint.
6. End the next batch with a source/decision closeout like [[Reconstruction/Sands of Desolation/Batch Records/Batch 02 - Reconstruction Record#Source 10|Batch 2's closeout]], not only an initial import review. Preserve PDFs, photographs and ledgers unchanged.
7. If Dataview looks inconsistent with correct source metadata, **restart Obsidian first**; then inspect queries or cached metadata only if necessary.

## Permanent evidence policy

Keep Phase 2 ledgers and the master crosswalk, original Google Docs PDF, Zach photographs, and the per-session collapsible OOC reconstruction provenance as historical evidence. Retain the permanent TXT/SRT archive under `Reconstruction/Sands of Desolation/Sources/Session Transcripts/`, grouped by campaign and original recording batches, in Production and SOD-Migration only. Intermediate ZIPs, scripts and troubleshooting pages are optional operational artifacts, not replacements for sources.

**World names:** Astodan = world; Astofen = elven kingdom; The Grand Eye = continent.

**Folder relocation:** The current Sands of Desolation reconstruction root is `Reconstruction/Sands of Desolation/`. Archived import manifests and instructions may retain their original pre-relocation paths; treat them as historical records, not current import destinations.

## Batch 22 chronology reconciliation — December 12, 2026

The June 12 and June 25, 2026 sessions were recovered from contemporaneous player messages; Mason accepts the June 12 session's existence after reviewing Discord. No original legacy numbers assigned to these two sessions. The following dated mapping supersedes provisional normalized labels for this range, not original source labels. Original transcripts, original journal snapshots, and historical review filenames/content remain as recorded. Prior Batch 22 reviews use their then-current normalized numbers (72, 73, 74, 75); resolve by date/title or this mapping. Existing live journal filenames are deliberately unchanged, including numeric legacy filenames, to preserve evidence links. Future unnamed sessions may be titled when reconstructed. No future narrative has been reviewed in this pass.

| Canonical | Legacy/source label | Date | Journal | Evidence / state |
|---:|---:|---|---|---|
| 72 | 78 | 05-22-2026 | [[Campaigns/Sands of Desolation/Session Journal/Here comes Trouble, and make it Double|Here comes Trouble, and make it Double]] | A35; approved |
| 73 | — | 06-12-2026 | [[Campaigns/Sands of Desolation/Session Journal/Shadows of Discord|Shadows of Discord]] | Emily Q2 June 12; recovered |
| 74 | — | 06-25-2026 | [[Campaigns/Sands of Desolation/Session Journal/Two Against the Night|Two Against the Night]] | Emily Q2 June 25 + A36 recap; approved |
| 75 | 79 | 07-03-2026 | [[Campaigns/Sands of Desolation/Session Journal/Back from the Break!|Back from the Break!]] | A36; approved |
| 76 | 80 | 07-09-2026 | [[Campaigns/Sands of Desolation/Session Journal/Skull and Bones|Skull and Bones]] | A37–38; approved partial |
| 77 | 81 | 07-17-2026 | [[Campaigns/Sands of Desolation/Session Journal/A Change of Feathers|A Change of Feathers]] | Emily Q3 July 17 + A39 recap; partial, approved in B23 |
| 78 | 82 | 07-24-2026 | [[Campaigns/Sands of Desolation/Session Journal/Quicky Licky Thornwicky|Quicky Licky Thornwicky]] | A39–40; approved in B23 |
| 79 | 83 | 07-31-2026 | [[Campaigns/Sands of Desolation/Session Journal/Old Friends, New Allies|Old Friends, New Allies]] | A41; approved in B23 |
| 80 | 84 | 08-14-2026 | [[Campaigns/Sands of Desolation/Session Journal/All's Well That Ends Well|All's Well That Ends Well]] | A42 |
| 80.5 | — | 08-15-2026 | [[Campaigns/Sands of Desolation/Session Journal/A Voice in the Void|A Voice in the Void]] | Emily Q3 private written account |
| 81 | 85 | 08-21-2026 | [[Campaigns/Sands of Desolation/Session Journal/Penny in the Air...|Penny in the Air...]] | A43 |
| 82 | 86 | 08-28-2026 | [[Campaigns/Sands of Desolation/Session Journal/The Penny Drops|The Penny Drops]] | A44 |
| 83 | 87 | 09-04-2026 | [[Campaigns/Sands of Desolation/Session Journal/Daniel's Last Session|Daniel's Last Session]] | A45–46 |
| 84 | 88 | 09-11-2026 | [[Campaigns/Sands of Desolation/Session Journal/Anyone and Everyone|Anyone and Everyone]] | A47 |
| 85 | 89 | 09-18-2026 | [[Campaigns/Sands of Desolation/Session Journal/The Scales Tip|The Scales Tip]] | A48–49 |
| 86 | 90 | 09-25-2026 | [[Campaigns/Sands of Desolation/Session Journal/Part of the Ship, Part of the Crew|Part of the Ship, Part of the Crew]] | A50 |
| 87 | 91 | 11-14-2026 | [[Campaigns/Sands of Desolation/Session Journal/Dying for Pie|Dying for Pie]] | Later backlog |
| 88 | 92 | 11-20-2026 | [[Campaigns/Sands of Desolation/Session Journal/Mother's Wrath|Mother's Wrath]] | Original archive endpoint (legacy 92) |
| 89 | 93 | 12-04-2026 | [[Campaigns/Sands of Desolation/Session Journal/Krack a Lackin|Krack a Lackin]] | Reviewed; Batch 27 final export verified |
| 90 | 94 | 12-11-2026 | [[Campaigns/Sands of Desolation/Session Journal/Experimental Gloryholes|Experimental Gloryholes]] | Reviewed; Batch 27 final export verified |

Original archive target: 88 main sessions (legacy 92). Current inventory: 90 main sessions (legacy 94), plus four fractional journals and Session 0. Batch 22 covers 72–76, including the two recovered sessions; 76/90 (84.4%) through the drafted/previously reviewed historical checkpoint, 14 main sessions remaining. Original archive milestone: 76/88 (86.4%), 12 remaining. Batch 22 is not closed; import, recovered journal approval and final QA remain pending.


## Batch 22 final closeout — December 12, 2026

| Batch | Sessions | Review state | Evidence |
|---|---|---|---|
| 22 | 72–76 | Player/DM reviewed; actual final export verified; static closeout audit passed with minor reference correction | [[Reconstruction/Sands of Desolation/Batch Records/Batch 22 - Reconstruction Record#Final audit and closeout|Batch 22 closeout]] |

Current checkpoint: 76/90 (84.4%), original milestone 76/88 (86.4%). 22/27 planned batches complete. Batch 23 covers 77–79 provisionally. Closeout patch import, Git commit and branch synchronization are not verified. Earlier status statements above remain historical snapshots.


## Batch 23 final closeout — December 13, 2026

Final export reviewed through Session 79 (July 31). 79/90 main sessions (87.8%); 11 remaining. Original archive milestone 79/88 (89.8%); 9 remaining. 23/27 planned batches complete (85.2%); four remaining, subject to additional sessions and evidence. Next Batch 24: Sessions 80–82 (A42–44); assess Emily’s August 15 private Arthur mini-session for fractional-journal treatment without increasing the main-session denominator prematurely. Deferred Evidence resolutions: 29. S77 remains partial. See [[Reconstruction/Sands of Desolation/Batch Records/Batch 23 - Reconstruction Record#Final audit and closeout|Batch 23 closeout]]. Earlier snapshots retain their historical status. Closeout overlay import and Git synchronization unverified.

| Batch | Sessions | Review state | Evidence and handoff |
|---|---|---|---|
| 23 | 77–79 | Player reviewed; actual final export verified; static closeout overlay prepared | [[Reconstruction/Sands of Desolation/Batch Records/Batch 23 - Reconstruction Record#Final audit and closeout|Batch 23 closeout]] |


## Batch 24 final closeout — December 13, 2026

Final export reviewed through Session 82 (August 28). **82/90 main sessions (91.1%)**, eight remaining; original archive milestone 82/88 (93.2%), six remaining; 24/27 planned batches complete (88.9%), three remaining. S80.5 is an additional private mini-session, excluded from main counts. Deferred Evidence register: 31. Next Batch 25: S83–85 (legacy 87–89, A45–49). Earlier planning snapshots are historical. See [[Reconstruction/Sands of Desolation/Batch Records/Batch 24 - Reconstruction Record#Final audit and closeout|Batch 24 closeout]]. Closeout overlay import, live rendering and local Git synchronization remain unverified.

| Batch | Sessions | Review state | Evidence and handoff |
|---|---|---|---|
| 24 | 80–82 + 80.5 | Player reviewed; final export verified; closeout overlay prepared | [[Reconstruction/Sands of Desolation/Batch Records/Batch 24 - Reconstruction Record#Final audit and closeout|Batch 24 closeout]] |

## Batch 25 final closeout — December 14, 2026

Final export reviewed through Session 85 (September 18). **85/90 main sessions (94.4%)**, five remaining; original archive milestone 85/88 (96.6%), three remaining; 25/27 planned batches complete (92.6%), two remaining. Deferred Evidence register: 33. Next Batch 26: S86–88 (legacy 90–92); review Emily’s September–November trio flashback chronologically, starting with September 27, without backdating revelations. Batch 27 provisionally covers S89–90 (legacy 93–94). Preserve existing Deferred Evidence workflow through the last reconstructed session; decide audit sequencing together afterward. See [[Reconstruction/Sands of Desolation/Batch Records/Batch 25 - Reconstruction Record#Final audit and closeout|Batch 25 closeout]]. Earlier snapshots remain historical. Closeout overlay import, live rendering and local Git synchronization unverified.

| Batch | Sessions | Review state | Evidence and handoff |
|---|---|---|---|
| 25 | 83–85 | Player reviewed; actual final export verified; static closeout overlay prepared | [[Reconstruction/Sands of Desolation/Batch Records/Batch 25 - Reconstruction Record#Final audit and closeout|Batch 25 closeout]] |

## Batch 26 final closeout — December 14, 2026

Final export reviewed through Session 88 (November 20). **88/90 main sessions (97.8%)**, two remaining; original archive milestone **88/88 (100%)**; 26/27 planned batches complete (96.3%), one remaining. S86.5 is an additional private mini-session (September 27 report date, play date unverified), excluded from main counts. Deferred Evidence register: 34. Next Batch 27: S89–90 (legacy 93–94), December 4 and 11, plus Emily’s December 3 evidence in chronological order. Pending supplemental responses and recording gaps are nonblocking. Retain the two-relevant-batch workflow through B27; decide campaign-wide audit sequencing together afterward. See [[Reconstruction/Sands of Desolation/Batch Records/Batch 26 - Reconstruction Record#Final audit and closeout|Batch 26 closeout]]. Earlier snapshots remain historical. Closeout overlay import, live rendering and local Git synchronization unverified.

| Batch | Sessions | Review state | Evidence and handoff |
|---|---|---|---|
| 26 | 86–88 + 86.5 | Player reviewed; actual final export verified; static closeout overlay prepared | [[Reconstruction/Sands of Desolation/Batch Records/Batch 26 - Reconstruction Record#Final audit and closeout|Batch 26 closeout]] |

## Batch 27 final closeout — December 14, 2026

Final export reviewed through Session 90 (December 11). **90/90 main sessions (100%)**, zero remaining; original archive milestone **88/88 (100%)**; **27/27 planned batches (100%)**, zero remaining. Session 0 and six fractional journals are excluded from main-session counts. Deferred Evidence register: 36 (34 prior + 2). Pending supplemental responses and documented evidence gaps remain nonblocking. The historical catch-up is complete at the December 11 checkpoint; campaign-wide review, source reconciliation and transition to live-session documentation remain separate, not begun here. Existing evidence clocks and knowledge restrictions remain in force. See [[Reconstruction/Sands of Desolation/Batch Records/Batch 27 - Reconstruction Record#Final audit and closeout|Batch 27 closeout]]. Earlier dated snapshots remain historical. Final closeout overlay import and local Git synchronization remain unverified.

| Batch | Sessions | Review state | Evidence and handoff |
|---|---|---|---|
| 27 | 89–90 | Player reviewed; actual final export verified; static closeout overlay prepared | [[Reconstruction/Sands of Desolation/Batch Records/Batch 27 - Reconstruction Record#Final audit and closeout|Batch 27 closeout]] |


## Historical Deferred Evidence retirement — Grand Campaign Review Stage 8 (December 20, 2026)

Stage 8 Pass 3 substantive closeout owner-approved, final owner Live Review/local import/Git pending. 90/90 historical main checkpoints (with documented source gaps) and 27/27 reconstruction batches remain completed as previously recorded. Final Stage 8 accounting: 37/37 inherited tracking IDs dispositioned, 44 cumulative retrospective answers. The historical Deferred Evidence category/counters are retired for this campaign's normal live-session work, not erased. Earlier historical batch status and counters remain historical records. See [[Deferred Evidence Ledger]], [[Supplemental and Deferred Evidence Disposition Register]], [[Stage 8 - Pass 3 Review]] and [[Live Session Integration - Roadmap Addendum]]. Post-cutoff live integration and graduation remain separately scheduled. No source, journal, aggregate reconstruction denominator or primary record changed.
