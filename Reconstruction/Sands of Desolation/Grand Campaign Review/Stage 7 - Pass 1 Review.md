# Stage 7 — Pass 1: Mystery Inventory & Review Standards

> [!warning] Restricted review workspace
> Keep in excluded Reconstruction; preserve character knowledge, retrospective and restricted evidence boundaries.

**Owner approval:** December 20, 2026; all eleven proposals approved.  
**Historical boundary:** canonical S90 / legacy S94, December 11, 2026.  
**Implementation:** initial inventory, aliases and narrow association corrections; owner Live Review and local Git verification pending.

## Approved decisions

| # | Decision | Disposition | Implementation / later obligation |
| ---: | --- | --- | --- |
| 1 | Mystery inventory and continuity register | Approve | 80 stable M IDs in restricted register; substantive outcomes queued, not yet reviewed. |
| 2 | Mystery status standards | Approve | Preserve Unresolved, Partially Answered, Resolved; theory alone does not support partial answer; central question governs status. |
| 3 | Central questions and remaining uncertainties | Approve | Keep original question, established answers, unresolved portions and distinct related questions; no unnecessary reopening. |
| 4 | Evidence and character knowledge | Approve | Separate established, attributed, inferred, OOC and private evidence; inspect summary and metadata exposure in substantive passes. |
| 5 | Discovery chronology | Approve | First/last meaningful in-world discovery, not incidental references; no invented gameplay date for OOC-only Karnet/Skeletor theory. |
| 6 | Mystery infoboxes and aliases | Approve | Initialize aliases and editable control on all 80 SOD notes; shared Mystery template plus seven existing What Lies Beneath infoboxes deferred to Pass 6. |
| 7 | Associated entities and link consistency | Approve | Deduplicate Rose/Pleasure, retaining canonical Pleasure link; associate Wonder instead of Luz reference in Caldera Obelisk; preserve original evidence. |
| 8 | Mystery Viewer and homepage | Approve | Preserve current queries, full viewer rank then recency and homepage ten open by recency; test in final QA. |
| 9 | Consolidation and new mysteries | Approve | Preserve meaningful distinct questions; no incidental proliferation or forced closure; approval for merges, deletions, additions or substantive status changes. |
| 10 | Historical cutoff | Approve | S90 freeze, S49.5 exclusion and eligible approved historical clarifications; S91+ live integration after Stage 8. |
| 11 | Stage 7 pass boundaries | Approve | 17 resolved / 20 personal / 21 worldbuilding / 22 interconnected; all-record QA in Pass 6; split dense later passes if needed. |

## Applied initial corrections

- Exactly 80 existing SOD Mystery notes initialized with empty aliases and one editable aliases control. No new status/property taxonomy or new mystery notes; no title or file changes.
- Identity of the Rose-Masked Woman: remove duplicate association via Rose display alias, retain Pleasure and private discovery history. What Did the Caldera Obelisk Do: replace Luz historical Reference association in people with canonical Wonder; no change to Luz note or historical prose.
- All 80 status/summary/firstSeen/lastSeen fields and all remaining metadata unchanged. Bodies are byte-identical apart from aliases control insertion. No discovery anchors added, no new gameplay or retrospective narrative edits.
- [[Mystery Continuity Register]] created with stable IDs, intake summaries/anchors/status, quest dependencies, preliminary knowledge cues and pass allocation. [[Review Standards and Scope]], [[Master Review Register]], and [[Grand Campaign Review - Progress Report]] updated without revisiting closed stages.
- No modifications to the Mystery Viewer, campaign homepage, shared templates, other campaigns, quests, character, worldbuilding or item records, sources or journals. Shared template/other-campaign display parity and final query testing deferred to Pass 6.

## Static verification

- 80 Mystery records, 34 Unresolved / 29 Partially Answered / 17 Resolved, each valid YAML, single aliases control and exactly three unchanged DataviewJS blocks. 79 first/last pairs resolve to SOD journals with first <= last; one intentionally null pair (Karnet/Skeletor). No S49.5 anchor.
- Before overlay: 601 populated metadata links resolved. After approved deduplication: 600 (306 people, 123 places, 13 organizations, 79 firstSeen and 79 lastSeen); all resolve uniquely; all 306 people now point to Creature records instead of a historical Reference. No duplicate associated targets. Static resolution uses exact paths, unique names or aliases, not actual Obsidian metadata cache.
- All 80 existing status values and narrative contents unchanged; exact metadata delta checked against baseline. All 80 current query sets are identical to the shared Mystery template, which is unmodified.
- Static simulation predicts 63 open records, full index 80; ten homepage rows by latest discovery. No new or deleted primary records. The viewer and homepage were not rendered in Obsidian; Live Review required.
- Archived evidence, other campaigns and S91 integration lane untouched. No local extraction, Git commit, merge or promotion performed.

## Pass 1 Live Review checklist

After importing the overlay into local SOD-Migration:

1. Open [[Mystery Continuity Register]] and confirm M001–M080 (34 Unresolved, 29 Partially Answered, 17 Resolved); substantive allocation 17/20/21/22.
2. Open representative mystery infoboxes (e.g. [[What Became of Grayson]], [[Who Is Following Veldrin]], [[The Necrotic Spires]]) and confirm editable aliases, preserved status and discovery links.
3. Inspect [[Identity of the Rose-Masked Woman]] and [[What Did the Caldera Obelisk Do]]: one Pleasure association, canonical Wonder instead of historical Luz reference; evidence and narrative unchanged.
4. Open [[Karnet and Skeletor's Identity]] and verify null discovery anchors retained, OOC theory preserved and no status change.
5. Open [[Campaigns/Sands of Desolation/Mysteries/Mysteries|Mysteries]] and the campaign homepage: 80 in full viewer, 63 open total (up to 10 displayed on homepage), existing ordering and links work.
6. Inspect the approved evidence/status/chronology/consolidation standards, progress report and bounded manifest. Verify historical cutoff, later S91 integration, template and other-campaign deferrals.
7. Confirm local import and Git checkpoint on SOD-Migration; report any issues before Pass 2.

## Next pass

Pass 2 — Resolved mysteries and retrospective revelations. Review all 17 intake Resolved mysteries against previously approved character, worldbuilding, lore, quest and supplemental evidence. Verify the central answer and authority, discovery chronology, unresolved related questions and disclosure boundaries. Propose any substantive changes before editing. Maintain S90 historical boundary and S49.5 exclusion. See [[Stage 7 - Pass 1 Import Manifest]].


## Owner Live Review and closure — December 20, 2026

All seven checks approved: continuity register and allocation; infoboxes and editable aliases; Pleasure/Wonder corrections; Karnet and Skeletor OOC boundaries; viewer and homepage; documentation, standards and cutoff; local import and Git checkpoint. Owner reports local import and Git checkpoint successful. **Pass 1 closed.** Proceed to Pass 2. No independent Git action performed.
