# Batch 02 - Reconstruction Record

> **Restricted reconstruction material.** Contains historical reviews, source snapshots and potentially private player/DM knowledge. Not shared character knowledge; exclude from player-facing exports. Historical numbers, claims and decisions are preserved as recorded; later corrections may supersede earlier reviews.

Consolidated from 10 files. Original filenames and exact bytes are retained in `Historical Archives/Original Batch Documentation.zip` (paths relative to the vault root). Review headings are nested for navigation; active evidence links are redirected. Source snapshots are displayed as literal text, not active campaign notes.

## Contents

- [[#Source 01|Batch 2 - Ingrail Review.md]]
- [[#Source 02|SOD_Phase3_Batch2_Dwarven_Forge_Place_Review.md]]
- [[#Source 03|SOD_Phase3_Batch2_Hallowed_Bastion_Gilded_Lands_Review.md]]
- [[#Source 04|SOD_Phase3_Batch2_Initial_Change_Review.md]]
- [[#Source 05|SOD_Phase3_Batch2_Mysteries_Theories_Review.md]]
- [[#Source 06|SOD_Phase3_Batch2_Party_Member_Review.md]]
- [[#Source 07|SOD_Phase3_Batch2_Party_Metadata_Audit.md]]
- [[#Source 08|SOD_Phase3_Batch2_Towers_Place_Review.md]]
- [[#Source 09|SOD_Batch2_Quest_Worldbuilding_Review.md]]
- [[#Source 10|SOD_Phase3_Batch2_Final_Closeout.md]]

---

## Source 01

**Original file:** `Reconstruction/Sands of Desolation/Phase 3/Batch 2 - Ingrail Review.md`

### Sands of Desolation - Duke Ingrail historical correction

**Review checkpoint:** Batch 2 People worldbuilding, November 8, 2026.  
**Baseline:** `Catch Up.zip`. This is an **incremental** patch, not the cumulative NPC review patch.

#### Confirmed

- Duke Ingrail was killed. The player confirmed this during Batch 2 People review.
- Change `Worlds/Astodan/People/Duke Ingrail.md` `status` from `Alive` to `Dead`.
- Preserve `statusAsOf: "[[Happy Hunger Games!]]"` as his last documented personal appearance in Session 3; his death is known retrospectively by the beginning of Session 4.
- The Session 4 recording B04 includes Xerac's discussion of the death of his supplier of bodies, consistent with Ingrail's death but not a precise timestamp or account of the killing.

#### Still uncertain

- The player **thinks Arthur killed Ingrail, possibly disguised as Billy**, but is not fully certain. Neither the killer's identity nor the disguise is independently verified by the source recordings.
- Do **not** mark `Who Is Billy` resolved, write `Arthur = Billy` as a fact, or add a confirmed Arthur/Ingrail relationship to public frontmatter.
- Keep the exact death mechanism and timing undetermined.

#### Files modified

1. `Worlds/Astodan/People/Duke Ingrail.md` - status and dated historical account.
2. `Campaigns/Sands of Desolation/Mysteries/Who Is Billy.md` - an OOC/provenance addendum only; public mystery/status unchanged.

#### Import safety

Apply this ZIP **after** or alongside the separate `Batch2_NPC_Worldbuilding_Review.zip`. These patches do not overlap. No Gideon note, previously reviewed journal, or Guide note is included. This is a working NPC-worldbuilding update, not Batch 2 final closeout.



---

## Source 02

**Original file:** `Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch2_Dwarven_Forge_Place_Review.md`

### Batch 2 Places — Dwarven Forge review

#### Evidence
Latest vault snapshot (`Catch Up.zip`) and player-reviewed Sessions 3, 4, and 6, including B09/B10 arrival evidence.

#### Proposed changes
- Expanded the previously empty Description with the domain's craft/trade character and its position beyond the Gilded Lands.
- Clarified Drax's Session 3 invitation: **possible contact**, not proven resident or hometown.
- Included the Session 4 approach near the border and the Session 6 crossing, unnamed cave camp, and arrival.
- Kept the cave as a journal event rather than inventing a separate Place note.
- Retained all existing metadata other than `summary` and preserved the infobox, DataviewJS, and OOC section.
- Updated the tower link to the player's newly renamed `[[Tower of Icarus]]` note.

#### Verify later / deliberately not assumed
- `locationType: Kingdom` is carried forward from historical notes; the early recordings establish a domain/region but not an independently verified political structure. Do not silently change to Kingdom or City (or vice versa) until stronger evidence arrives.
- The party did **not** meet Drax or reach a named settlement by the end of Session 6.
- `status: Unknown` and `attitude: Unknown` are retained rather than inferring friendliness from the presence of craftspeople.

#### Status
Proposed for user review. Next: Hallowed Bastion and Gilded Lands. The package does not touch the recently renamed Tower of Icarus or any NPCs/party members.



---

## Source 03

**Original file:** `Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch2_Hallowed_Bastion_Gilded_Lands_Review.md`

### Sands of Desolation — Phase 3 Batch 2 Places review
#### Hallowed Bastion and Gilded Lands

**Status:** Proposed for player review, not yet included in a final Batch 2 closeout.  
**Baseline:** `Catch Up.zip` (the latest provided vault snapshot), supplemented by the player-approved reconstructed Session 1–6 journals. This patch does **not** replace or rename `Tower of Icarus.md`, which the user renamed inside Obsidian after that snapshot.

##### Hallowed Bastion
- Expanded its previously empty description using the recorded pale stone, purple roofs, burial routes, will-o'-wisps, and underground Blood Games arena.
- Replaced the terse Session 2–3 bullets with a chronological Session 2–4 account including the aftermath of the arena, Falatir's contract with Xerac, and the party's departure at dawn with Grayson, Krieg, and Cain.
- Updated `statusAsOf` from `[[On Death's Door]]` (Session 2) to `[[We Give a Celestial a Piss Kink]]` (Session 4).
- Preserved `status: Active`, `attitude: Unhelpful`, `locationType: Large Town`, and `parentLocation: [[Gilded Lands]]`. The Session 4 description of the site as *crumbling* does not prove its final destruction or that Xerac owns or rules it.

##### Gilded Lands
- Replaced the colloquial summary with a concise description of the slaveholding kingdom, class inequality, and prejudice toward tieflings and other nonhuman travelers.
- Expanded the previously empty description using Session 1–2 evidence (Grand Exchange, Ingrail's Estate, borderland countryside).
- Added Session 4's journey through the kingdom's outskirts to the concealed towers and Session 6's travel beyond its border toward Dwarven Forge. No political changes are inferred.
- Updated `statusAsOf` from `[[Happy Hunger Games!]]` (Session 3) to `[[A Second Session has Hit the Towers]]` (Session 6), the latest session in this batch documenting their departure.
- Preserved `status: Active`, `attitude: Unhelpful`, `locationType: Kingdom`, `parentLocation: [[The Grand Eye]]`, and `mapmarker: Region/Nature`. No change to current geopolitical classification is asserted.
- All references to the tower's historical plural name now resolve to `[[Tower of Icarus|Towers of Icarus]]`, consistent with the user's verified Obsidian rename. Its exact location relative to the kingdom border remains unconfirmed.

##### Evidence and chronology safeguards
- The hydra's defeat and the lich's involvement are corroborated by the historical Session 3 notes and the DM's Session 4 recap, not fully preserved by Session 3's recording.
- Xerac's claim of being confined in the Bastion for centuries is recorded as his statement, not a verified fact.
- The rose-masked woman offered *conditional* passage; her identity is not assumed.
- Neither the party's crossing of the Gilded Lands border nor Gideon's presumed fate proves a change in either location's political status.
- No new settlement, government, ownership, map coordinate, or cross-campaign spoiler has been invented.
- Original frontmatter was retained except for `summary` and `statusAsOf`; all eight DataviewJS blocks per note and original callouts remain byte-equivalent to the baseline.

##### Import guidance
Import these two Markdown files into `Worlds/Astodan/Places/` in `SOD-Migration`, allowing them to replace only the corresponding files. The change-review document is written into `Reconstruction/Phase 3/` for traceability. Do **not** use this patch to overwrite the user-renamed `Tower of Icarus.md` or the reviewed Dwarven Forge note. Before committing, confirm metadata and links inside Obsidian. If Dataview displays stale metadata after import, fully restart Obsidian before debugging the notes.

##### Remaining Batch 2 worldbuilding stages
Places: complete upon player approval of these two notes (and previously reviewed Tower of Icarus and Dwarven Forge). Next: Quests and Mysteries, followed by cross-linking, historical QC, consolidated closeout, and commit.



---

## Source 04

**Original file:** `Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch2_Initial_Change_Review.md`

### Sands of Desolation — Phase 3 / Batch 2 Initial Reconstruction Review

> **DRAFT FOR PLAYER REVIEW — NOT A FINAL CLOSEOUT.** Prepared from the supplied current vault, reconstruction archive, original Google Docs PDF, B04–B10 TXT/SRT and the Guide. Import on `SOD-Migration` only after reviewing the decisions below. This ZIP contains only intended additions/overwrites, not the full source vault.

#### Files and coverage

- Three reconstructed journals: Sessions 4, 5, 6. All existing filenames are preserved; Session 4 includes the first player-review revisions.
- Character/NPC updates: Grayson, Xerac, Gideon, The Fox, and the note currently called `Lunatir`; new party pages for **Cain** and **Krieg**. Added `startingLevel: 9` to the new companion notes.
- Places updated: Towers of Icarus and Dwarven Forge. A campaign-neutral Glabrezu Bestiary rules/statblock entry is included.
- Quest advances: Escape from Ingrail **Completed**; Towers relic mission still **Active pending report/verification**; Caldera mission remains **Active**.
- Mysteries: Falatir's Search enriched; new mysteries **The Hemisphere of Gideon** and **The Golden Eye of Icarus**. All six pre-existing mysteries are preserved; only Falatir's Search is edited here. Their existing statuses remain unchanged.

#### Original source hierarchy

1. B04 DM recap of the end of the Session 3 arena; B04 live dialogue through the first half of the lich bargaining.
2. B06 continued lich contract and introductions, departure, veil dispelling, wild-surge Glabrezu combat beginning.
3. B07 approach, first Radiant Idol investigation, urination incident, and first combat round.
4. B08 defeat/aftermath of first idol, second idol and eye, entrance to Gideon's chamber. **Boundary between Sessions 4 and 5 is unproven**; narrative bridge assigned provisionally to Session 5.
5. Historical Session 5 original journal + Google Doc for Gideon's introduction, AC/magic resistance, and combat initiation. **No complete Gideon battle is on the supplied recordings.**
6. B09 after Gideon, hemisphere, rebuilding towers, aerial escape and cave camp.
7. B10 Fox, token, Arthur's confidences, Diane's vision, Weary's Lunitari vision, entry into Dwarven Forge territory.
8. B05 is short OOC talk; do not count as a separate substantive session. Google Docs PDF: Session 6 pp. 23–24, Session 5 pp. 24–25 and Session 4 pp. 25–26 (document is reverse chronological).

#### Important historical corrections

- **Urination incident:** B07 records Arthur and Cain urinating on/around the pedestal and invisible idol, while Diane physically restrains Weary from joining. The original journal's statement that *Weary peed on the idol* should not become fact.
- **Falatir:** B04/B06 show him signing the lich's after-death soul-service contract and obtaining a second card via shard fusion. Talk about his dead wife and reunion goals was in mixed OOC dialogue and should not be retroactively inserted as public in-character knowledge. The Fox's follow-up is private to Falatir.
- **Lich naming:** B06 speech recognizer produces `Severac`; older written source gives `Sevrath`. Batch 1 establishes **Xerac** as the intended character. Do not create a second lich from this mismatch. The speech is not crystal clear; review with the player if needed.
- **Other names:** `Krieg` is clearly spelled by players in B06, rather than `Kreig`. B10's DM explicitly spells **Lunitari** aloud (L-U-N-I-T-A-R-I), while the current vault filename is `Lunatir.md`; this patch deliberately preserves the filename/links but adds aliases and uses correct visible spelling.
- **Gideon:** The historical Session 6 journal credits Thornwick with removing the hemisphere. No recording captures that exact attack. Gideon's `Dead` status is retained from the historical note, qualified by that source.
- **Radiant Idols:** Two prisoners appear in sequence, with the first fought. The surviving second idol works on stabilizing/rebuilding the central tower; it does not attack during B09. There are no dedicated creature entries in the Guide supplied.
- **Arthur/Thornwick:** The secret that Arthur is disguising himself was given privately to Thornwick at camp, not to Diane and the wider party. Do not insert his eventual true identity.
- **Diane:** A traumatic vision of her childhood village destruction includes her mother's death and father's rescue. This is a recalled/vision scene, not another external attack at camp.
- **Lunitari:** Weary's neutral surge attracts a **neutral patron's influence**; it is not proof he worshipped this goddess before Session 6. His scene was private, not shared party exposition.
- **Towers:** From three separate spires to one stable central spire; vegetation starts recovering but the original audio says that full recovery will be slow.

#### Session 4 player-review updates (2026-11-06)

- **Player confirmation:** Everyone in the Session 4 party was **level 9**. This was remembered retrospectively, not stated in the audio. Session 4 journal now records the party level. Newly introduced Cain, Krieg and Grayson have `startingLevel: 9`; `level` stays null, because that field can represent the latest/current character sheet, not solely historical Session 4 level. Diane and Weary already have `startingLevel: 9`, while Falatir, Arthur and Thornwick already have `level: 9` in the provided snapshot.
- **Spell links:** Verified existing notes in the supplied Guide and linked **Dispel Magic**, **Faerie Fire**, and **Lesser Restoration** in Session 4.
- **Diva/deva wording:** The recording transcribes both homophonic forms. Player suspects **"diva"** was intended; the journal now quotes it as informal speech without asserting that the figure was a D&D deva. Actual revealed name: **Radiant Idol**.
- **Glabrezu:** Added a campaign-neutral Glabrezu mechanics note under `The Wanderer's Guide to the Multiverse/Bestiary/Glabrezu.md`, with a 2014 SRD 5.1 inline Fantasy Statblocks entry. Session 4 keeps only its link and encounter description.
- **Cain:** Player recalls that Cain's player attended infrequently later; this does not alter Cain's documented Session 4 participation or assert a later departure date.
- **Session 4 journal:** Approved in principle by player, with the above targeted corrections. Session 5 and Session 6 were subsequently approved with targeted updates.

#### Decisions needing player review

1. Confirm the intended **Session 4 vs 5 boundary** for B08; the historic S5 journal begins after the first idol incident, while B08 begins just after the idol is killed.
2. **Late Session 3 addendum:** B04 DM recap **explicitly says the party fought Susie, a manticore, and a chimera** and a hydra was immediately killed by Xerac. OOC party discussion also says **Charles's minotaur died in that fight**, and dialogue implies Ingrail had been killed. These are retrospective evidence, not surviving Session 3 audio; decide whether to add this confirmed recap and OOC death note to Session 3. This patch leaves Session 3 untouched.
3. Does the party consider the **Towers relic mission completed upon retrieval**, or only upon delivering/reporting it to Queen Isabel? The draft conservatively leaves it Active after artifact recovery.
4. Approve the **Lunatir → Lunitari Obsidian rename** later; no physical rename is included in this ZIP.
5. Confirm whether Cain and Krieg should remain dedicated **Party Member** pages. Their given roles are directly from B06, but precise classes and some names/visual details are not verified.
6. Consider whether the hemisphere and golden eye merit permanent **Mystery** records, or whether either should remain only journal questions.

#### Safety and import

Extract ZIP to the **vault root** on `SOD-Migration`, after checking SourceTree is clean. This overwrites 3 session journals, selected entity/quest/metadata pages and adds new party/mystery notes; it does **not** touch original recordings, Phase 2 ledgers, handwritten photographs, the Google Docs PDF, or unrelated sessions. Compare the file list first and review in Obsidian before committing.

If a Dataview view seems wrong despite correct frontmatter, **fully restart Obsidian first** before changing queries or metadata. This has been a recurring cache issue, not a need to rewrite properly formed notes. Once reviewed, produce a Batch 2 final closeout and update the reconstruction status tracker.

#### Session 5 player-review updates (2026-11-06)

- **Creature link:** Added a Radiant Idol rules/statblock note based on *Eberron: Rising from the Last War* (2019), p. 308; linked the creature in Sessions 4, 5, and 6. The Guide note contains no Astodan or Sands of Desolation history.
- **Spell link:** Linked *Mage Hand* in Session 5 to the existing Guide note.
- **Thornwick's recovery:** Player directly confirms that Thornwick passed a **Strength check** to tear the hemisphere from Gideon's chest in the final stretch of the Session 5 fight. The original Session 6 journal names Thornwick and inspiration; the supplied B08-B09 recordings omit the actual battle. Session 5 now documents the confirmed action, while Session 6 keeps the aftermath. Gideon's precise state immediately after extraction remains unknown from the missing audio.
- **Eye/Gideon hypothesis:** The player suspects the moving golden eye belonged to / was operated by Gideon. That is plausible from its position and behavior but **not explicitly confirmed**. Logged as a new separate `Player Knowledge & Theories` note, referenced from the existing mystery. Mystery remains Unresolved; no assertion of in-world knowledge.
- **Review status:** Session 5 was approved by the player, with the targeted corrections incorporated.

#### Session 6 player-review updates (2026-11-06)

- **Spell links:** Linked the two previously unlinked spell mentions, *Vortex Warp* and *Polymorph*, to their existing Guide entries. *Nystul's Magic Aura* and *Mordenkainen's Private Sanctum* were already linked and verified.
- **Lunitari spelling:** The player acknowledged the DM's B10 spelling **Lunitari**, noting that they had previously called her *Lunatir* for many sessions. For safe import, the physical world note filename remains `Lunatir.md`, while the note's visible heading and session journal display **Lunitari**. Rename inside Obsidian with automatic link updates when ready, rather than moving it blindly via ZIP.
- **Review status:** Session 6 approved by player, with only spell-link improvements requested. Sessions 4-6 have now had their first player-review pass; Batch 2 closeout and the outstanding source-boundary/quest decisions remain separate.

#### Guide / Campaign Separation (player clarification, November 6, 2026)

- **Guide scope:** `The Wanderer's Guide to the Multiverse` is a **campaign-neutral mechanics reference**, not a repository for encounter lore or Astodan historical details.
- **Glabrezu:** Replaced the earlier campaign-lore placeholder with 2014 D&D 5e SRD 5.1 mechanics, with an inline Fantasy Statblocks-compatible statblock.
- **Radiant Idol:** Replaced the campaign-lore placeholder with a concise paraphrased mechanical entry and inline Fantasy Statblocks-compatible statblock from *Eberron: Rising from the Last War* (2019), p. 308. This creature is not in SRD 5.1.
- Session journals and any appropriate Astodan world notes retain campaign-specific facts; the creature references in Sessions 4–6 continue pointing to the two Guide files.
- No other Batch 2 entries were changed in this correction.



---

## Source 05

**Original file:** `Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch2_Mysteries_Theories_Review.md`

### Sands of Desolation — Phase 3 Batch 2 Mysteries & Theories Review

**Scope:** Reconstructed Sessions 4–6; historical knowledge cutoff at the end of Session 6. This is a proposal for review before final cross-linking and Batch 2 closeout.

#### Decisions already established

- **B08 belongs to Session 5 with high confidence** (player 2026-11-08 recollection plus contiguous narrative), not by independently dated metadata.
- **Towers relic quest Completed in Session 5**, when Thornwick removed the hemisphere from Gideon's chest. **The Hemisphere of Gideon remains Unresolved** because the artifact's nature/use has not been determined.
- **Gideon is Presumed Dead** in the user's newer NPC note. This patch never overwrites Gideon's note.
- The location is now **Tower of Icarus**; earlier phases use the display name *Towers of Icarus*.

#### Proposed revisions to existing trackers

1. **The Hemisphere of Gideon:** Keep `Unresolved`. Separate the Session 5 extraction from Session 6 concealment; explicitly link the Completed quest and update the Place link to singular.
2. **The Golden Eye of Icarus:** Keep `Unresolved`. Replace the obsolete B08 transition-uncertainty with its **high-confidence Session 5 assignment**. Do not identify the eye as Gideon's.
3. **Gideons Golden Eye Theory:** Keep `Unconfirmed` and `characterKnowledge: Unknown`. Apply the Tower rename, correct B08 chronology, and retain alternate explanations.
4. **Falatir's Search:** Keep `Unresolved`; add verified Xerac and Fox associations, the signed after-death bargain, and the two-shard private conversation. The deceased-wife/soul-restoration explanation remains **OOC** until an in-world disclosure is supported.
5. **Identity of the Rose-Masked Woman:** Keep `Unresolved`. Add Diane's Session 6 explanation to her companions, updating `lastSeen` to reflect disclosure, **not** confirming that Rose and Pleasure are the same person.

#### Proposed new mystery trackers

6. **The Fox's Token:** Two distinct private events in Session 6: the Fox's iron token with Falatir and the similar impression Thornwick recognized with sorrow. They are **not confirmed identical**, and the significance is unknown. No details from Waffles' pre-campaign history are presented as SOD party knowledge.
7. **The Corruption of the Tower of Icarus:** Why the celestial idols were imprisoned, how Gideon exercised judgment, what corrupted the three towers, and whether their transformation fully healed the site. No cause is invented. This is distinct from the **Hemisphere** mystery.

#### Existing mysteries that should NOT be modified yet

- **Who Is Billy:** The separately approved Duke Ingrail correction already records the tentative Arthur/Billy recollection in collapsed OOC provenance. The mystery remains Unresolved.
- **The Disappearance of Weary's Family:** No relevant new answer in Sessions 4–6.
- **What Became of Havoc:** No relevant new answer in Sessions 4–6.
- **The Necrotic Spires:** No new confirmed explanation in Sessions 4–6.

#### Questions we're deliberately NOT turning into additional mysteries now

- **Cain's brother:** Mentioned by Cain in Session 4 but not yet actively pursued; can become a tracker if a later session develops the lead.
- **The Fox's full agenda / Falatir's separate legal obligations:** Partly captured in Falatir's Search, the Fox's character note, and the new token mystery. Avoid duplicating tracking until evidence establishes a discrete investigation.
- **Lunitari's intentions:** The private encounter establishes her introduction, but neither broad party knowledge nor an independent investigation yet justifies a standalone new tracker.

#### Technical/import notes

- The package edits **five existing trackers** and proposes **two new mystery notes**; this review document is included for evidence provenance.
- The Meta-Bind infobox and all three DataviewJS blocks on the Mystery note scaffold are preserved; the Player Knowledge theory DVJS is preserved.
- No journal, quest, NPC, party or Place file is overwritten. **This is intentionally incremental** to protect newer user edits outside the last uploaded `Catch Up.zip`.
- `[[Tower of Icarus]]` assumes the Obsidian rename the user already confirmed; it isn't present in the earlier archived snapshot under that name.
- After import, verify Obsidian's metadata cache is refreshed before diagnosing missing reverse links. If views seem stale, fully close and restart Obsidian first.



---

## Source 06

**Original file:** `Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch2_Party_Member_Review.md`

### Sands of Desolation — Batch 2 Party Member Worldbuilding Review

**Scope:** Historical checkpoint of Sessions 4–6. Sources: `Catch Up.zip` Party Member notes, player-reviewed journals, player-confirmed Thornwick Strength check, and the B04–B10 transcript evidence already reconciled into the journals. **This is a proposed incremental patch for player review.**

#### Proposed updated notes

| Note | Newly documented | Guardrails |
| --- | --- | --- |
| Falatir | Xerac contract, shard/cards, private Fox encounter; relationships to Xerac and Fox | No public disclosure of wife/soul-shard motivation, no speculation on full bargain |
| Thornwick | Strength check that extracted hemisphere in S5; Fox token recognition and Arthur confidence in S6 | Token meaning unknown; private exchange not party-wide |
| Weary | Dispel Magic/Glabrezu in S4; hemisphere concealment, tower escape, neutral surge and private Lunitari in S6 | No invented patron abilities or party-wide knowledge |
| Diane | Idol inscription, golden eye, Dwarven Forge plan, childhood vision and prayer | Eye's controller unconfirmed; private vision carefully dated |
| Arthur Morgan | Confirmed idol encounter, tower escape and private disguise admission | No concealed identity or future alias interpretation |
| Cain | Confirmed interaction with imprisoned Radiant Idol | Brother unidentified; avoid assuming combat actions in missing Gideon battle |

#### Audited without changes

- **Grayson:** Existing introduction, warlock, staff/deck/imp reference and historical appearance are adequate. No named later action is strongly supported enough to add.
- **Krieg:** Current historical introduction and lack of later personalized evidence are accurately recorded. Preserve unknown class and background.

#### Notes on data fidelity

- All files use the existing `type: Creature`, `subtype: PC` frontmatter and preserve DataviewJS, infoboxes and the remaining content unchanged.
- Level-9 confirmation at Session 4 is already in the journal and `startingLevel` for the three newcomers. We did **not** overwrite later-character `level`, `status`, `statusAsOf`, or aliases just to represent the historical checkpoint.
- Existing `Lunatir.md` filename remains intact for compatibility; display name in S6 is **Lunitari**.
- Party Member relationship links are reciprocal historical relationships only where directly evidenced (Falatir-Xerac, Falatir-Fox, Weary-Lunitari). Formal ties to the Fox remain uncertain.
- This patch does **not** modify Gideon, the Fox, Xerac, Lunitari, or Duke Ingrail. The separate NPC review patches should be assessed against the user's latest local vault before applying, to preserve the manual `Presumed Dead` change.
- The approved Session 5 journal's OOC source note still contains older `B08 bridge candidate` language. User later strongly corroborated **B08 = Session 5**; update this wording in final QC before closeout.

#### Next in Phase 3 Batch 2

Player review of these character additions -> Places worldbuilding -> Quest/mystery and relationship reconciliation -> final historical QC and closeout -> git commit on `SOD-Migration`.



---

## Source 07

**Original file:** `Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch2_Party_Metadata_Audit.md`

### Phase 3 Batch 2 — Party Member metadata audit

**Source of truth:** The latest `Catch Up.zip`, the earlier `Batch2_Party_Worldbuilding_Review.zip` (not yet known to be imported), and the player-reviewed Session 4–6 journals. This package **supersedes** the earlier Party Member worldbuilding patch; do not import both afterward. No changes to files outside the Party Member review.

#### Verified

- The eight core Batch 2 Party Members (Diane, Weary, Arthur Morgan, Falatir, Thornwick, Cain, Grayson, Krieg) have `type: Creature`, `subtype: PC`, `campaign: Sands of Desolation`, and `world: Astodan`.
- Party session roster names and linked files exist. No alias paths need renaming.
- The prospective relationships (`Falatir` ↔ `Xerac`; `Falatir` ↔ `The Fox`; `Weary` ↔ `Lunatir` [display name Lunitari]) have correct `person`, `type`, and `certainty` YAML structure. We do not infer unseen or reciprocal ties.
- The available confirmed historical party level is **9 at Session 4**. `startingLevel: 9` is already on Diane, Weary, Cain, Grayson and Krieg; Arthur, Falatir and Thornwick have `level: 9`.
- `level` is the live-character reference displayed by their infobox; in several characters it remains blank in the current vault. Do **not** fill these with historically level-9 values unless a current-sheet level is verified, especially as SOD has continued long after Session 6.
- Preserve later-era metadata such as Arthur's `status: Missing` / `statusAsOf: [[On Death's Door]]` and Falatir's `statusAsOf` when doing historical retrospective notes. Don't leak later findings into session narratives.
- Preserve present null/unknown race, class, location and affiliation values rather than guess them.

#### Correction included in this patch

`Cain` and `Krieg` were individually confirmed in Session 4. The Session 5 and 6 rosters explicitly leave their attendance, especially during the missing Gideon battle and cave camp, uncertain. Their previous `statusAsOf: [[A Second Session has Hit the Towers]]` implied a more recent confirmed appearance than the evidence supports. Changed each to `[[We Give a Celestial a Piss Kink]]` and qualified their Sessions 5–6 history appropriately.

`Grayson` remains linked to Session 6: the journal confirms his presence at camp through dialogue.

#### Future follow-up, not a blocker

The Party Member infobox displays `level` rather than `startingLevel` (so blank `level` fields currently render blank). When the campaign catches up to live note maintenance, verify current character levels from sheets, and consider displaying `startingLevel` in a separate historical field if desired. No template changes or metadata schema inventions in this pass.

#### Next pass

Places: Towers of Icarus, Dwarven Forge, Hallowed Bastion and nearby geography; then Quests/Mysteries, final QC and closeout.



---

## Source 08

**Original file:** `Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch2_Towers_Place_Review.md`

### Batch 2 — Places, first review: Towers of Icarus

**Evidence:** `Catch Up.zip` latest vault note; player-approved SOD Session 4, Session 5, and Session 6 journals; player confirmation about Thornwick's Session 5 Strength check; B08 assigned to Session 5 with high confidence, not separately dated proof.

#### Changes proposed
- Keep existing Place schema and values for `world`, `campaigns`, `parentLocation`, `locationType`, `status`, `statusAsOf`, `attitude`, and `mapmarker`. These already fit the site at the Session 6 checkpoint.
- Replace the old one-sentence description with the concealed three-tower layout and the state following the transformation to one spire.
- Reorder historical entries Session 1 → 3 → 4 → 5 → 6 (previously 4–6 before 1 and 3).
- Link the other place, person, creature-statblock, mystery, artifact, and session references. Rules remain in The Wanderer's Guide, without depositing campaign lore there.
- Qualify that the woods recovered slowly, the Wastes were not demonstrated cured, and Gideon is **Presumed Dead**, not conclusively dead.
- Keep recorded vs. reconstructed facts distinct, including missing Gideon fight audio and the now high-confidence B08=Session 5.

#### Scope and import safety
Only replaces `Worlds/Astodan/Places/Towers of Icarus.md`; original Dataview code, infobox and OOC section stay intact. This patch is **proposed**, not a finished Places review. Next examine Dwarven Forge, then Hallowed Bastion and other relevant geographic notes.



---

## Source 09

**Original file:** `Reconstruction/Sands of Desolation/Phase 3/SOD_Batch2_Quest_Worldbuilding_Review.md`

### Sands of Desolation — Phase 3 Batch 2 Quest Worldbuilding Review

**Scope:** Sessions 4–6, checked against the approved journals and the `Catch Up.zip` vault snapshot (the user subsequently renamed `Towers of Icarus.md` to `Tower of Icarus.md` within Obsidian).

#### Decision summary

| Quest | Existing status | Proposed status | Why |
| --- | --- | --- | --- |
| Find the Hidden Relic in the Towers (1 of 2) | Active | **Completed — Session 5 (player-confirmed)** | Thornwick retrieved Gideon's hemisphere; this fulfills the physical retrieval quest even though the hemisphere's purpose remains unknown. |
| Find the Hidden Relic in the Caldera (2 of 2) | Active | **Active** | The party discussed and planned the destination but had not yet reached it. |
| Escape from Ingrail | Completed | **Unchanged** | Escape was secured in Session 4. |
| Setup Quest | Completed | **Unchanged** | Earlier administrative milestone. |
| Other future quests (Undiscovered) | Undiscovered | **Unchanged** | Avoid leaking future objectives into Session 6. |

#### Files changed

1. **Find the Hidden Relic in the Towers (1 of 2).md**: Updated the summary; linked `[[Tower of Icarus]]` (using plural historical display where relevant), `[[Gideon]]`, `[[Thornwick]]`, and `[[The Hemisphere of Gideon]]` in entity metadata. Reordered the dated narrative through Sessions 1–6; distinguished Session 5 relic extraction from Session 6 escape; added an OOC evidence note. Set status to Completed per player decision; preserved priority 2, questNum 1, giver, assignment, old dates, and the infobox/DataviewJS machinery. Remaining identification/reporting tasks are recorded as optional follow-ups, not quest-completion prerequisites.
2. **Find the Hidden Relic in the Caldera (2 of 2).md**: Clarified original exploratory charge, the continued lack of a confirmed caldera artifact, and Session 6 plans via Dwarven Forge. Preserved Active, priority 2, questNum 2, giver, assignment, and template code.

#### Player decision — resolved

On November 8, 2026, the player explicitly selected **Completed upon recovering the hemisphere in Session 5**. This is the quest's completion checkpoint. Identification of the hemisphere, its usefulness against the Wastes, and eventual reporting to Queen Isabel are **open follow-ups**, not reasons to leave the retrieval quest Active. The **Hemisphere of Gideon mystery remains Unresolved**, and the separate Caldera relic quest remains Active.

#### Historical safeguards

- B08 is assigned to **Session 5 with high confidence**, based on the surviving B07–B09 sequence and the user's direct recollection. The complete Gideon battle was not recorded.
- Thornwick's successful Strength check belongs to **Session 5**; the towers reconfigure and the party flees in **Session 6**.
- `[[Tower of Icarus]]` is the renamed existing Place note; historical text may refer to the *Towers of Icarus*.
- Gideon's current status is **Presumed Dead**; these quest notes intentionally do not assert that he was killed.
- The hemisphere's mechanics and relationship to the Wastes are **unconfirmed**. The Mystery remains open.
- Other quests, especially future Undiscovered quests, are untouched.

#### Implementation

Use this ZIP only for the two Quest Board files and this review note. It does not overwrite Places, People, Party Members, session journals, or any previous incremental patches. Review in Obsidian before committing; the player's completion criterion is now confirmed, so the final Batch 2 cross-linking pass should preserve the Session 5 completion and keep the hemisphere mystery open.



---

## Source 10

**Original file:** `Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch2_Final_Closeout.md`

### Sands of Desolation — Phase 3 Batch 2 Final Closeout

> [!info] Review status
> **Sessions 4–6 reviewed by player; People, Places, Quests, Mysteries and Theories reviewed.** This closeout is supplied in the **final QC correction patch** and should be imported before the `SOD-Migration` commit. **Git commit and branch merges are not verified** by this archive.

#### Scope and outcome

- **Session 4 — [[We Give a Celestial a Piss Kink]]:** Falatir's contract with [[Xerac]], recruitment of [[Cain]], [[Krieg]] and [[Grayson]], the hidden towers, wild-magic [[The Wanderer's Guide to the Multiverse/Bestiary/Glabrezu|Glabrezu]], and first [[The Wanderer's Guide to the Multiverse/Bestiary/Radiant Idol|Radiant Idol]]. Party level 9 is player-confirmed retrospectively.
- **Session 5 — [[Battle for the Bulge]]:** B08 records the first idol's aftermath, the second imprisoned idol, Diane's golden eye and the doorway to [[Gideon]]. The battle itself was not recorded; original notes and player recollection confirm that [[Thornwick]] made a successful Strength check and recovered the hemisphere from Gideon's chest. The Towers relic **quest was completed in Session 5**.
- **Session 6 — [[A Second Session has Hit the Towers]]:** The towers become a single spire, the party escapes with the hemisphere, the Fox meets Falatir, Thornwick recognizes the token, Weary encounters Lunitari in a private vision, and the party reaches the [[Dwarven Forge]]. Recovery of the hemisphere is *not* a Session 6 event.

#### Evidence mapping and boundaries

| Recording | Batch 2 handling |
|---|---|
| **B04** | Session 4 opening, including DM recap of late Session 3 arena material; do not move the recap events into Session 4's in-game chronology |
| **B05** | Primarily OOC chatter; no independently verified game scene |
| **B06–B07** | Session 4 contract, departure, hidden towers and first idol encounter |
| **B08** | **Session 5 — high confidence.** Chronological continuity plus player recollection place its events after the first idol confrontation and before Gideon; an independently preserved session-start timestamp does not exist |
| **Gideon battle** | Not recorded; original written journal plus player corroboration establish the battle outcome and the Strength check |
| **B09–B10** | Session 6 aftermath, tower transformation, camp, private revelations and journey toward the Dwarven Forge |

Source preservation: Keep Phase 2 recording ledgers and evidence crosswalk, original journal material, source PDFs, Zach photographs, and the collapsible OOC provenance sections unchanged except for clearly annotated review corrections. Original sources must not be overwritten with reconstructed conclusions.

#### Worldbuilding decisions

##### People and party
- **[[Gideon]]:** `Presumed Dead` (user-approved), last personally confirmed in Session 5, not the Session 6 aftermath.
- **[[The Fox]]:** `attitude: Unknown` as of Session 6. Earlier-campaign Waffles history, the Oath of the Crown tenets, and whether obedience can be compelled remain in collapsed OOC provenance; they are not shared SOD party knowledge.
- **[[Duke Ingrail]]:** Death confirmed by the player; Arthur as killer and Billy disguise remain tentative recollections. [[Who Is Billy]] remains Unresolved.
- **[[Xerac]] and [[Lunitari|Lunitari]]:** Related updates reviewed; correct spoken spelling **Lunitari**, with `Lunatir.md` retained temporarily for link continuity.
- **Party members:** Eight reviewed for Batch 2; last *confirmed* individual appearance for Cain and Krieg remains Session 4, and `startingLevel: 9` does not imply their present-day `level` field is 9.

##### Places
- **[[Tower of Icarus]]:** Renamed from **Towers of Icarus** once its three structures became one in Session 6; historical alias retained in frontmatter. Earlier journals may display the plural while linking to the singular file.
- **[[Hallowed Bastion]], [[Gilded Lands]], [[Dwarven Forge]]:** Descriptions and chronological appearances reviewed. The larger Wastes were not shown to be cured by the Tower's transformation.

##### Quests
- [[Find the Hidden Relic in the Towers (1 of 2)]]: **Completed in Session 5**, upon retrieving Gideon's hemisphere; understanding the relic or reporting to [[Queen Isabel]] is not a condition for quest completion.
- [[Find the Hidden Relic in the Caldera (2 of 2)]]: **Active**, as the second site has not yet been investigated at this checkpoint.
- [[Escape from Ingrail]]: Remains Completed. Future quests marked Undiscovered were left alone.

##### Mysteries and theories
- New trackers: [[The Fox's Token]] and [[The Corruption of the Tower of Icarus]].
- [[The Hemisphere of Gideon]], [[The Golden Eye of Icarus]], [[Falatir's Search]], [[Identity of the Rose-Masked Woman]], and the Gideon golden-eye theory remain open/unconfirmed.
- Agreed general rule: **Unresolved** when the central question has no confirmed substantive answer; **Partially Resolved** when a substantial component is definitively answered but an important part remains; **Resolved** when the central question is sufficiently answered. Clue accumulation alone does not make a mystery Partially Resolved.

##### Independent reference material
The Wanderer's Guide to the Multiverse is **campaign-independent**. The Glabrezu and Radiant Idol entries must contain statblock/mechanical references, **not Astodan encounter lore**. This campaign snapshot does not include the Guide; the link audit checked against the previously supplied Guide archive and the separate Bestiary additions, not the user's latest installed Guide.

#### Final quality-control audit (2026-11-08)

- Uploaded `Batch 2 Final Check.zip` passes ZIP CRC/integrity checks; 384 Markdown notes in the snapshot.
- All Markdown YAML frontmatter in the snapshot parsed without error.
- 500 Obsidian wikilinks across 29 Batch 2-relevant reviewed notes resolved against the campaign snapshot plus the previously supplied Guide and its two new creature notes; 0 missing and 0 ambiguous by filename/path in that scope.
- All later, incremental NPC, Ingrail, Dwarven Forge, quest, and mysteries/theories patch contents match the current snapshot, apart from documented intentional Tower rename edits and a missing optional Places review document.
- The final QC patch corrects Gideon's `statusAsOf`, Tower aliases, Session 6 summary, stale B08/Guide provenance in Sessions 4–5, and references to the two new mystery notes.
- **Not verified:** Obsidian plugin rendering, SourceTree/Git working-tree or commit state, and the latest live Guide folder (not included in the uploaded snapshot).

#### Optional future follow-ups (non-blocking)

- Review whether the B04 DM recap of Session 3's hydra/manticore/chimera deserves a retrospective **Session 3 addendum**; keep it out of Session 4's direct-event chronology.
- Safely rename `Worlds/Astodan/People/Lunatir.md` to `Lunitari.md` **within Obsidian** with internal-link updating enabled; validate the alias and references afterward.
- Keep the missing optional [[Reconstruction/Sands of Desolation/Batch Records/Batch 02 - Reconstruction Record#Source 03|SOD_Phase3_Batch2_Hallowed_Bastion_Gilded_Lands_Review.md]] documentation with the other review artifacts, if desired.

#### Import, commit and branch handoff

1. Import the final QC patch into **`SOD-Migration`**, preserving the supplied relative paths and existing user edits (especially Gideon's `Presumed Dead`).
2. Open Obsidian to check journals, links, Mystery and Quest panels; if Dataview displays stale values, **fully restart Obsidian first** before modifying scripts.
3. Inspect `git diff`/SourceTree, verify no unrelated files were overwritten, then commit **Batch 2** on `SOD-Migration`.
4. A branch sync with Production is optional at this checkpoint; verify direction and any differences before merging. Do not assume a merge has happened just because the content is in this export.
5. Open a new chat for **Batch 3 (Sessions 7–9)** with the current updated SOD vault, the Phase 2 crosswalk, transcripts and this closeout.


