# Stage 8 — Pass 1 Import Manifest

Extract at the root of **SOD-Migration**, using the supplied Migration Stage 8 Initial snapshot. Do not import into Production. Compare hashes and preserve any divergent local changes. Documentation only: no deletions, renames, moves, sources, assets, primary campaign/world records or Git actions.

Migration snapshot SHA-256: `b2b71b0d8a0a4bd1e2e110c59bad67afce1cf0c3fd1dce988271ff128563fda6`.
Production comparison snapshot SHA-256: `bbad2cfb4c39ddc54ada88280faba8de39dd80fdbbfd90f1568c1e79c806beae` (unchanged; reference only).

## Exact inventory

Seven Markdown files (four existing review/progress/ledger notes updated, three new review/register/manifest notes). All changes respect the owner-approved Pass 1 scope. This manifest is the seventh file and is self-excluded from the hash table.

| Action | Relative path | Baseline SHA-256 | Overlay SHA-256 |
| --- | --- | --- | --- |
| Replace | `Grand Campaign Review - Progress Report.md` | 19a34d954b5e9fdf16ff43558f3cd64d210168ec6a9c6d4611cb9fd78940f83b | 34615f009a9b25408b5813cbe87498cd90a7ec1f63a420d9c7e5d90a6501a5cd |
| Replace | `Reconstruction/Sands of Desolation/Deferred Evidence Ledger.md` | b001740b58fecb26d36059300cd510db8680fb7f12db20be3a7b2b753bb7a420 | 354a0bb6749c7d14df96d14cc13ad543202f3ae7d8e61c2df0a2899728ed7878 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | 242bf4aa3d148eddd253c4d8b0f66103475c2805818e9d727e902a91afe0f756 | ca752635e9d347bbbbe70f2dbca78ccffa15ac6014df63a4528926449b784389 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | 921138f84bae6cd57db1d19a0434906a88b44f46cb484f43210ac105267cac22 | 22a32b51b0b438eff3770fe48459a145d0ef8117a62e1aacfad8856ec9f4154e |
| Create | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 8 - Pass 1 Review.md` | New | 3b0814115fd9a15e4e6a445b9608a46498ffed56e3442f22951d8a2718dcfde0 |
| Create | `Reconstruction/Sands of Desolation/Grand Campaign Review/Supplemental and Deferred Evidence Disposition Register.md` | New | 23288a4f2915761dfb1e0c28a7aaa05b1c4a84faec73c7ccb6380fb221600bba |

## Validation

- All archive paths are vault-relative, unique, Markdown-only and restricted to the specified review/progress documents; no primary records or source paths changed.
- The original ledger, master register and standards contents remain byte-for-byte intact before their new appended Stage 8 sections; prior stage approvals and historical tally retained.
- The register has one intake row for each D001–D037 and four explicit Dalton evidence rows; no per-question final dispositions or new retrospective count asserted.
- New wiki-link targets resolve against Migration plus the overlay; Production-only evidence paths use plain locators. Prior existing links and source history untouched.
- Progress report frontmatter unchanged, 7/10 retained, Stage 8 shown in progress, Live Review/local Git checkpoint pending.
- ZIP integrity verified; both original uploads remain unchanged. Owner-side Obsidian rendering, import and Git checkpoint not independently verified.

Suggested commit: `SOD: Approve Stage 8 deferred evidence review standards and intake`.
