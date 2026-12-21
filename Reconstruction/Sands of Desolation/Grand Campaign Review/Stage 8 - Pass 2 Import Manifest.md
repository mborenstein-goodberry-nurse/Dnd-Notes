# Stage 8 — Pass 2 Import Manifest

Extract at the root of **SOD-Migration**, after the owner-confirmed Pass 1 overlay import/commit. Baseline = Migration Stage 8 Initial + `Grand_Review_Stage_8_Pass_1_Overlay.zip`. Production snapshot is reference-only; do not import into Production. Verify baseline hashes before overwriting and preserve divergent local edits. No deletion, rename, source/asset transfer or Git operation.

Pass 1 overlay SHA-256: `2c4926b142d00c3f416d77b2541db4447e53a93bfa7c63b8fa54bd855d47bd8f`.

## Exact inventory

Eight Markdown files (six existing review/progress/ledger notes updated; two new review/manifest notes). This manifest is the eighth file, self-excluded from the hash table. No primary campaign/world records are changed.

| Action | Relative path | Baseline SHA-256 | Overlay SHA-256 |
| --- | --- | --- | --- |
| Replace | `Grand Campaign Review - Progress Report.md` | 34615f009a9b25408b5813cbe87498cd90a7ec1f63a420d9c7e5d90a6501a5cd | fb398f17ca003ec643852d4e26f6d18544164d0557809ce593b1e89363c00466 |
| Replace | `Reconstruction/Sands of Desolation/Deferred Evidence Ledger.md` | 354a0bb6749c7d14df96d14cc13ad543202f3ae7d8e61c2df0a2899728ed7878 | 3b0de04571ad434943060c5aa3f7b6c9153be694e2fc55b5bf9cbc60aa94fb24 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | ca752635e9d347bbbbe70f2dbca78ccffa15ac6014df63a4528926449b784389 | 3426f0919414bb27e8bd6f7a463f959c62acc23de0f7bde2d466cc48ded37a82 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | 22a32b51b0b438eff3770fe48459a145d0ef8117a62e1aacfad8856ec9f4154e | e8fbdfb13dc735f4d82754ebd832032269aadab9c0cc918ec1d915ae897eafe4 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 8 - Pass 1 Review.md` | 3b0814115fd9a15e4e6a445b9608a46498ffed56e3442f22951d8a2718dcfde0 | 5f2f75d9188a69a8abf0f2dee15c0f88f400022adfef2ce0b26d8346521baca6 |
| Create | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 8 - Pass 2 Review.md` | New | 4e49b0b6eb78f830200ef9c60802b2ea31f301da729a722d308ed333dd002bd6 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Supplemental and Deferred Evidence Disposition Register.md` | 23288a4f2915761dfb1e0c28a7aaa05b1c4a84faec73c7ccb6380fb221600bba | dee276e8906fbc1a04893c9f828482301f2faad6f90cf6802498760eda095fe8 |

## Validation

- Exact vault-relative paths: six updated documentation records, one new review and this new manifest; all Markdown. No primary Campaigns/Worlds content, other campaign files, sources, assets, templates or statuses changed.
- Original Deferred Evidence Ledger, Master Review Register, Review Standards and Pass 1 review contents byte-for-byte preserved before appended approved checkpoint(s); Pass 1 register intake preserved with current checkpoint/heading clarification. 41 previous answers retained; three newly counted narrow answers yield 44. All 37 inherited IDs have one Pass 2 crosswalk row, with per-subtopic distinctions.
- Progress report frontmatter preserved, stage count 7/10, Pass 1 owner-approved closeout, Pass 2 owner content approval and Live Review/commit pending; Pass 3 remains planned.
- New wiki-link targets verified against combined Migration base + Pass 1 overlay + Pass 2 overlay. Production-only source references kept as explicit locators, not unresolved Migration wiki links.
- Original ZIPs unchanged, exact ZIP member hashes and ZIP integrity verified; no Obsidian rendering, local branch history/commit operation or actual import independently verified.

Suggested commit: `SOD: Reconcile Stage 8 outstanding evidence and retrospective answers`.
