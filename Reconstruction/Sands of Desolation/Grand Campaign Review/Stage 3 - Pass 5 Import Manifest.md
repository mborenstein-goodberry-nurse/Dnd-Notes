# Stage 3 — Pass 5 Import Manifest

> [!warning] Restricted review workspace — SOD-Migration only. Import after all prior Pass 1–4 layers and Pass 1 Live Review fix.

**16 Markdown files:** 14 replacements; 2 new review/manifest records. Ten existing NPC profiles, one targeted PC relationship, five review/scope/register records. Zero new People, reference, journals, item, quest, mystery, place or organization records; no deletions or renames.

Baseline prerequisites in import order (archive SHA-256):
- `Grand Review Stage 3.zip`: `fcc1e977174b763b96a2fb315709698d8c0512c07c703a2d9463ed0857068cc6`
- `Grand_Review_Stage_3_Pass_1_Overlay.zip`: `87402be74bcaab8466f55416a69129efd30560da9613b31229ab294cc6513af5`
- `Grand_Review_Stage_3_Pass_1_Live_Review_Fix.zip`: `eac8c0eb5ffcbff6824f0db226dd6aa668a1c17ae4f66a953fe8c926bc97e5f9`
- `Grand_Review_Stage_3_Pass_2_Overlay.zip`: `cda8f5732f3f47bc2f257b10ab25944e3bcb64679ef3762e4cf65595f8b11349`
- `Grand_Review_Stage_3_Pass_3_Overlay.zip`: `436bcb61b153c4371da45ae05108175e8e1f9636f121201c88de673ac45ec293`
- `Grand_Review_Stage_3_Pass_4_Overlay.zip`: `75416980c8841f5cf2589a478c1d65db71aa9aa7ae9c83579ef2367fe8950ca8`

| Path | Action | Layered input SHA-256 (first 12) | Output SHA-256 (first 12) |
| --- | --- | --- | --- |
| `Campaigns/Sands of Desolation/The Party/BearCrest.md` | Replace | e2ad227c67fa | 6d3d52f760fa |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Character Continuity Register.md` | Replace | c74219e8f1f9 | 100275212f3a |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | Replace | b8bfbcb6e61d | 57310028e664 |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | Replace | 9fe4625cbe1c | 28d1d19ccf17 |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 3 - Pass 5 Review.md` | New | — | d648d643de9c |
| `Worlds/Astodan/People/Anyone.md` | Replace | eb021cbd1f51 | 9b6c087498ec |
| `Worlds/Astodan/People/Charles VII.md` | Replace | fbda668502f0 | 7ed3b2e65781 |
| `Worlds/Astodan/People/Everyone.md` | Replace | 743bd0f20600 | d4f95bee7d2b |
| `Worlds/Astodan/People/Evil Noisy Owlbear.md` | Replace | 41bda9eebff0 | 4d9b46bca883 |
| `Worlds/Astodan/People/Frank Hardwell.md` | Replace | f00e1efbfb8c | b84a5cec79e6 |
| `Worlds/Astodan/People/Jodie.md` | Replace | e7c9ac9dfa32 | 015bade6fdeb |
| `Worlds/Astodan/People/Nameless Tricorn Skeleton.md` | Replace | af0a4602ed38 | ee4a2aae6377 |
| `Worlds/Astodan/People/Quicky Licky.md` | Replace | faace8029c93 | 4e3307cd6676 |
| `Worlds/Astodan/People/The Curator.md` | Replace | 9f573eac4a0b | d0138af73a40 |
| `Worlds/Astodan/People/Zonk.md` | Replace | dee01dde6678 | fadae6c032a1 |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 3 - Pass 5 Import Manifest.md` | New | — | Self-reference (excluded from hash listing) |


## Static validation

- All changed YAML parsed. All ten status/attitude pairs match approved decisions; checkpoint, location, aliases, portraits, affiliation and dates remain unchanged. BearCrest's only metadata change is the approved relationship; its other metadata and body are unchanged.
- Existing Markdown dashboard code blocks retained exactly after newline normalization. All newly added wiki-link destinations checked, including exact qualified paths. Existing pre-overlay unresolved links are not claimed repaired.
- Luz and Quintex identity/reference classifications and content unchanged. Session 87 already records named gladiators; original one-shot record and source archives are unchanged. The owner-approved exclusion is recorded in scope and continuity registers; no broader one-shot integration.
- No added People notes, individual creature notes or Bestiary entries. No source, journal, quest, mystery, item, place, organization or schema changes.
- ZIP CRC and exact manifest path set verified; relative vault-root paths. Local Obsidian and Git verification requires owner Live Review.
