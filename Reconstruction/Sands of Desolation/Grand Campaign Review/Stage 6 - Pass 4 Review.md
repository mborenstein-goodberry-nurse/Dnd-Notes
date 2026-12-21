# Stage 6 — Pass 4: Final Quest Consistency & Closeout

> [!warning] Restricted review workspace
> Retain character knowledge boundaries and historical evidence.

**Owner approval:** December 20, 2026; all nine final proposals approved.  
**Prior checkpoint:** Universal Mission Type standard owner Live Review approved; local Git commit not independently confirmed.  
**Historical cutoff:** S90 / legacy 94 (December 11, 2026).  
**Implementation:** Final static QA and approved template/regular infobox parity; all 32 SOD quest records unchanged. Owner closeout Live Review pending.

## Approved decisions

| # | Proposal | Owner | Disposition |
| --- | --- | --- | --- |
| 1 | Inventory / coverage | Approve | 32/32 reviewed; 0–31 unique, next 32. Exclude obsolete Phoebe quest; preserve Astofen alias. |
| 2 | Status / progression | Approve | 16 Completed / 16 Active, no required unchecked progression on Completed, outstanding progression on each Active. Maintain objective boundaries. |
| 3 | Priorities / Main Quest | Approve | Current values unchanged; Q013 Main Quest, Q014/Q016 also Time-Critical. |
| 4 | Party / dashboard | Approve | 1 Main, 4 other shared/unassigned, 4 Shadowfell, 7 Material Plane, 16 Completed. Homepage 1 + 15 Active; no source edit. |
| 5 | Mission Type standard | Approve | Approved 13 choices, 17 reclassifications, 2 Other; Setup special. Standard retained. |
| 6 | Template/infobox parity | Approve | Shared regular template emits priority labels Time-Critical/Important/Scheduled/Side Quest/Neutral, editable aliases, optional empty Party only for SOD. Four regular other-campaign notes aligned for labels, aliases and empty-giver display. No values or narratives changed except adding empty aliases. |
| 7 | Related links / metadata | Approve | 304 relationship links verified against expected file types; resolved narrative links; no new records. |
| 8 | Calendar / evidence | Approve | 31 narrative gameDate Not set, no invalid date mapping; creation dates and S90 cutoff retained. |
| 9 | Documentation / closeout | Approve | Continuity, standards, master, progress and review notes reconciled; owner Live Review required before stage graduation. |

## Final static verification

- Inventory: Q000–Q031, 32 notes, 31 narrative and 1 administrative Setup. 16 Completed, 16 Active. No new quest or schema changes in Pass 4. Archive and obsolete withdrawals unchanged.
- SOD Quest Board and homepage DataviewJS executed in a mock of the relevant collection/query API against the layered metadata: all expected rows, no duplicate Main Quest, correct completed order. Quest number script mock returns 32. This is not an Obsidian plugin render or live macro invocation.
- Relationships: all 304 valid: 18 giver links, 124 people, 76 places, 11 organizations, 50 mysteries, 25 assigned sessions. No body wikilink errors outside code/frontmatter. No duplicate YAML keys, broken code fences or required completion issues.
- Shared template rendering exercised with SOD vs non-SOD and calendar available vs unavailable in a local Templater-expression mock. SOD empty party key and display; non-SOD no party key/display; all alias controls and standardized priority/giver/type selectors; valid YAML and calendar behavior. Actual Templater/Meta Bind/Dataview rendering still requires owner verification.
- Scope: only shared template, four regular non-SOD infoboxes, two shared documentation notes and review records. All 32 SOD quests and both dashboard sources byte-identical; other setup notes and generated Setup Quest template unchanged. No source/journal, mystery, worldbuilding, character, item, branch, v3 or S91+ changes.

## Final Live Review

1. Quest Board and homepage: Q013 Main Quest, 16 Active / 16 Completed; party groups and priority ordering unchanged.
2. Existing SOD quest infoboxes: approved Mission Type options/labels, aliases, giver and Party controls; Setup remains distinct.
3. Shared regular template: preferably preview a new quest in SOD-Migration to confirm aliases and optional Party display, correct priority/type labels, next quest number 32 and calendar behavior. If a temporary trial note is created, remove it afterward without leaving a duplicate quest number.
4. Four regular other-campaign quests: consistent labels, aliases and em dash for empty giver; no Party field or narrative modification.
5. Quest Continuity Register, definitions, Metadata Reference and progress report; all substantive decisions documented.
6. Confirm no new historical gameplay or inappropriate changes: S90 cutoff and S91 integration checkpoint remain.
7. Confirm local overlay import and Git checkpoint in SOD-Migration; approve Stage 6 closeout.

When Live Review is approved, Stage 6 can close and Stage 7 — Grand Mystery Review begins. Maintain the S90 historical boundary; live session integration and transcript housekeeping remain following Stage 8 and before Stage 9. See [[Stage 6 - Pass 4 Import Manifest]].


## Final owner Live Review and closure — December 20, 2026

All seven checks approved: Quest Board, homepage and Main Quest selection; existing quest infoboxes and Setup classification; shared template, aliases and conditional Party field; other campaign infobox consistency; Quest Continuity Register and documentation; historical cutoff and deferred integration; local import, Git checkpoint and Stage 6 closeout.

Owner reports successful Live Review and local Git checkpoint. No further changes requested. **Stage 6 complete.** Next: Stage 7 — Grand Mystery Review. Historical cutoff remains S90/legacy S94; post-cutoff live gameplay integration remains scheduled after Stage 8. No independent Git command or branch merge performed by the assistant.
