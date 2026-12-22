# Batch 01 - Reconstruction Record

> **Restricted reconstruction material.** Contains historical reviews, source snapshots and potentially private player/DM knowledge. Not shared character knowledge; exclude from player-facing exports. Historical numbers, claims and decisions are preserved as recorded; later corrections may supersede earlier reviews.

Consolidated from 2 files. Original filenames and exact bytes are retained in `Historical Archives/Original Batch Documentation.zip` (paths relative to the vault root). Review headings are nested for navigation; active evidence links are redirected. Source snapshots are displayed as literal text, not active campaign notes.

## Contents

- [[#Source 01|SOD_Phase3_Batch1_Change_Review.md]]
- [[#Source 02|SOD_Phase3_Batch1_Final_Closeout.md]]

---

## Source 01

**Original file:** `Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch1_Change_Review.md`

### Sands of Desolation — Phase 3 / Batch 1 Reconstruction Review

> **ARCHIVAL NOTE (added after final review):** This is the **initial Batch 1 reconstruction/import review**, not the final as-built record. Later player review changed quest statuses, NPC metadata, item/creature references, six-mystery coverage, related-quest filters and chronology details. See [[Reconstruction/Sands of Desolation/Batch Records/Batch 01 - Reconstruction Record#Source 02|Batch 1 Final Closeout]] for the reviewed state and Batch 2 handoff. Original descriptions below remain as an audit of the initial package, not current instructions to reimport it.

**Working scope:** Session 1 (2024-09-21), Session 2 (2024-09-28), Session 2.5 (tentative 2024-09-30), Session 3 (2024-10-05). Prepared from the three archives supplied November 5, 2026.

#### Sources actually used

- Historical Obsidian journals: `It Begins....md`, `On Death's Door.md`, `Prison Scheming.md`, `Happy Hunger Games!.md`.
- `Reconstruction/Sands of Desolation/Sources/Old Original Notes - Diane and Weary Quest - Google Docs.pdf`, especially physical PDF pp. **26–30**; those pages run *backward* through sessions and have text that straddles page boundaries.
- B01 `Recording (transcribed on 04-Nov-2026 18-03-37).txt` and `.srt` (~3:41:13): **Session 2**, opening with a firsthand **DM recap of Session 1**. Earlier transcriptions from October 20 and 28 are alternate outputs of the same recording, **not other recordings**.
- B02 `Recording 2 (transcribed on 04-Nov-2026 13-07-59).txt` and `.srt` (~36:57): Session 3, part 1.
- B03 `Recording 3 (transcribed on 04-Nov-2026 13-27-14).txt` and `.srt` (~1:32:31): Session 3, part 2.
- Phase 2 master crosswalk and per-batch evidence ledgers for candidate mapping; Phase 3 Batch 0 review for pre-Session-1 continuity.
- Zach's photographic notes were inventoried but **do not include a Session 1–3 match in the crosswalk**; not used to imply extra evidence.

#### Critical chronology decisions

| Session | Evidence level | Decision |
|---|---|---|
| 1 | Historical journal + original PDF + DM recap in Session 2 audio | Reconstruct, clearly label that **no live Session 1 recording** is available. |
| 2 | Live B01 audio + journal + original PDF | Detailed scene reconstruction. Recording cuts off during capture fight; Session 3 recap confirms enslaved outcome. |
| 2.5 | Historical journal + original PDF; no associated audio | Keep sessionNum **2.5**. The PDF's “2.1” was flexible original numbering, not a separate session. |
| 3 | B02/B03 audio + journal + original PDF | The audio reaches the beginning of the arena battle. Susie's defeat and red lich/hydra events are preserved from **written historical notes** only. |

#### Date and in-game calendar

- Session 2.5 is dated **2024-09-30** at the player's request based on a **tentative recollection** that it took place two days after Session 2; the 2026 year was incorrect. Do not call September 30 independently confirmed.
- Game-world calendar dates are **not known**. Removed invalid `fc-date: {year: 0, month: 0, day: 0}` values from these four journals rather than assigning invented days; `fc-calendar` and `fc-category` remain. This parallels the Session 0 choice to omit `fc-date` without a known in-game date.

#### Important distinctions / things not silently resolved

1. **Rose and Pleasure:** Session 1 letter is signed “Pleasure”; the Session 3 masked woman is called “Rose” by Diane as a provisional nickname. The old PDF explicitly asks *Is she Pleasure?*; the journals and Pleasure's history now preserve that uncertainty. Do not merge the identities as settled.
2. **Billy and Arthur/Damien:** Billy shares familiar eyes/clothing, gives warnings and a lockpick, and may be disguised. Identity is **not** established as fact.
3. **Falatir's loved one and the shadowy figure:** early evidence shows an important pale woman and a mysterious figure; descriptions like “the Fox” are not treated as confirmed identification in the Session 1 log.
4. **Ingrail's current status:** existing NPC metadata reflects the much later campaign. The new historical note section records only his behavior as seen in Sessions 2–3; existing global status and other future facts were not rewritten.
5. **Drax:** helpful in the Session 3 encounter; do not backdate later NPC attitude, affiliations or events into this first appearance.
6. **Arena:** sources for Susie's defeat and the lich/hydra moment are the historic notes, not B03 audio. More details may become available from the opening recap of Session 4, which was intentionally **not** provided in this batch.
7. **No invented treasure:** the notes only mention specific recovered/restored items (Weary's bloodwell vial and a lockpick, Thornwick's belt, Drax's insignia); they do not assume all confiscated belongings were returned.
8. **Session 0 cleanup:** the obsolete `Sands of Desolation - Before Session 1.md` was removed manually by the player, and its incoming links were updated in the earlier cleanup. This package **does not resurrect the deleted file**.

#### What is in the import ZIP

- Four reconstructed existing session journals, **preserving original filenames**, Obsidian infobox organization, frontmatter types, campaign/world mapping, and `sessionNum` values.
- Ten existing Astodan people/place notes get **dated Campaign History & Knowledge entries only**, without changing v2 macros or current metadata.
- Three existing quest notes gain historical assignment/developments without changing their current completion statuses or old progression checkboxes.
- Two new unresolved mystery notes track the identity of **Billy** and **Rose** as genuinely unconfirmed, with first-discovery sessions and evidence provenance.
- This report is included as `Reconstruction/Phase 3/SOD_Phase3_Batch1_Change_Review.md` for the long-term historical evidence audit.
- Nothing outside that list was changed; no photographs, PDFs, recordings, ledgers, other sessions, user macros, or Obsidian workspace settings were overwritten.

#### Suggested manual import / verification

1. Extract `SOD_Phase3_Batch1_Reconstruction_Overwrite.zip` into the vault root on **SOD-Migration**, allowing the same-named Markdown notes to overwrite. Verify that the archive does not contain the deleted pre-Session-1 reference.
2. Review the SourceTree diff before committing. Expect four session journal rewrites, ten world note history updates, three quest updates, two new mystery notes, and one new Batch 1 review note.
3. Open Sessions 1, 2, 2.5, and 3 in Obsidian; verify the infobox, Session 0 and other prior-session links, and that Session 2.5 still says **09-30-2024**.
4. Spot-check the **Rose/Pleasure** and **Billy/Arthur** uncertainties in their new mystery notes; correct as later in-game evidence becomes available.
5. Keep all original source archives intact; this package is an editable historical reconstruction, not a replacement for evidence.

#### Recommended second-pass questions

- Do you remember whether the Rose-masked woman actually introduced herself as Pleasure during Session 3, or was this identification made much later?
- Do you recall the name of Charles's minotaur character? The early transcript clearly identifies him as a minotaur but does not reliably give the character name.
- Should the term **bloodwell vial** be capitalized or linked to an existing item note? The audio identifies the item, but its exact custom properties aren't established.

**Confidence policy:** High = directly spoken in a relevant recording or repeated in multiple early sources; Medium = original notebook only or an audio recap; Tentative = player's retrospective timing, theory, or incomplete name; unverified = no contemporaneous basis.



---

## Source 02

**Original file:** `Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch1_Final_Closeout.md`

### Sands of Desolation - Phase 3 / Batch 1 Final Closeout

> **Status:** Historical content reviewed through the end of Session 3 (including Session 0 and interlude 2.5). **Ready for commit on `SOD-Migration`** following the player's final SourceTree check; this note does **not** assert that a commit or merge to Production has already happened. Review completed November 5, 2026.
>
> **Read this for the final state.** [[Reconstruction/Sands of Desolation/Batch Records/Batch 01 - Reconstruction Record#Source 01|Batch 1 Change Review]] documents the **initial reconstruction package**, not the numerous subsequent review corrections. This closeout supersedes its proposed metadata and unresolved initial-review questions where they differ.

#### Reconstructed timeline and source boundaries

| Journal | Working real-world date | Principal evidence | Key caveat |
|---|---|---|---|
| [[Campaigns/Sands of Desolation/Session Journal/Session 0|Session 0]] | No event date established | Original pre-campaign notes, character references, player clarifications | Historical starting context, not proof of a live Session 0 meeting |
| [[Campaigns/Sands of Desolation/Session Journal/It Begins....|Session 1]] | 2024-09-21 | Original journal, Google Docs, **DM recap at the beginning of B01** | No confirmed live Session 1 audio |
| [[Campaigns/Sands of Desolation/Session Journal/On Death's Door|Session 2]] | 2024-09-28 | B01 TXT/SRT plus written sources | Recording ends before all capture events; player's recollection clarifies Diane's surrender |
| [[Campaigns/Sands of Desolation/Session Journal/Prison Scheming|Session 2.5]] | **2024-09-30, tentative** | Historical journal, original Google Docs, player recollection | Google Docs labels the flexible interlude '2.1'; old vault's **2026-09-30** was erroneous; no independent recording confirmed |
| [[Campaigns/Sands of Desolation/Session Journal/Happy Hunger Games!|Session 3]] | 2024-10-05 | B02 and B03 TXT/SRT plus written sources | Audio ends before all arena events described in original journal; revisit against B04 Session 4 recap |

**Recording mapping:** B01 = Session 2 (with Session 1 recap); B02 + B03 = Session 3. Session 1 and Session 2.5 have no independently identified live recording. B01 November 4, 2026 transcription is the primary text; October 20/28 transcriptions are alternate interpretations of the *same* recording. The B batch's original ordinal identifiers remain unchanged.

**Other preserved sources:** [[SOD_Phase_2_Master_Session_Evidence_Crosswalk|Phase 2 Master Crosswalk]], [[SOD_Phase_2_Batch_B_Recording_Evidence_Ledger|Batch B Recording Ledger]], [[SOD_Phase_2_Zach_Notes_Evidence_Index|Zach Notes Evidence Index]], and the original Google Docs PDF in `Reconstruction/Sands of Desolation/Sources`. The Phase 2 documents are historical evidence snapshots. Their old **2026** Session 2.5 date describes an earlier *unfixed* journal state and is superseded by the tentative correction above; do not alter the original source or pretend this date was independently verified.

#### Important decisions reached during review

- **Diane's surrender:** After the others fell, Diane negotiated an agreement that they would live if she surrendered; Duke Ingrail accepted. Player recollection supports this nuance beyond the recorded fight's endpoint.
- **Drax:** The Session 3 encounter presented him as a helpful red dragonborn called Drax the Founder. His later dragon identity and the Mechanical Wonders connection were *not* known then. The dragon-pierced-by-a-sword insignia was intended, by tentative player recollection, to help Diane find him again. The **Dwarven Forge is a place he said he could be found**, not confirmed `home`.
- **Xerac:** His name was known in Session 3; 'Lich Diddy' is a joking OOC nickname. The old 'Sevrath' in legacy worldbuilding is **probably a transcription/note-taking mistake**, not evidence of a second lich. His control of the Hallowed Bastion is a later-revealed relationship and must not be inserted as known during Session 3.
- **Rose and Pleasure:** Keep separate as known identities at this checkpoint. The proposed connection is an unresolved question, not a fact.
- **Billy:** His identity remains unresolved. Do not use the later Arthur/Damien information to disclose it. The character known to the early party is **Arthur Morgan**; link display name **Arthur**, even where the note retains archival aliases for later links.
- **Falatir:** At this point the party knows only of his search for an important pale, white-haired woman and a mysterious shadowy figure. His wife's soul fragments and resurrection goal are **retrospective player knowledge**, not established public Session 1 disclosure; keep in OOC provenance until the timeline supports disclosure.
- **Queen Isabel/Biara:** Session 1 quest assignment was by Queen Isabel as understood then. Later impersonation or leadership revelations were not known at the opening; the timing of the substitution has not been established.
- **Weary's family:** Disappearance remains unresolved in the starting-era story; do not apply its much later answer retrospectively.
- **Session knowledge:** Frontmatter `status`, `attitude`, `statusAsOf`, `location`, and analogous Place/Quest metadata represent the latest *reconstructed* checkpoint, not the original archive's much later state. Preserve later facts only with a clear chronological distinction or OOC/provenance section.

#### Content and system at the Session 3 checkpoint

- **Session journals:** Session 0, 1, 2, 2.5, and 3 reviewed. The obsolete `Sands of Desolation - Before Session 1.md` was deleted and incoming links redirected to Session 0.
- **People and Places:** Rose (Masked Woman), Joey, and Ingrail's Estate gained separate notes. Known `home`, `origin`, `location`, `affiliations`, `relationships`, `parentLocation`, and attitudes were checked; unverified fields remain unasserted. The world is **Astodan**; **Astofen** is the elven kingdom; **The Grand Eye** is a continent. Do not confuse Astodan with the legacy map name/spelling 'Astrodan'.
- **Guide:** Added significant encounter references for Basilisk, Manticore, and Chimera and magic-item references for Astral Shard and Amulet of the Devout (+2). Existing spell references, including Mordenkainen's Private Sanctum, are linked when present. Susie the Desecrator lacks a verified custom stat block; no mechanics have been invented. Hydra reference may still need a Guide check.
- **Quests:** **3 Active** (the two Queen Isabel relic investigations and Escape from Ingrail); **1 Completed** (Setup Quest); **9 Undiscovered** (later quests retained but hidden). Escape from Ingrail is the current Main Quest. Quest numbers and priority gaps are intentionally unchanged. The pre-migration states of future quests are retained in `reconstructionOriginalStatus`. **Do not use the Active/Completed Meta Bind toggle while a quest is Undiscovered.**
- **Mysteries:** **6 Unresolved**: Weary's missing family, the Necrotic Spires, Havoc's fate, Billy's identity, Rose's identity, and Falatir's search. Their Dataview sections now show journal references, status-filtered related quests, and associated People/Places; they do not assert that every reference is a novel discovery. No free-standing retroactive Theory notes were invented.
- **Reverse links:** Related Quests queries in reviewed campaign and Astodan notes were updated to exclude `Undiscovered` quests. Corresponding **shared templates** should receive the same filter separately through the `Developments` branch before subsequent new notes are created.
- **Presentation:** Use `[[folder/path/Note|Readable Name]]` for path-qualified wikilinks. Keep OOC reconstruction provenance in collapsible sections, and retain source ledgers/provenance after eventual Production integration.

#### Final quality control and known limits

The final validation used `Quality Check.zip` plus the supplied Guide and other assets, then produced the importable `SOD_Batch1_Final_QC_Combined_Manual_Overwrite.zip`. YAML, affected DataviewJS syntax, relevant early-session/mystery wikilinks, and ZIP integrity were checked. The player visually confirmed the Rose mystery's **People (5) / Places (2)** after restarting Obsidian. Initial quest-status and related-mystery display mismatches were stale Obsidian/Dataview metadata; **restart Obsidian before changing correct source notes** if this recurs.

Final touchups include Session 3's Dwarven Forge wording, current-checkpoint summaries for Arthur/Falatir/Drax, the Astodan spelling in The Grand Eye metadata, and `Undiscovered` filtering in 80 Related Quests views. The final patch was prepared and the player reported the reviewed notes looked good while beginning the commit. Verify the actual Git commit in SourceTree locally; this archive cannot establish that it completed.

**Nonblocking follow-ups:** Existing later-session archive links and metadata have not been broadly rewritten; handle when each later batch is reconstructed. Keep the original recordings, PDF, Zach photos, evidence indexes, and crosswalks unchanged. Temporary imports, diagnostic notes, and intermediate patches are not enduring source evidence.

#### Batch 2 handoff (Sessions 4-6)

| Session | Phase 2 starting audio candidates | Caveat |
|---|---|---|
| 4 | B04, B06, B07, potentially B08 | B04 begins with a recap of late Session 3 events. B05 is about one minute of unreliable OOC material; B08 may cross the 4/5 boundary. |
| 5 | B08? | Session 5 action may not be captured; the major Gideon combat is not independently proven to be on the available audio. |
| 6 | B09, B10 | High-confidence post-Gideon/tower aftermath, camp and transition toward Dwarven Forge territory. |

- Use current `SOD-Migration` Campaign and Worlds files **after** Batch 1 changes, the Session 4-6 transcripts (TXT and SRT), and the unchanged Phase 2 crosswalk/ledgers. Work in a separate Batch 2 chat.
- Reinspect B04's recap for the late Session 3 arena conclusion, but attribute any supplement as a **Session 4 recap** and revise Session 3 only if new evidence warrants it.
- B06's Phase 2 ledger says 'Sevrath' in the lich-pact summary, while the player now believes that name was a mistaken rendering of **Xerac**. Recheck the transcript/context and **do not** create a separate Sevrath NPC without evidence.
- Keep the identities of Rose/Pleasure and Billy, Drax's nature, Xerac's leadership, Falatir's family goal, and Biara's later role strictly chronological.
- Carry forward the flow: reconstruct journals -> review People/Places and current metadata -> advance quests and mysteries -> verify significant creature/item/spell references -> final QC -> archive source decisions -> commit.

**Boundary:** This closes the Batch 1 *review*, not the overall Sands of Desolation reconstruction project, nor the eventual merge to Production.


