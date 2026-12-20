# Stage 6 — Pass 1: Quest Inventory & Review Standards

> [!warning] Restricted review workspace
> Keep in excluded Reconstruction; preserve established character knowledge and retrospective evidence boundaries.

**Owner approval:** December 19, 2026; all eleven proposals approved.  
**Historical boundary:** canonical Session 90 / legacy Session 94, December 11, 2026.  
**Implementation:** initial quest metadata/UI and review documentation; owner Live Review pending.

## Approved decisions

| # | Decision | Owner disposition | Implementation / later obligation |
| ---: | --- | --- | --- |
| 1 | Quest inventory and continuity register | Approve | 31 stable Q IDs derived from existing questNum; all substantive quest outcomes queued. |
| 2 | Quest status and completion standards | Approve | Preserve Active/Completed toggle. Required objective fulfillment governs completion, not unresolved consequences. Discuss failed, abandoned or superseded outcomes rather than falsely marking success; no v3 schema expansion. |
| 3 | Objectives and follow-ups | Approve | Required objectives distinct from optional work, consequences, subsequent quests and retrospective verification; Q005's unchecked inventory follow-up does not itself reopen the commission. |
| 4 | Priorities and Main Quest | Approve | Preserve ascending priority, then questNum, and existing board/homepage logic; standardize existing infobox labels to dashboard labels. Individual active priorities reviewed in Pass 3. |
| 5 | Mission types | Approve | Assess existing specific classifications in outcome passes; Other remains valid. Setup normalized separately. |
| 6 | Setup quest | Approve | Q000 subtype Setup, priority 0 (Initial Setup); Completed and original historical checklist retained; its infobox supports both setup values. |
| 7 | Party assignment consistency | Approve | Preserve optional SOD assignments and pre-split/unassigned state; add missing Party display to Q025, with no assignment metadata changes. |
| 8 | Quest infoboxes and aliases | Approve | Editable alias field on all 31 campaign Quest notes, empty lists where none existed. Preserve Q028 existing Save Astrofen alias. |
| 9 | Date and metadata consistency | Approve | Remove 24 invalid zero-valued Calendarium dates. All 30 narrative quests use gameDate Not set (none verified); the administrative setup quest has no gameplay date. Preserve note creation dates and calendar names. |
| 10 | Historical cutoff and evidence boundaries | Approve | Option B, approved historical clarifications, S90 freeze, separate S91+ integration, Stage 7 mystery resolution deferred. |
| 11 | Stage 6 pass boundaries | Approve | 15 completed records in Pass 2, 16 active records in Pass 3, all 31 cross-record and dashboard QA in Pass 4. |

## Applied initial corrections

- Exactly 31 existing campaign Quest notes: alias metadata/display, consistent priority control labels, narrative date cleanup, and narrow setup/party-display corrections. No individual narrative subtype or priority changes, no new/deleted/renamed quests. All 31 statuses, summaries, assignments, people/places/organizations/mystery metadata, checklists, progression, developments, rewards and narrative bodies preserved. Q000 Setup/0 is the approved exception to unchanged subtype/priority.
- The original Quest Board and campaign homepage are unchanged: Q013 Recover or Destroy the Orb remains the selected Main Quest. No change to shared templates, QuickAdd, campaign rules or other campaigns, consistent with [[SOD Multi-Party Tracking]]. Future generic template parity remains a Stage 9 concern.
- All 31 related-entity metadata sets resolve to existing unique titles or explicit paths at intake on static inspection; this does not attest that the relationships are semantically correct or render correctly. Unknown calendar date placeholders are not converted into invented dates.
- The previously stale root progress report is refreshed for Stage 6 intake; stage count is 5/10 complete, not a workload estimate. Prior Stage 5 plan is retained as historical, with its actual six-pass closeout noted.
- [[Quest Continuity Register]] is initialized with intake summaries, assignment anchors and a provisional dependency queue. The Master Review Register and Review Standards and Scope record all approvals and handoff. No substantive outcome validation is claimed by inventory alone.

## Pass 1 Live Review checklist

After importing into local SOD-Migration:

1. Open [[Quest Continuity Register]] and confirm 31 unique Q IDs/quest numbers, 15 Completed and 16 Active, 15 Pass 2 and 16 Pass 3 rows queued.
2. Open [[Campaigns/Sands of Desolation/Quest Board/Sands of Desolation Setup Quest|Sands of Desolation Setup Quest]]; verify Setup and Initial Setup control values, Completed state and original checklist.
3. Check Quest infobox controls with a representative Active quest and a Completed record: consistent priority labels, editable aliases (especially [[Save Astofen]]), existing status toggle and [[Return Queen Isabel]] Material Plane display.
4. Inspect the properties of representative formerly zero-dated Quest notes (e.g. [[Defeat the Necropolis]]) and existing date-missing notes; gameDate Not set, no invalid fc-date. Original notes' creation dates, bodies and outcomes unchanged.
5. Open [[Campaigns/Sands of Desolation/Quest Board/Quest Board|Quest Board]] and campaign homepage; confirm Q013 remains Main Quest and other Active/Completed lists render without duplicated or omitted quests, with the established party breakdown.
6. Confirm [[Review Standards and Scope]], [[Master Review Register]], [[Grand Campaign Review - Progress Report]], this review and [[Stage 6 - Pass 1 Import Manifest]] reflect approvals, cutoff and upcoming passes. No live integration or schema changes.
7. Verify local import and Git checkpoint on SOD-Migration; report issues before proceeding.

Static QA does not replace owner-side Obsidian rendering, Calendarium behavior, or Git verification. No local import, commit or merge has been executed.

## Next pass

Pass 2 — Completed and historical quest outcomes. Verify the 15 intake Completed records, assignment and completion anchors, objective boundaries, rewards, related records, and any failed/abandoned/superseded findings. Present substantive decisions separately before editing narrative outcomes. Preserve the S90 cutoff.


## Owner Live Review checkpoint

All seven Live Review checks approved December 19, 2026: register/inventory, setup classification, infoboxes, calendar metadata, Quest Board/homepage, review documentation and local import/Git checkpoint. Owner-side import/checkpoint confirmed; Pass 1 is closed. No additional corrections requested. Proceed to Pass 2.
