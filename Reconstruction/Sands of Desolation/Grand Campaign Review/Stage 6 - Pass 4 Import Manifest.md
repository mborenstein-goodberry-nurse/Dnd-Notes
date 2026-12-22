# Stage 6 — Pass 4 Import Manifest

Extract into the root of **SOD-Migration** after all prior Stage 6 overlays, including the universal Mission Type standard. Compare baseline hashes before overwrite and preserve divergent local changes. No delete, rename or move. This is the final Stage 6 overlay; owner Live Review and Git checkpoint remain pending.

## Exact inventory

14 Markdown files: four existing regular quest notes outside SOD, one shared regular Quest template, two shared documentation records, five existing review/progress records, two new review/manifest records. All 32 SOD quest records and both dashboard sources unchanged. No edits to generated Setup template or other setup notes.

| Action | Relative path | Baseline SHA-256 | Overlay SHA-256 |
| --- | --- | --- | --- |
| Replace | `Campaigns/Bullets and Broncos/Quest Board/Learn Blacksmith's Tools.md` | 699f6055576166021820a94cc314edcb9a4737666aa6791d3ffd103a1588e026 | d5e444e46bb1aecdd66c851a456f4867c6526d284c11bbd0e7b466c000f6bb0b |
| Replace | `Campaigns/Bullets and Broncos/Quest Board/Upgrade Ankheg.md` | 9e4e4c74cb29e28b7e4d866e14ae561407af09284a993d7b534853c58da1469a | 8ac571ef98bfcfcdffef84b4e406d2531952112a15ab86ba21f33ee07cb7e9f0 |
| Replace | `Campaigns/What Lies Beneath/Quest Board/Finding Shayann.md` | f34d2bc0d6d9731798cdd3a5e5bb3e852c17f8878c90dd5a48ee51cba68e9e55 | a616f13f72f06e0cd21ddd573e17e337fe8c86ad22c5e956f3feb28ba58c8cf2 |
| Replace | `Campaigns/What Lies Beneath/Quest Board/The Stolen Artifact.md` | b62c57ebdadc739147dccc5b6fa84d5187530b2de2e1e4893db58a11ca6c5b58 | 219f44d954ffce5743ab9035a439867261806839e2e261f523985c3ecfaa213b |
| Replace | `Grand Campaign Review - Progress Report.md` | 82b8a7d3868d2080f2268396045b2694d26d52b53db811259cfa2760a09a9b1d | dc78fa310b9bf29bb30babff1b346669fe5cac0abae23006f37f49eaefe0c054 |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | 8700d0e8bc8182bc1fbb907e221a718aec3bf7847238fec303fa7bb5c83d4bf0 | 573272e454eee60493597111f3c5af52d1f1cc6c546d2388aae219b9fabdf459 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Quest Continuity Register.md` | 21120812646410e953837000abb7666a60929e271a2d1021957fb9ffdbe700ea | a5eac94d22c45a6bc5619c4d2c7d65ae075a2dd80a9a6f3e51bcf1a58d64b139 |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | 5b8b9f00f95282a8525cf51143c24b6b7225d21fa8ee13107916a7455e785a9b | 56658ad0662423252ff0181d72f5a64d9eef560f500904ea851a7f3097d02cff |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 6 - Mission Type Standard Review.md` | b0f63d15ff6d670dc0a938483fe8eecb6ba15e58b13f53784221b8f094b7a5da | 7e596d6c196ed7a0828ad8d89f4d2ea16e84d6e19a7320937c54f17490c32f1f |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 6 - Pass 4 Review.md` | — | 470fb3bf185337dcf1703b94a5d7bfef7bf04e6a148003dae508aea082a57e5a |
| Replace | `z_Documentation/06 - Quests and Mysteries.md` | 276390b20703f0aff1a31bd01b58d26b7f9322e3a7da8ea5301b98504db9b98e | fe5a2acb0e00382e649ec208e3c887f886d53e041143aebe13efe88180e469b5 |
| Replace | `z_Documentation/90 - Reference/Metadata Reference.md` | 1447603670ba4c3209e83a91455eea6953202959fbbe503ed1aded5c9c931ece | 14dac86f1847f9b0c18aa4b4133eeaa9814ff71a21f35d33c6eb9272d2b9cd27 |
| Replace | `z_Templates/1. Story World Templates/Events/Quest.md` | 61a716672522a9d6050b6345b005554f610d076abfb7184cb2e3ff8a46b09ce6 | 2394c959ba1aa2fdc730222d1f868cc3de1f8105879f851e4ca3c402bea418b6 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 6 - Pass 4 Import Manifest.md` | — | Self-reference omitted |

## QA result

- All nine Pass 4 approvals received; 32/32 quest notes audited; all 32 byte-unchanged in this overlay. 16/16 Active/Completed, unique IDs and next Q032. 304 linked relationships and narrative links verified; progression/calendar checks pass.
- Existing Quest Board and homepage queries exercised in mock Dataview with actual layered metadata, Q013 main and expected group counts; generated next number script returned 32. No dashboard source change.
- Shared template tested in four mocked render configurations (SOD / non-SOD with calendar present / absent); YAML parses, party conditional, alias metadata/control, standardized priority, type and giver. No unintended outside campaign party field. All four other-campaign regular notes preserve metadata except empty aliases and approved infobox labels/display.
- Docs, continuity register, review and progress records updated; 60% substantive approval by stage count, 50% fully closed until final Live Review. No actual plugin rendering, local import, commit, merge or branch promotion performed.
