# Stage 9 — Pass 4: Final Technical Verification

**December 21, 2026. Accepted.** All eight owner decisions approved; final static verification, seven targeted query repairs, controlled runtime testing and the approved missing-calendar follow-up are owner-verified and committed. Formal documentation closeout records acceptance (9/10 stages); see final acceptance below.

## Verified export

2,891 visible paths, 2,402 Markdown files. Exact expected path set: 0 extra, 0 missing; 2,360 equal bytes, 530 LF/CRLF only, one equivalent YAML formatting difference in Necropolis Elemental Crystal Fragment (subtype and rarity null vs blank). Owner approves actual baseline. All 12 renamed transcript files, four real S91 transcript files and 214 assets byte-exact. Preserve original zero-byte sources: BNB 2026-11-27 transcript TXT, Emily's Hints 2025 Q4 TXT, and Recording 21 Batch B TXT/SRT.

33,933 ordinary link occurrences scanned; no SOD/Astodan path-resolution candidates, no new active candidates. No duplicate session/quest numbers. 98 journals; 116 NPCs; 31 PC records; 70 Places; 19 Organizations; 56 items; 32 quests; 80 mysteries. 2,397 active DataviewJS blocks / 71 unique scripts, 4,794 mock executions in two metadata representations without errors; 37 active DQL blocks inspected; 1,369 SOD Meta Bind inputs, all populated inline selector values match; 25 scripts pass syntax. Six raw template YAML parse exceptions are intentional dynamic syntax; prior generated-output tests passed.

## Approved query repairs

| Record | Query repair |
| --- | --- |
| Campaigns/Adamarte and Adventurers/Maps/Maps.md | Campaigns/Adamarte and Adventurers/World Almanac/Maps → Campaigns/Adamarte and Adventurers/Maps |
| Campaigns/Adamarte and Adventurers/Places/Places.md | Campaigns/Adamarte and Adventurers/World Almanac/Places → Campaigns/Adamarte and Adventurers/Places |
| Campaigns/The Monster Under Hollow Mountain/Da Party/Da Party.md | Campaigns/The Monster Under Hollow Mountain/World Almanac/Da Party → Campaigns/The Monster Under Hollow Mountain/Da Party |
| Campaigns/The Monster Under Hollow Mountain/Maps/Maps.md | Campaigns/The Monster Under Hollow Mountain/World Almanac/Maps → Campaigns/The Monster Under Hollow Mountain/Maps |
| Campaigns/The Privy Privateers/Maps/Maps.md | Campaigns/The Privy Privateers/World Almanac/Maps → Campaigns/The Privy Privateers/Maps |
| Campaigns/The Monster Under Hollow Mountain/The Monster Under Hollow Mountain.md | contains(type,"session") → lower(type) = "session journal" |
| Campaigns/The Privy Privateers/The Privy Privateers.md | contains(type,"session") → lower(type) = "session journal" |

Only those seven query lines and review documentation are changed. No files removed, no source or content alterations, no plugin configuration changes.

## Runtime verification — use the post-patch vault

### A. Read-only checks on Migration

- Campaign Index: six campaign rows; SOD session count 91 (highest whole canonical number).
- SOD dashboard: Main Quest Recover or Destroy the Orb; 15 other active quests, 10 open/partial mysteries, 10 latest journals, latest Lich, Please; 7 entries for Shadowfell (including Missing Shared Body) and 7 Material Plane, 10 recent NPCs, 19 organizations, 70 places and Astodan world map.
- Quest Board: main plus 4 shared/unassigned, 4 Shadowfell and 7 Material Plane active quests; 16 completed. Mystery Viewer: 80; 33 Unresolved, 30 Partially Answered, 17 Resolved. Journal Viewer: 98 including Session 0 and fractional sessions. People Viewer: 116. Party Viewer: 29 roster records, including the one shared-body record.
- Open S56, S91, a character reference, an item and a map. Confirm rendering, controls and linked records; check Reconstruction excluded from ordinary Obsidian search. No editing real records for tests.
- Adamarte Maps and Places indexes show two maps and four places; other fixed maps/party folders may legitimately be empty. Hollow Mountain and Privy Privateers journals show 2 and 1 existing journals respectively.

### B. Disposable isolated runtime copy — no Git, Sync or publishing connection

Use a new empty destination outside the real vault, Git workspace or OneDrive. Copy the post-patch Migration folder with its normal local .obsidian configuration, EXCLUDING the .git file or directory; do not share the config/upload it. Ensure sync, Git automation or publishing is disabled/disconnected in this test copy before generating notes. If unable to isolate the copy safely, stop and report the blocker. Open the copy as a separate vault. Confirm active vault path is the test folder before making changes. Do not commit, push, or import test notes.

