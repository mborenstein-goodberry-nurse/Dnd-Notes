# Stage 7 — Pass 4 Import Manifest

Extract into root of **SOD-Migration** after Pass 3 overlay and accepted local checkpoint. Baseline: Stage 7 Initial plus approved Passes 1–3 overlays. Compare baseline hashes before overwrite; preserve divergent local changes. No move, rename or deletion. Do not import to Production.

## Exact inventory

25 Markdown files: 18 revised mystery notes, five existing review/progress records, two new review/manifest records. 3 reviewed mysteries byte-unchanged; all other 59 mystery notes byte-unchanged.

| Action | Relative path | Baseline SHA-256 | Overlay SHA-256 |
| --- | --- | --- | --- |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Draconian Intelligence Gathering.md` | 4fb7f6d4c28d754d40a86866138f5f5f55050b4ffafe8a111904d1445b9ad145 | c8a7c0591e790dd9cae294a58fb0582cf4894bb238d502d61ded535fcdecc04d |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Godric Griffith's Ascension.md` | 96de66c62aaf3239de0de416bd1168c767b0dc76fb362baeae35196782909629 | 643dc24ea9529116ab114bef6edba2f6229c349dc68c205d09f61ab064bf8e7f |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Artifacts of Weary's Keep.md` | 80baa3720a00e41471856af16f7c77869081c88c1004f6e5d181e9ea79d95fad | cd1f8c3aff377d93425575c8c41495e42bb058717133aa55d9b1ef19c5d02585 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Blood-Red Moon.md` | e63a2e7aa3e33720ec0efa69ceaca204e52ace62899342eafe367c0dcdaa4548 | 0b90f1ecb5a08e2b529de27f328c59c804ad33af4462a13f3fb73430af3f470e |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Corruption of Weary's Keep.md` | cbbdd375ebf3ad59b368048c021faefc294722ff118e66bee6e33d85f7fa15ad | ee91568cc042c417e9fff2069ce3e5702056ac4eba6f30e075cd0fde9cf73983 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Corruption of the Tower of Icarus.md` | 1d1772b0b9fb22187be4a780d64220e47c285337b23b56a26477f0720f27fb25 | b3f9d026785bf42bec884e59e3510e97200c322d9542aab2f528bc35f840ad5f |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Golden Eye of Icarus.md` | 5bd2ef12c0d0b94a6f70f03b0027a4b603be63b0d8c82a965c2d7e4548059f91 | 9c801ea3a941ca345e7e980ddde426bc73239d729bb9c7eb39014f85c99eb1bd |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Infernal Armor Markings.md` | 6c30394a7edd652c71ce3673f54c3ca18cca1e9c2f90ddc52e6570b6339b816a | 2da3a1be5ff7c09245a38d9938bffa7fb28d3cfad6d9885c3028dd45b24d236c |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Mausoleum’s Unidentified Enemy.md` | dd39c459d48f0813efc8a61fbf20ca39096cc597435c6d371e33156065063eb3 | 48e52b7e92134d387be0391d96336e0b1ff8ffc6b5bf0cdad70450955950445c |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Mysterious Spines.md` | c9ae59218e3f67df4f453bb958de3d07930ef56e30f0a2080b469f5a92bf1ab5 | a73a30c0f2ff7a6fb6d8c840ae3a1b58aebb5253b5f80dce92a4e0a171bd2387 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Rebuilding of the God of the Deep.md` | 2c7bd39a0d59b8146ce1f05a41ce6e19617a3ee3700e687dfbae52b67eecec0f | 9a7e79866c8291f9ad4c7ee76896da63e35aaeff7d25f7f4ba416f206856c908 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Receding Seas of Astofen.md` | f60b1829d707dd33e2a35a534877fe6739b5957183fd4514147fece9224ed334 | 936a559234babc7efff825121e154a5444cc923142caf6e28c751c6a7f76f93b |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Second Portal.md` | a4ce5ac88b6ce76fa142256a045de5d6c63bcfa1ab276cec1aaedac8075d2f63 | 70d19651fa2c187eeb367b16bbbbc38db6ef113f1c1563dec1ae6ff48faed34d |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Spirit Walk.md` | e7ba8ed5701020b10bccebe095c9361f3bdba82f9277af601426a27cb0028d05 | cfc5ea02cbbc3b18ede9cd6274fd718ff794bca5b564d5b1dcecb5af5024d08b |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Stellar Alignment.md` | 72a26a061d9cbc1370bad976283bd04ddc71ae42c4fece51093425b1cbe209b6 | 3f1e948fe651073e50403a64a1141ba61e3e6f838dac5efd72eef4b8048bf5d6 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/What Did the Caldera Obelisk Do.md` | 330055a2b149c32661601a5074e1f188e33ea202f19228883ec7295ab94563f5 | 137f81ab53b10b150024be2024eb16768dfec916b82797fc12140b7e82ed413b |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Is Zorth's Master.md` | aa4a6cca471c56417c373dac9f0942204f1c00865bbeb1c6f1ba5a1ef70ea26a | 4a31fdb83d74075b5f4db3bbb35173de925907ec89589bd81bffe81a8f2923b6 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Zorth's True Nature.md` | 3623daacc9a19661f9cb488b767e77784c29a46ecdc4539946e83cb5948f8df2 | cef3a9d00fc7c39bc88dff09553a845fe0664b4278e3dffe9695973463b04c69 |
| Replace | `Grand Campaign Review - Progress Report.md` | 234b85f2157c4566098ec6c49c28da05880167e6bd504cc5ad94317bdcaf0dcb | b491878e002639fef12e63fdc15f62afb3d681b4a20f5b78297d6467367b9dc2 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | 2d29d73b0f918e5f2b2f1ad7a0c2ade78262e8c2de3291f85fea72156dfb2590 | 99a078539a8ae00e7d53acfa0d4f50e8a349e0ddbec33b74d4f26a76e58bca27 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Mystery Continuity Register.md` | 48f7e1f8b0b16bb07708d52a94c9a9dd3851166a8d6e64d14154ad11a5263bad | 8f1f2f697b07837fb3658c1072780b6f1216d832b2f7b21e01a1981973799c88 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | 3dfa839fc1c44f5dce2c8143adf342a6fc353abdaae2af2c02ab89c29ca22bcb | 4a2ba95388476c64cc4b20a80d20b1d5369d2a4c2d8f74703ea20c0f37040840 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 7 - Pass 3 Review.md` | 7c6ad048dc2c857982e482ab5dd2b598527cfd60536e534f0ba83af416d16f82 | 18c860a9ff12e6b96a8383a758a977dca3a713628860e0463f5cfe21cce06af7 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 7 - Pass 4 Review.md` | — | a1b0f417db0b40a6d5ecd5e080271dfbeecc00268e723a8bf4fb13943681c7fc |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 7 - Pass 4 Import Manifest.md` | — | Self-reference omitted |

## Static QA

- 21 approved dispositions, 58/80 reviewed; 34/29/17 statuses unchanged, exact metadata delta only (two summaries and three discovery ranges).
- All 607 populated metadata links uniquely resolve to appropriate types; body and register/review links validated. All 240 DataviewJS blocks and 80 alias controls preserved; dashboard source unchanged.
- Approved distinctions, private evidence and corrected chronology recorded; no source/journal, quest, item, character, worldbuilding, shared template, other-campaign, v3 or S91 migration edits. Historical S90 cutoff and S49.5 exclusion preserved.
- Archive exact entries, bytes and CRC verified. No independent local import, Git commit, merge or Obsidian rendering performed.
