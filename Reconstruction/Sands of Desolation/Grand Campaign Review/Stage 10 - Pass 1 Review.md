# Stage 10 — Pass 1: Final Consolidation & Production Promotion

**December 21, 2026 — all seven proposals owner-approved. Promotion prepared; local preflight, merge, Live Review and commit pending.** Stage count remains 9/10 until final graduation.

## Accepted intake

| Check | Production | SOD-Migration |
| --- | --- | --- |
| Worktree HEAD (owner screenshot) | 6f7de7f | b068739 |
| Visible export files | 2,737 | 2,892 |
| Expected files verified | 2,737 | 2,892 |
| Missing, extra, mismatched | 0 | 0 |
| Clean worktree | Owner-confirmed | Owner-confirmed |

Common ancestor `f5dab5dc79489e56becb6b90e1515b5acc8cab5e` matches the verified Live Session Integration baseline. Owner reports no intervening changes. Production's export matches every expected Git blob ID in the archived integration verification manifest; Migration's export matches every SHA-256 in Stage 9 closeout's post-payload manifest exactly. The ZIPs omit hidden configuration; the local preflight has confirmed both committed visible trees and identified exactly six hidden differences; the owner approved the exception below. Stage 9's closeout commit is confirmed by the supplied screenshot.

## Owner-approved decisions

1. **Verified intake** — accept both verified checkpoints; no repeat evidence reconciliation.
2. **Independent Production work** — preserve integrated S91 and unrelated Bullets and Broncos work; BNB's 43 reconstruction files and all 154 shared assets are byte-identical. BNB campaign changes are limited to approved alias, quest infobox, image and link corrections. Do not touch BNB-Migration, Development or master.
3. **Intentional deletions and transcript renumbering** — twelve removed legacy paths map byte-exact to six renamed TXT/SRT pairs in canonical Sessions 87–90. Only four actual note deletions, approved earlier: Duskhaven, empty duplicate Adamarte Session 0 (retain substantive 0. 2025-11-29), empty Adamarte Significant Item and empty SOD New Generic Note.
4. **Campaign continuity** — all 32 quests and 80 mysteries retained; S91 Lich, Please journal, reconstruction record, primary and supplemental paired sources and Emily's written input byte-identical. S90 historical review cutoff remains; S92 is next. Preserve restricted knowledge boundaries and established uncertainty.
5. **Controlled Git merge** — record both histories in a pending two-parent merge using the already-reconciled audited Migration tree, not another automatic conflict reconciliation. Verify both full committed trees, modes, merge base, cleanliness and six specifically approved hidden differences; stop on any unexpected discrepancy. Restore only actual differing visible paths and four approved workspace duplicate deletions, verify the staged tree exactly matches the approved target with two retained Production configuration blobs, then stage the approved documentation. No automatic commit, push, tag, branch removal or worktree removal.
6. **Review documentation consolidation** — append the accepted intake and procedural decisions to the Master Review Register, Review Standards and Scope, Live Session Integration Roadmap Addendum and Progress Report; add this review record. No lore edit, status transition, new answer count or historical record rescope. Post-graduation outreach candidate list remains provisional; preserve retired historical ledger, original evidence exceptions and v3 deferrals.
7. **Focused Production Live Review** — verify Production runtime rather than repeat the entire accepted Stage 9 audit. Do not generate test notes in the real vault.

**Owner-approved hidden configuration exception (December 21):** Local preflight confirmed both committed visible trees exactly. Six tracked hidden paths differed: retain Production versions of `.obsidian/graph.json` and `.obsidian/plugins/various-complements/histories.json`; remove the four OneDrive-generated duplicate workspace files `workspace-Endeavor-2.json`, `workspace-Endeavor.json`, `workspace-Temperance-2.json`, `workspace-Temperance.json` under `.obsidian/`. All other tracked and local configuration must remain unchanged; reject any additional difference. The Promotion index must match the approved audited visible tree, four duplicate deletions, and two retained Production configuration blobs. Migration is untouched during Pass 1; actual hidden parity/retirement remain a separate Pass 2 gate. No campaign content changes.

## Promotion inventory (prior to the five Stage 10 documentation changes)

| Category | Paths |
| --- | ---: |
| Byte-identical paths | 2,049 |
| Content-modified paths | 670 |
| Line-ending-only paths | 2 |
| Added paths (including twelve transcript destinations) | 171 |
| Removed paths (including twelve transcript origins) | 16 |

2,737 → 2,892 visible files; after four existing review note modifications and this new review note, the staged promotion target is 2,893 visible files. Git diff counts may differ from ZIP byte comparison where Git canonicalizes line endings or detects renames. The post-restore index must match the actual accepted Migration Git tree except for two retained Production hidden configuration blobs, before the five documented additions/modifications. Four duplicate workspace paths remain absent. The final index is verified against this exact approved target with only the five documentation differences.

## Focused Production Live Review

- [ ] Green read-only preflight and pending-merge verification; expected Production first parent, accepted Migration second parent; 2,893 visible target paths; two Production configuration files retained, four duplicate workspace files absent, all other local .obsidian/.gitignore unchanged.
- [ ] SOD Homepage, Dual Party Campaign, house rules and Character Reference links; expected party and calendar navigation.
- [ ] Character, item, attunement and editable aliases/infoboxes appear and behave correctly. Spot-check without editing persistent values.
- [ ] Quest Board and Mystery Viewer; 32 SOD quests and 80 mysteries, appropriate scope; no archive leakage.
- [ ] S91 Lich, Please journal, navigation, primary/supplemental sources, historical canonical S87–90 renamed pairs; actual next session remains 92.
- [ ] Shared journal calendar guard retained. Inspect templates or use a disposable isolated copy only for a generated runtime test; previously accepted SOD/non-SOD tests need not be repeated exhaustively. No test notes in real Production.
- [ ] Bullets and Broncos S99 link, S97/S98 image references, other-campaign homepage/compatibility, and approved duplicate/scaffold absence. No unrelated worktree changes.
- [ ] After Live Review, manually commit the staged two-parent merge; supply Git checkpoint/status and owner approval. No tag, parity fast-forward or retirement before Pass 2.

## Gate to Pass 2

The owner must confirm Production Live Review and merge commit before final acceptance. Pass 2 records graduation, verifies Production/Migration parity and both parent histories, obtains separate approval for the permanent Git tag and Migration retirement, then resumes the permanent Production-only workflow. No retirement of other migration branches; no reactivation of historical Await Evidence clocks. Historical factual question outreach is reviewed separately after graduation.

See [[Master Review Register]] · [[Technical Vault Audit Register]] · [[Live Session Integration - Pass 4 Validation Record]] · [[Live Session Integration - Roadmap Addendum]].