1. New Session from SOD dashboard with existing SOD calendar: Session 92 file and numeric property, genuine valid fc-date matching current date, empty party; Previous Session points to Lich, Please. Optional fractional test: before creating Session 92, create sacrificial copy-only journal with sessionNum 91.5, then expect 92 and whole-number Previous Session still 91. Verify overview cards.
2. New Quest from SOD dashboard: unique test name, questNum 32, empty party, valid calendar date and editable aliases; change Alias in this test copy and verify property.
3. New Mystery: title Stage 9 Test Mystery, central question Who said "hello": # clue?; verify literal summary, valid YAML, viewer entry. New Party Member from exact SOD dashboard: character Stage 9 Test PC, player Alex "Ace", valid level; verify player text, null party and Party display. Test Meta Bind toggle on a copy-only item.
4. Missing-calendar and non-SOD scope: in the disposable copy use Add New Campaign with a unique test campaign/world (the macro may provision a starter calendar). Rename only the test calendar so no calendar matches that campaign. New Quest should omit fc-date and display Not set, with no SOD party property. Normal New Session should report missing calendar, not generate a valid dated journal. A partial note may remain in copy; do not import it. For Session 0 without calendar, rename the test campaign's existing Session 0 out of the way, create a new blank note in its Session Journal folder, insert Session 0 Journal template through Templater; verify Session 0 and Quest both omit fc-date and retain Not set, with no party field. New PC in test campaign should not have party.
5. New Map from SOD dashboard: Stage 9 Test Map, selected template image z_Assets/System/Template Map.jpg, actual self-path in linksTo, pixels option. Using the Map active, invoke QuickAdd New Place (Stage 9 Test Place); verify map property exact path. Return to test map and Apply Map Settings in assigned, manual, all modes; inspect source for one active discovery method or neither, ID and existing manual markers unchanged. Try incomplete legacy map (only in copy): run Apply Map Settings on Astrodan map and confirm failure without changes. Do not edit real maps.
6. Confirm test notes only exist in disposable copy. Close it, keep or delete separately as desired; return to Migration. Git changes should contain only verification package edits. Report each result or error. Do not claim a check passed if not run.

## Closeout gate (original test plan)

After actual runtime approval and local Git checkpoint, record Stage 9 completion (9/10 stages accepted) in review documentation. The gate is now satisfied; see final acceptance below. Stage 10 remains a separate verified Production promotion and Migration retirement workflow.

See [[Technical Vault Audit Register]], [[Master Review Register]], [[Review Standards and Scope]], [[Stage 9 - Pass 3 Review]].

## Owner runtime checkpoint and approved correction — December 21, 2026

Owner provided green Pass 4 preflight/application (12 modifications, 1 new note, all 2,879 untouched exported files including 214 assets and original transcripts byte-exact; no deletions), confirmed the manual Git commit, and reported the runtime tests passed except regular Session Journal creation after renaming the test calendar. The ordinary Search exclusion test passed; Quick Switcher intentionally deprioritizes rather than hides excluded notes. Quest and Party Member creation worked.

The missing-calendar guard prevented a fabricated date but aborted Templater, leaving a raw New Session template and invalid properties. Owner approved the revised behavior: generate a valid numbered journal, warn and set `gameDate: "Not set"` with no `fc-date` when a valid in-game date cannot be obtained. This supersedes the prior strict missing-calendar test requirement; keep Session 0 and Quest behavior, SOD-only party property, numbering, previous-session link, layout and valid calendar date capture unchanged. Handbook guidance updated. No campaign records, sources, assets, plugin settings or calendar state changed.

Retest the revised template in the isolated runtime copy with the renamed/missing test calendar, then restore the matching test calendar and create the next journal. Verify warning, valid YAML, no unresolved Templater commands, absent `fc-date` / Not set in the first journal, correct captured date in the second, sequential numbering, previous link and absence of non-SOD party property. Test a dated SOD journal in the copy as an adjacent regression check (party empty, numbering and prior link correct for the copy). Retest and follow-up Git commit remain pending; Stage 9 is not formally closed.

## Final owner acceptance — December 21, 2026

| Runtime verification | Result |
| --- | --- |
| Campaign Index, SOD dashboard and all required viewers, seven other-campaign legacy query repairs, representative journal/reference/item/map rendering | Pass — owner report of all checks except missing-calendar case, subsequently fixed |
| Reconstruction exclusion | Pass — owner explicitly confirmed regular Search returns no Reconstruction matches; Quick Switcher deprioritization accepted |
| SOD session generation, quest creation/aliases, quoted Mystery and Party Member text, Meta Bind | Pass — owner report; dated SOD session retest independently owner-confirmed |
| Non-SOD missing calendar Quest, Session 0 and Party Member workflow, non-SOD field scope | Pass — owner report; Quest and Party Member explicitly confirmed |
| Original ordinary Session Journal with missing calendar | Finding — raw template/invalid properties; approved correction implemented and committed |
| Corrected ordinary journal without calendar | Pass — screenshot of isolated SOD-Runtime-Test Session 1, Not set, no fc-date, numeric sessionNum 1, no party metadata, valid dashboard and previous link to Session 0 |
| Corrected ordinary journal after matching calendar restored | Pass — screenshot of isolated Session 2, January 1, 1 and populated fc-date, numeric sessionNum 2, no party metadata, previous link to Session 1 |
| Corrected dated SOD journal | Pass — owner explicitly confirmed, including the required SOD field behavior |
| Map/Place generation, discovery modes, manual marker/ID preservation and refusal of incomplete legacy settings | Pass — owner report |
| Isolation and final Git checkpoint | Pass — screenshots distinguish disposable vault; Migration preflight clean and 16 intended modifications only; owner confirmed fix committed |

The optional fractional test and transient popup are not independently confirmed from the screenshots; the original numerical guards and mock notification tests passed. Live findings are owner-reported, supported by provided screenshots where identified. No untested plugin configuration or direct access to local Git is claimed. The screenshots do not establish that every possible plugin edge case or archived asset can render.

Owner's final runtime-fix green output: 2,892 baseline paths checked, 16 modified byte-verified, 2,876 unchanged byte-exact, no additions or deletions; Git screenshot matches 16 intended files. Owner confirmed commit after final SOD regression test. The previous missing-calendar failure-path criterion is explicitly superseded by the accepted fallback. Test notes remain disposable, not part of actual chronology. SOD keeps canonical S91 as latest session.

**Stage 9 closed substantively; documentation-only closeout checkpoint prepared.** Nine of ten stages accepted. Manually commit the five updated closeout documents before Stage 10 intake. See [[Technical Vault Audit Register]] · [[Master Review Register]] · [[Review Standards and Scope]]. No Production promotion or branch retirement until the separate Stage 10 approvals and verification.
