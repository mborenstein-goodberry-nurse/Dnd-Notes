# Chapter 16 — Historical Reconstruction

**Category:** Optional advanced workflow  
**Audience:** Archivists recovering, migrating or repairing the historical records of an existing campaign  
**Where to begin:** An existing campaign history, a protected copy of its source material, and the recordkeeping standards in Chapters 11–13  
**Source check:** The original project's Phase 2 recording ledgers and master evidence crosswalk, Phase 3 session reviews, documented-gap review, clarification ledgers, worldbuilding reviews, scoped relationship audit, and Batch 11 final audit and closeout in the supplied Migration Batch 12 snapshot. The Workflow Catalog and Chapters 13–15 establish the supporting standards.  
**Verification:** The original project has used these procedures for successive historical batches. The example and blank forms below are instructional adaptations, not actual campaign records. An independent end-to-end walkthrough remains pending.

> [!tip] On recovering lost history
> An empty page is an unfortunate discovery. A page filled with things that never happened is a considerably more unfortunate one.

Historical reconstruction is the process of recovering a reliable campaign history from material that was not originally recorded, organized or maintained to a consistent standard. Perhaps you have years of scattered notes, an old vault with incomplete journals, recordings whose labels are unreliable, or a campaign whose world records have fallen behind its adventures.

The objective is not to make every session look complete. It is to establish what can be supported, preserve what cannot yet be established, and build useful connected records without destroying the evidence from which they were derived.

This chapter describes the method developed while reconstructing a long-running campaign. It can be followed manually, or with the assistance described in [[z_Documentation/14 - Working with AI|Chapter 14 — Working with AI]] and [[z_Documentation/15 - From Recording to Chronicle - Ongoing Session Processing|Chapter 15 — From Recording to Chronicle]]. Its more elaborate ledgers, batches and checks are useful for a large historical project; they are not requirements for ordinary weekly session notes.

> [!abstract]- Table of Contents
> - [[#1. Decide what you are reconstructing]]
> - [[#2. Preserve and inventory the evidence]]
> - [[#3. Establish the campaign chronology]]
> - [[#4. Organize work into manageable batches]]
> - [[#5. Reconstruct and approve the Session Journals]]
> - [[#6. Handle genuine gaps without inventing a story]]
> - [[#7. Review worldbuilding at the historical checkpoint]]
> - [[#8. A worked example — recovering a missing stretch of Briarford]]
> - [[#9. Final checks and batch closeout]]
> - [[#10. Reusable reconstruction records]]
> - [[#11. Troubleshooting and scaling the project]]

## 1. Decide what you are reconstructing

### A. Establish the scope and intended result

| Situation | Suitable approach |
|---|---|
| A handful of incomplete recent sessions | Review the affected journals and sources individually; a short evidence list may suffice. |
| An older campaign imported from another note system | Preserve its original structure and evidence, map the old records to the vault's current note types, then rebuild the history in chronological groups. |
| Many poorly labeled recordings and scattered journals | Inventory the sources and establish a session-to-evidence crosswalk before rewriting journals. |
| A reliable journal history with stale People, Places or Quest records | Review the existing chronicles, then perform a targeted worldbuilding pass. Do not rewrite sound journals merely to make them look uniform. |
| A new source that clarifies a previously reviewed event | Perform a small supplemental review, update only affected records and record what changed. |

Define which campaign and world are in scope, what counts as a main campaign session, whether standalone adventures belong in the same sequence, and which point in the history you intend to reach. Also identify any material that must be kept private or that should not be used to reconstruct character knowledge.

Migration and historical reconstruction are related but distinct. Moving old Markdown into a new vault structure is a technical migration. Determining what an old note actually establishes is a historical review. A successful import does not prove that its contents are accurate, and an accurate account does not automatically have valid metadata for the new framework.

### B. Protect the live campaign

Keep a recoverable backup before changing records. Work from a separate copy or another controlled working area when doing large-scale reconstruction, particularly if the campaign is still being played. Keep the live campaign's new notes and the reconstruction work distinct, and review their differences before bringing changes together. Do not replace a current campaign folder with an older snapshot simply because its earlier sessions are more complete.

The original project uses a dedicated migration workspace, but its particular development arrangement is not required. An archivist can use dated folders, local backups or another dependable versioning method. The important properties are a known starting point, a reversible import and a way to preserve unrelated changes.

Establish two distinct positions:

- **Actual campaign position:** The most recent session actually played, including later journals that may already exist.
- **Historical reconstruction checkpoint:** The latest point whose evidence, journals and connected records have been reviewed for this project.

For example, a campaign may have played Session 60 while the reconstruction has reached Session 18. Do not confuse these numbers. In the historical working copy, character statuses and knowledge should be consistent with the chosen checkpoint wherever the reconstruction uses historical metadata. In a live vault that must retain present-day values, update historical entries without rolling the live roster or current statuses back to Session 18. Document which approach you are using.

### C. Privacy and source access

Follow [[z_Documentation/14 - Working with AI|Chapter 14, Section 2.A — including A Note on Player Names]] and Chapter 15's recording and consent guidance. Older material deserves the same review as newly recorded material. It may contain unrelated conversations, identifying filenames, account details, private messages, real player identities or material that was never intended to be shared externally.

Keep original evidence and any private alias dictionary in an appropriate local, access-controlled location. Share only permitted, sanitized excerpts and relevant campaign context. Respect the limited allowance for minimal player identifiers described in Chapter 14; full names and unnecessary identifying information should not be included. Do not send an unreviewed archive to an assistant merely to ask it to locate sensitive material. A collapsed OOC callout is not a privacy barrier. Follow the agreed retention policy, including requests to remove material; preserving provenance does not override those obligations.

↑ [[#Chapter 16 — Historical Reconstruction|Back to top]]

## 2. Preserve and inventory the evidence

The original project separated source preparation from the reconstruction of individual journals. This is especially helpful when recording numbers, dates and session numbers do not agree.

### A. Make a source archive

Gather the material available to you before trying to assign it to sessions:

| Source | What it may establish | Common limitation |
|---|---|---|
| Original journal or scratch notes | Contemporary account, title, existing metadata and questions | Incomplete, copied placeholders or incorrect dates |
| Audio or video recording | What was said or played within its captured portion | Missing start/end, unclear speaker, unrelated conversation |
| TXT/SRT transcript pair | Searchable text and time offsets for one recording | Speech recognition errors; the two files are not independent evidence |
| Photographed handwritten notes | Independent contemporary observations, often from a different perspective | Unclear handwriting, abbreviations, incomplete attribution |
| Planning messages or calendar records | Dates, intended sessions, cancellations and occasionally confirmation of play | A scheduled date is not proof that play occurred |
| Later participant clarification | Corrections, remembered context, mechanical details | Fallible memory, later knowledge or spoiler boundaries |
| Existing character sheet or artwork | Character identity, abilities or appearance at an established date | Does not prove when a feature was acquired or first seen |
| Previous reviewed journal | Last established historical state | Does not prove the events of a missing next session |

Retain original names, dates and contents of permitted source files. Use working copies for transcription corrections, cropping, normalization or redaction. Do not edit the only surviving journal or photograph to make it agree with your current interpretation. An optional file checksum or size record can help verify that archived evidence has not accidentally changed, but does not prove its historical accuracy.

A practical local organization (adapt to the available material):

```text
Reconstruction/
  <Campaign>/
    Sources/                   # permitted historical sources; private if necessary
      Session Transcripts/
        <Original source batch>/
      Legacy Notes/
      Photographs/
    Phase 2/                   # evidence inventories and crosswalk
    Phase 3/                   # active reviews and cross-batch resources
    Batch Records/             # one permanent record per completed batch
    Historical Archives/       # recoverable originals and verification manifests
```

These are ordinary folders and Markdown records, not required framework note types. The phase names reflect the original project's organization: preparation and preservation first, evidence mapping second, reconstruction third. A smaller project may use one folder and a single ledger instead. Keep private media outside the shareable vault where appropriate. The campaign-neutral handbook does not include the original project's private evidence.

### B. Assign stable identifiers to source files

Do not treat a filename such as `Recording 12` as proof that the audio belongs to Session 12. Separate collections may restart numbering; one session may have multiple recordings; a single recording may cross a session boundary or contain a recap. Some files may contain no usable gameplay at all.

Assign a stable identifier for each source within its collection. For example, A01–A20 could identify the first audio collection, B01–B08 another collection and N01–N12 photographed notes. A source identifier does not change when its interpretation changes. A TXT/SRT pair can share one recording identifier.

Create a source-batch ledger for each collection. Include at least the original filename or local locator, source type, preserved date if available, candidate session, coverage and reason for the match. If a file is empty, duplicated or unrelated, record its disposition without reproducing private content.

Example (all names and identifiers in the example are fictional):

| ID | Original source | Date evidence | Candidate session | Coverage / disposition |
|---|---|---|---|---|
| A01 | Recording 01 | Original device date, Apr 4 | Legacy 4 | Opening through first encounter; match probable |
| A02 | Recording 02 | Same date | Legacy 4 | Continuation confirmed by matching dialogue |
| A03 | Recording 03 | Unverified | — | No relevant gameplay; excluded |
| B01 | Recording | Apr 18, note in source | Legacy 6? | Partial recap plus live play; candidate |
| N01 | Notebook page 12 | Apr 18 written heading | Legacy 6? | Eyewitness account; date matches candidate |

The precise dates in this example are illustrative. Record the source of each date rather than treating all timestamps as equivalent. A file's modification time may reflect copying or transcription, not the date of play. A name or date supplied in an initial transcription prompt is not proof that the recording belongs to that session.

Useful status labels for sources include `Unreviewed`, `Candidate`, `Matched`, `Partial`, `Duplicate`, `Excluded`, and `Unavailable`. These are ledger labels, not standardized vault frontmatter or automatic status selectors.

### C. Match content rather than trusting labels

Look for distinctive scene transitions, spoken session numbers, names, outcomes, recaps, and independent dated notes. Compare the end of one recording with the beginning of the next. Note when a match relies on a participant's identification rather than the recording itself.

If the material is long, first produce a source map with rough scene boundaries and offsets. Review every portion intended to support the resulting chronicle. If an assistant can only read an excerpt, record the uninspected portion rather than claiming complete coverage. A summary of a transcript is not a replacement for the actual transcript when a disputed detail depends on its wording.

For a recording containing a recap and new play, distinguish the two in the ledger, for example `00:00–05:40 recap of prior session; 05:41 onward current play`. If the boundary cannot be established precisely, mark it as approximate. A recap can support an earlier historical event, but the event does not automatically belong to the session in which it was recounted.

↑ [[#Chapter 16 — Historical Reconstruction|Back to top]]

## 3. Establish the campaign chronology

### A. Build a master session-to-evidence crosswalk

The crosswalk is the bridge between the inventory of source files and the chronological session record. It is not itself a Session Journal or a claim that every listed source has been completely reviewed.

Start with all existing journal entries and their original numbers, titles and dates. Record missing integer slots and fractional entries separately. Add the source identifiers and candidate matches from the ledgers. Include sessions that appear to have no surviving source and known cancellations or independent one-shots, rather than silently skipping them.

| Legacy slot | Original journal/date | Proposed canonical number | Associated source IDs | Existence / coverage |
|---:|---|---:|---|---|
| 4 | The Sealed Road, Apr 4 | 4 | A01, A02 | Played; audio in two parts |
| 5 | Apr 11, no journal | — | Planning record P01 | Canceled, confirmed |
| 6 | No surviving journal, Apr 18? | 5 (provisional) | B01?, N01? | Probably played; attribution pending |
| 7 | The Watchtower, Apr 25 | 6 (provisional) | Journal J07 | Played; written account only |
| 7.5 | Supplement | 6.5 (provisional) | N02 | Supplemental scene, not a new integer session |

Keep an original inventory separate from the canonical mapping if chronology changes substantially. The original project retained its legacy evidence table and added a mapping layer explaining which old slots were removed, recovered or renumbered. This preserves the relationship between original recording labels, journal numbers and later decisions.

Useful fields include evidence inspected, evidence pending, date confidence, reason for session attribution, review status and relevant clarification reference. Distinguish an associated recording from a fully recorded session, and count distinct sessions separately from recording files. If reporting coverage, state whether tentative matches are included. Do not report a candidate audio match as a complete verified recording.

### B. Resolve missing slots carefully

| What the evidence establishes | Treatment |
|---|---|
| Session occurred and a journal survives | Review it using the available evidence. |
| Session occurred, journal is missing, usable evidence exists | Recover a journal for that session, using the appropriate historical metadata and evidence notes. |
| Session occurred but no narrative survives | Keep a documented gap; preserve the place in the timeline. |
| No reliable evidence establishes whether play occurred | Keep a provisional slot in the crosswalk; do not invent a journal or remove the slot as a confirmed cancellation. |
| Session explicitly canceled | Exclude from played-session numbering; retain the cancellation evidence in the crosswalk. |
| Separate one-shot occurred | Preserve its history separately if desired; include it in the main campaign numbering only if that is the campaign's chosen convention. |
| Fractional supplement | Retain it in its chronological position without counting it as an additional whole-number session. |

Do not infer weekly play from a recurring game schedule. An absence of planning messages is not automatically evidence of cancellation. An empty journal is not proof that a session was played, or that nothing happened during it. A contemporaneous message explicitly confirming play or cancellation can help establish the date, but do not invent the events of a confirmed session from that message alone.

When a chronology correction is approved, update the mapping and record its implications for later sessions. Do not globally renumber unreviewed journals just to make the dashboard count agree with a provisional projection. When the mapping is established and a broader renumber is actually planned, check session numbers, dates, previous-session links, historical references, quests and mystery references, and any affected viewer behavior. Retain the original source filenames.

See [[z_Documentation/07 - Session Journals and Character References|Chapter 7]] for numbering behavior. Normal creation advances to the next whole number above the highest valid entry; a later pre-existing journal may still affect the proposed next number, and fractional historical entries must be assigned deliberately. Do not use the automatically suggested next number as proof of a missing historical session. Verify all generated properties and previous-session links.

A contemporaneous participant message describing that day’s gameplay can establish a previously undocumented session even if the archivist cannot remember attending. Separate the decision that play occurred from the question of how much narrative can be recovered. If existence is still uncertain, retain a candidate date and evidence while awaiting confirmation; once sufficiently established and accepted, create an evidence-limited journal or documented gap without making additional recollections a blocker. Attribute the surviving account, preserve its original date and wording, and do not infer attendance, combat outcomes or mechanical details from silence.

When inserting a recovered session, reconcile the approved canonical numbers in later live journals, previous-session navigation, numeric references, quest/mystery discovery and status references, item histories, display aliases and relevant trackers. Preserve legacy filenames and source IDs unless a separate rename is approved. Keep historical reviews and snapshots intact with a crosswalk explaining the numbering in use at the time; do not perform indiscriminate text replacement. Check that whole-number sessions are unique and ordered, with supplements and Session 0 handled according to the established convention.

### C. Establish a starting state

Before reconstructing the first adventure, establish the campaign's known starting situation: initial party roster, starting locations, relevant relationships, established character classes and levels if supported, and initial objectives. A Session 0 or a separate foundations review can hold relevant pre-campaign information. Do not introduce later revelations into Session 0 simply because they describe events that happened before the adventure began.

Record what existed in the world separately from what the players or characters knew about it. A hidden patron may have acted long before the campaign began, but its identity should not appear as party knowledge until established in play.

↑ [[#Chapter 16 — Historical Reconstruction|Back to top]]

## 4. Organize work into manageable batches

### A. Choose a batch size based on the evidence

The original project generally reviewed approximately three to five sessions at a time, sometimes including fractional journals or a documented gap. This is a starting point, not a rule. A complicated boss encounter or lore revelation may deserve its own batch; several thinly documented sessions may be manageable together. Prefer a coherent story boundary if it does not make the work too large to review.

| Evidence situation | Possible approach |
|---|---|
| Dense recordings or major interconnected discoveries | Fewer sessions per batch; review each before moving on. |
| Sparse but reliable notes | Review several sessions together while preserving individual boundaries. |
| Many uncertain dates or missing sources | Resolve the evidence map first; do not accelerate past disputed chronology. |
| A large stretch without usable narrative | Inventory and mark the gaps with a proportionate review rather than inventing a detailed story. |
| New clarification of old events | Supplemental pass; keep separate from the current batch's historical cutoff. |

At the beginning of each batch, specify the sessions, legacy numbers where relevant, planned cutoff and sources. Use the latest accepted working copy, not the initial archive or an old patch. Preserve a baseline of the affected files for comparison. If the baseline changes during review, reconcile it before generating replacements.

### B. Maintain a progress tracker

An inventory tells you what evidence exists; a progress tracker tells you what has actually been reviewed. Keep those distinct.

| Batch | Scope | Review state | Outstanding items |
|---|---|---|---|
| 0 | Foundations and Session 0 | Reviewed | Initial level not established |
| 1 | Sessions 1–3 | Imported; live display checked | None blocking |
| 2 | Sessions 4–6, provisional mapping | Journal review in progress | Session 5 date and recording match |
| 3 | Sessions 7–9 | Planned | Source collection not yet reviewed |

A more complete tracker can distinguish source inventory, initial review, player-reviewed journals, worldbuilding approved, static audit passed, imported, live-tested and locally committed (if applicable). Do not use these labels interchangeably. An assistant generating a patch cannot assert that the patch was imported or tested inside your vault without evidence of that action.

### C. Prepare a batch handoff

Before a manual or AI-assisted review, collect the relevant evidence ledger, crosswalk rows, existing journals, current versions of the connected notes, the previous closeout and the actual templates used by the working vault. Include any clarification ledger and applicable conventions from [[z_Documentation/13 - Recordkeeping Conventions|Chapter 13]]. If a file is missing, say so rather than letting an old version substitute silently.

Share only the approved scope and relevant sanitized files. Keep future evidence out of the ordinary batch packet unless it is needed for a specifically approved boundary check; identify such material explicitly. An earlier journal can be read to establish continuity, and a later note can sometimes help distinguish which session an event belonged to, but that does not authorize importing later discoveries into the current account.

Example batch instruction (adapt the scope):

```text
Historical reconstruction: Briarford, batch 2.
Scope: legacy slots 4–7; canonical mapping is provisional.
Historical cutoff: end of the last approved played session in this batch.
Baseline: latest accepted working vault, with batch 1 closeout.
Evidence: source ledger, crosswalk rows, existing journals, sanitized
transcripts and notebook pages supplied for these sessions.

Review session existence, dates, attribution and chronology first. List
sources actually inspected and sources missing or only partially read.
Separate live events from recaps and later recollections. Do not assume
attendance, character progression, motives, or outcomes. Ask focused
questions where necessary and keep unsupported points unresolved.

Propose session reconstructions for review before changing connected
records. Preserve the legacy mapping, current manual edits and source
files. Do not change templates, unrelated notes or later session metadata.
```

↑ [[#Chapter 16 — Historical Reconstruction|Back to top]]

## 5. Reconstruct and approve the Session Journals

### A. Perform an initial review for each session

The journal review establishes the historical basis of the batch. It should not automatically produce changes to every character or place mentioned in the evidence. Use a small review note for each session, or combine clearly separated reviews in one batch document.

Include:

1. Scope, original title and date, proposed canonical number and evidence status.
2. Exact sources inspected (identifiers and relevant page or timestamp ranges), plus missing or partially inspected sources.
3. Chronological sequence of events, separating clear facts from uncertain readings.
4. Confirmed attendance, significant outcomes and open questions; identify possible new or existing entity links.
5. Focused clarification questions and proposed editorial choices.
6. Changes approved by the archivist, including decisions to leave information unknown.

An initial review may include a provisional journal draft for inspection. Do not treat that draft as approved. If a correction affects the narrative, revise the journal first, and reflect the corrected interpretation in the subsequent worldbuilding proposal.

### B. Use evidence proportionately

An original journal is useful but can be wrong. A transcript can preserve spoken testimony but not prove the truth of every statement. An eyewitness account may capture a detail missed by another player, while a later recollection may help clarify an ambiguous name or misinterpreted scene. No source type automatically settles every dispute.

| Evidence conflict | Recommended handling |
|---|---|
| Handwritten note attributes an action to a character who was absent | Ask whether the name was a mistake; verify the likely referent rather than changing the roster based on one entry. |
| Two transcript exports contain the same misheard term | Treat them as one transcription; check audio or other evidence. |
| A participant remembers an event occurring in an earlier session | Compare both sessions' sources and record the uncertainty until attribution is established. |
| A GM clarifies that a scene was an illusion | Record the observed experience as it was perceived, and distinguish the later-established explanation and its knowledge boundary. |
| A character claims a prophecy is true | Record the claim, not a confirmed future event. |
| A player recalls an item but not its exact mechanics | Preserve the supported acquisition or description; leave the mechanical effect unknown. |

Avoid false precision. Do not invent exact gold totals, spell names, dialogue, casualty details, class levels, locations, calendar dates, or the terms of a bargain from approximate evidence. Where the result is known but its mechanism is not, write the result without guessing the mechanism.

Distinguish `not recorded` from `did not occur`. This distinction applies to encounters, loot, conditions, attendance, questions and character progression. The absence of a character in a short notebook entry is not evidence that the player left the campaign.

### C. Ask the right people the right questions

Where practical, seek clarification from someone with direct knowledge. A player may recognize their character's intentions or abilities; the person who wrote the notes may recognize their own abbreviations; the GM may confirm the scene, rules or lore revealed at the time. Ask only for the information needed, and avoid requesting future spoilers.

Prefer questions that can be answered individually and include the relevant context. For example:

- The notebook attributes opening the door to the retired character. Was that name incorrect, or did the character actually return?
- The account says an item was awarded. Who received it, and was its effect established during this session?
- Was this settlement part of Briarford or a separate nearby place? Was that information known to the party then?
- Was the creature's identity confirmed, or did the party only suspect it?

A useful answer can be `I don't remember`, `probably`, or `I can't answer without spoilers`. Do not convert these to a definitive answer. Record the exact degree of certainty and, where necessary, keep the matter open. A question that does not block the supported journal can remain a non-blocking follow-up for later review.

### Recap lookahead and clarification disposition

Before preparing the supplemental questionnaire, inspect the next unprocessed session's opening recap if a recording exists. Stop at the transition to new gameplay; do not import future discoveries into the historical checkpoint. Record the source and timestamp for relevant retrospective clarification, distinguishing a player recap from GM confirmation. If the transition itself indicates a question will be addressed in upcoming play, defer the details to their proper session. Do not search ahead merely to obtain spoilers.

Classify remaining questions by handling, separately from the kind of evidence involved:

| Classification | Handling |
|---|---|
| Session Questions (Ask Now) | Material recordkeeping questions unlikely to be answered by the available upcoming evidence; ask the appropriate player or GM now. |
| Deferred Evidence | Likely to be clarified by upcoming evidence; review relevance each batch and count only meaningful evidence opportunities. |
| Campaign Mysteries | Preserve in the relevant mystery or evidence record; discover through play, without a mandatory escalation deadline. |
| Low Priority | Surface the gap in the supplemental review; let the archivist decide whether to ask, defer or leave it unresolved. |

For Deferred Evidence (formerly Await Evidence), record the originating batch, reason, relevant party or evidence scope, next review and a window of two meaningful evidence opportunities. Start at 0/2 and advance only when a later batch contains evidence that could reasonably address that question. An unrelated party’s batch does not consume an opportunity, although relevant cross-party references and recaps should still be checked. Record the reason for advancing or holding each counter. At 2/2, resolve, ask the appropriate participant, explicitly extend or reclassify the entry, or record the gap as unresolved with a reason. Do not silently renew the window. If a participant is unavailable, do not require outreach; an unresolved profile or mechanics gap can remain documented and be revisited if new evidence arrives. A specifically approved extension may follow an arc rather than a fixed batch count. Genuine campaign mysteries have no escalation deadline.

When reconstruction catches up to the present, review outstanding Deferred Evidence entries and resolve, ask, explicitly reclassify or document them as unresolved. Retire the historical Deferred Evidence classification, two-opportunity window and next-recording lookahead for normal live-session processing; use Session Questions, Campaign Mysteries and Low Priority instead (Chapter 15).

### D. Keep a clarification ledger

For larger batches, consolidate decisions in one ledger instead of forcing future reviewers to reconstruct the discussion from scattered conversations. Preserve relevant evidence identifiers and the date of the clarification, without including unnecessary personal information. Use the minimal player identifiers allowed by Chapter 14.

| Session | Issue / evidence | Clarification and attribution | Decision | Still open |
|---|---|---|---|---|
| 4 | Notebook calls the scout a different name | Player confirms name is mistaken; likely Mira | Describe scout without unsupported identity, or qualify the likely name | Exact referent |
| 5 | Planning note suggests Apr 18 | GM confirms play took place; date supported by contemporaneous notes | Restore session in crosswalk | Starting time unknown |
| 6 | A magical charm is mentioned | GM declines explanation to avoid later spoilers | Record the observed effect only | Purpose and origin |

If a later clarification supersedes an earlier interpretation, preserve the old review or mark the earlier decision as superseded with a dated explanation. Update the accepted journal and affected records rather than silently editing the raw source. Do not invent a response to a question that has not been answered.

For deferred questions also retain classification, originating batch, reason, next review, relevant party/scope, opportunity counter and approved extension (Deferred Evidence only), and final disposition with evidence locator. Carry open entries forward in each handoff; surface Low Priority gaps to the archivist and preserve Campaign Mysteries in their appropriate records. A resolved documentation question need not resolve an in-world mystery.

### E. Draft using the current journal conventions

Use [[z_Documentation/07 - Session Journals and Character References|Chapter 7]], [[z_Documentation/11 - Chronicling a Session|Chapter 11]] and Chapter 13 for layout and writing conventions. Migrate legacy formatting to the current journal layout only within the agreed scope, preserving historical text, metadata and links that still matter. Historical note dates and game dates must not be replaced by today's dates simply because a new template is used.

For the current v2 dashboard:

- Keep a concise summary and the journal metadata at the top.
- Keep the Party card to the session's established participants (not the entire campaign roster). Apply the [[z_Documentation/07 - Session Journals and Character References#Party card grouping and ordering|Party card grouping and ordering standard]]; preserve attendance qualifications and aim for Locations + 1 Party bullets; unqualified unrelated entries may share a bullet when needed for balance. Never combine Gains and Conditions into one card.
- Use names and meaningful links for Locations and People, adding NEW only at the first established meaningful introduction and the corresponding overview entry.
- Keep Gains and Conditions concise and focused on lasting, useful changes; do not turn temporary combat effects into ongoing conditions.
- Use the detailed scene overview and chronological Log for the supported narrative. Put outstanding questions at the end. Preserve OOC reconstruction information separately in a collapsed callout when appropriate for the note's audience.
- Preserve correct previous-session navigation and verify the date and `sessionNum` rather than trusting generated defaults.

When you link a journal from a history, use a verified unambiguous path and display its readable title. Keep historical ordering oldest first. Link significant mentions or reintroductions, not every repeated occurrence. If a character is returning or a familiar is rediscovered, do not label that as a first introduction without checking earlier notes.

If appropriate, add compact provenance at the end of the journal. This is a historical reconstruction convention, not an automatic vault feature:

```markdown
> [!note]- OOC Reconstruction Provenance
> **Evidence:** A01, A02; notebook N01, page 12 (sanitized working copies).
> **Date:** Original journal date retained; independently unverified.
> **Review:** Initial outline reviewed; participant clarification recorded in batch ledger.
> **Uncertainty:** Identity of the scout and exact reward remain unestablished.
> **Boundary:** No later revelations included in the account of this session.
```

Only include information permitted for the audience of that note. Keep restricted material in a separate private source or review file. Collapse is not access control.

↑ [[#Chapter 16 — Historical Reconstruction|Back to top]]

## 6. Handle genuine gaps without inventing a story

One of the original project's reviewed sessions retained a blank historical journal with no matched recording or handwritten account. Its replacement documented the lack of reliable narrative, kept its original metadata and previous-session link, and explicitly distinguished the preceding documented state from a verified opening scene. A later recollection appeared to concern the next session, so it was not used to fill the gap. No worldbuilding was changed on the basis of that gap alone.

The same principle applies in any campaign. If the session's existence is supported but its events cannot be recovered, a useful record might contain:

```markdown
## Log

### Historical record unavailable

The session is retained in the campaign chronology. The surviving source
material does not establish the party's actions, encounters or outcomes.
No scenes have been reconstructed from assumptions about adjacent sessions.

## Questions & Mysteries

No session-specific questions can presently be attributed to this session.

> [!note]- OOC Reconstruction Provenance — Documented Gap
> **Evidence checked:** Original journal, evidence crosswalk and notebook index.
> **Date:** Original date retained; not independently verified.
> **Coverage:** No matched narrative source currently available.
> **Follow-up:** Review any newly supplied, attributable evidence separately.
```

The example assumes a verified session exists. Adapt the wording if existence is uncertain; in that case, a crosswalk row may be more appropriate than creating a journal. If an empty legacy note already exists, preserve it in the baseline and determine whether to keep, annotate or retire it through explicit review.

Use `Not documented` or `Unknown` in the relevant dashboard cards. Do not use `None` where that might imply a verified absence. Do not copy participants, locations, gains or conditions forward from the previous session to make the dashboard look complete. A missing source is a legitimate result of a historical review, not a failure that must be concealed.

If a new recording or clarification arrives later, reopen only the affected review. Compare the new evidence with the gap record, decide what can now be established, and update the journal and related worldbuilding in a supplemental pass. Keep a record of the change in the closeout or clarification ledger.

↑ [[#Chapter 16 — Historical Reconstruction|Back to top]]

## 7. Review worldbuilding at the historical checkpoint

### A. Review the journals before the world

Once the session accounts have been reviewed and approved, identify the connected records that need to reflect their events. Use [[z_Documentation/12 - Maintaining Your World|Chapter 12 — Maintaining Your World]] for the ordinary maintenance procedure. Historical reconstruction adds the as-of checkpoint: a record should reflect the established state at the end of the reviewed period, not the state remembered from the most recent game.

Make a worldbuilding proposal before generating replacement notes. Categorize each affected record as `Create`, `Update`, `Link only`, `Defer`, or `No change`. These are review actions, not vault status values. State why a change is justified and identify the session or source that supports it.

| Record type | Review for |
|---|---|
| Party Member | Established participation, class and subclass, level, status, last known location, relationships, chronological Campaign History & Knowledge |
| NPC | Identity, aliases, known appearance, status and attitude, affiliations, relationships, knowledge and appearances |
| Place | Verified name, type, geographic parent, relevant people and organizations, visits and discoveries; coordinates only when established |
| Organization | Known leadership, affiliations, headquarters, relationships and activities at the checkpoint |
| Quest | Established objective, status, progress, giver, priority and relevant discoveries |
| Mystery | Investigative purpose and boundaries, supported clues, discovery and resolution state; actionable objectives belong in related quests |
| Other record | Significant items, vehicles, entities or concepts that merit their own reusable record |
| Wanderer's Guide | Missing or incorrect general mechanical reference, kept independent of the individual campaign |

Review affected mysteries and quests together before closeout using Chapter 6: resolve investigations whose purpose is fulfilled, retain coherent related follow-up questions, propose distinct mysteries only when useful, and create quests only for actually adopted objectives. Reassess quest status and priority independently. Do not require a campaign-wide review every batch.

Not every named object, fleeting encounter or uncertain rumor needs its own note. Search for existing records and aliases before creating a new one. A character using a different name does not necessarily represent a second person; equally, similar names do not establish that two individuals are identical. If identity remains unresolved, defer the merge or preserve the uncertainty explicitly. Do not rename or merge entire groups of notes without planning the link and asset effects.

### B. Keep historical state separate from later knowledge

A historical status must be the best-supported state at that point, even if the archivist knows the character will later return. For example, a character who disappears under apparently fatal circumstances may be `Presumed Dead` where that is justified by the evidence; a later return is a subsequent status change, not proof that the earlier recorded uncertainty was wrong. Use `Missing` when that is the more accurate description. A confirmed death is different from an inferred one. Check the actual note's allowed statuses; do not invent new selector values to express a nuance that belongs in prose.

Maintain `statusAsOf` where supported by the note and its existing schema. It should refer to the event or discovery that establishes the status in the chosen historical record, not simply the most recent session in the batch. Similarly, `lastSeen` should refer to the latest verified appearance, not the latest time the individual was discussed or the date on which their note was edited. Apply the field definitions from [[z_Documentation/05 - People, Places, and Organizations|Chapter 5]] and the current templates.

Attendance is separate from the Party roster. A character may remain a member of the campaign while absent from a session; a participant's control of multiple characters is not proof that all of those characters were present. Use a campaign-specific attendance convention only when the archivist has explicitly established it. `Away` and `Player Departed` describe different circumstances, not interchangeable explanations for a missing name in a notebook.

Character progression deserves a similar approach. Establish milestone dates and relevant roster membership from dated evidence, then apply a level change only to the characters it actually concerns. Do not apply the newest level to every historical Party Member, including deceased or departed characters. In a campaign with parallel parties, maintain separate progression histories once their advancement diverges. A character sheet dated months later can establish a level at that later date without establishing the exact session in which the level was gained. The same holds for multiclass choices and subclasses. Use separate `class` and `subclass` properties with the alignment convention in Chapter 5; do not guess an unknown subclass or silently pair it with the wrong class.

When reviewing a quest or mystery, use the status supported at the checkpoint. Completing an objective may not resolve its related question. A mystery may be resolved because the apparent problem was disproved; related unanswered questions may still deserve independent records. A future quest not yet discovered should not appear as a current known objective. `Undiscovered` is not a privacy or spoiler protection mechanism; keep genuinely restricted material out of shared notes.

### C. Distinguish fact, belief, theory and OOC clarification

Historical reconstruction often benefits from knowledge obtained much later. That information must be used carefully.

| Information | Where it belongs |
|---|---|
| Directly supported event | Historical Session Journal and relevant record history |
| Character testimony | Attributed account, with its reliability qualified where appropriate |
| Individual character's private knowledge | That character's appropriate knowledge record, not automatically the entire party's history |
| Later-confirmed explanation known at the historical checkpoint | Reviewed historical entry with the clarification attributed as appropriate |
| Explanation not known until later play | Later discovery entry; private provenance only if permitted and necessary |
| Player or archivist theory | Explicitly labeled theory, separate from established facts |
| GM-only material not authorized for sharing | Private source or excluded material, not a collapsed section in the shared vault |

A retrospective GM clarification may establish what actually happened at the earlier date, while the party's knowledge of the explanation remains a separate question. Where useful, preserve the historical observation and record the later confirmation at its appropriate knowledge boundary. If a GM declines to clarify because the answer would disclose future events, accept the boundary. Do not use the refusal as evidence for a particular theory.

### D. Check relationships and structured properties

Follow the actual relationship schema already in use. A personal relationship may have an inverse role in another note: a guardian and ward, creator and creation, patron and servant, or two mutually identified allies. Check which direction the role describes and whether its certainty and timing agree with the evidence.

Not every link needs a manually duplicated inverse. An affiliation, geographic parent or other structured property may already be used by an automatic reverse query. Do not add arbitrary fields to force reciprocity where the templates do not expect them. Check the appropriate automatic lists in Chapter 5.

For each relationship you create or modify, identify the target, verify that the note exists, and check any reciprocal entry that the schema and intended relationship require. If the counterpart lies outside the proposed batch, either add the necessary change to the approved scope or flag it for follow-up; do not silently edit unrelated files. Preserve existing valid relationships, roles and history.

### E. Approve and package the worldbuilding changes

A useful worldbuilding review contains the historical cutoff, current baseline, proposed actions, evidence, remaining decisions and a file manifest. If the archivist has supplied manual updates since the journal review, use the latest versions as the baseline. Do not replace their work with an earlier assistant draft.

Keep this review separate from the original source and from the final audit. A proposed change is not an approved change. A prepared patch is not an imported patch. Once the review is accepted, apply the journal patch before dependent worldbuilding changes, or use a consolidated package built from the latest accepted state. Do not blindly overlay an earlier full-note replacement after a later correction.

Before final checks, reconcile the approved journals with the newly established record targets, including verified wikilinks, overview cards and NEW markers. Preserve the accepted historical narrative and seek separate approval for substantive corrections. See [[z_Documentation/17 - The AI Collaboration Guide#8. Prompt D — Worldbuilding review and application|Chapter 17, Prompt D]].

↑ [[#Chapter 16 — Historical Reconstruction|Back to top]]

## 8. A worked example — recovering a missing stretch of Briarford

This is a fictional continuation of the example used throughout the Handbook. The following sources, dates and events are invented to demonstrate the method. The previously approved Session 3, The Midnight Ward, established the reason for the darkness but did not identify the ward's creator.

### A. Review the evidence packet

The archivist discovers a partial old history covering four legacy slots. The evidence consists of a journal, two recording parts, a notebook page and a planning message. All shareable copies have already undergone the privacy review in Chapter 14.

| Source | Observation |
|---|---|
| J04 | Existing journal The Sealed Road records that a scout met the party on Apr 4. |
| A01, A02 | Two parts of the Apr 4 session; the scene transition and dialogue overlap. The scout's name is unclear. |
| P01 | Planning message explicitly confirms the Apr 11 game was canceled. |
| N01 | Notebook page dated Apr 18 describes the party reaching a watchtower and finding a sealed door. It contains no complete attendance list. |
| B01 | Unlabeled partial recording opens with a recap of the road; later discussion may concern the Apr 18 watchtower visit. |
| J07 | Existing Apr 25 journal describes examining a mark at the watchtower. It is incomplete but has a supported title and date. |

The review does not count A01 and A02 as separate sessions. The canceled slot is removed from the proposed main numbering, while the Apr 18 slot is retained as a candidate played session pending clarification. The archivist asks whether the notebook date is accurate and whether B01 belongs to that session or the following one.

### B. Record the decisions

The GM confirms that Apr 18 was played. The notebook's author confirms the date and says the party entered the watchtower but could not open the sealed door. The GM cannot identify B01 confidently. The scout's name in the Apr 4 recording remains unclear. The GM also remembers the mark's origin, but says the party did not learn it until much later.

The resulting mapping is now:

| Legacy slot | Canonical | Decision |
|---:|---:|---|
| 4 | 4 | Retain The Sealed Road; combine recording parts and journal. |
| 5 | — | Canceled; no gap journal. |
| 6 | 5 | Recover a short journal from N01 and attributed clarification; B01 remains a candidate only. |
| 7 | 6 | Retain the existing journal; update the historical number when reviewing it. |

The recovered Session 5 might be titled At the Watchtower. Preserve the original source titles and dates in the evidence ledger rather than renaming the recordings to match the new numbering. If B01 later proves to belong to another session, update its candidate attribution rather than treating the earlier journal as verified by that recording.

### C. Draft the supported account

A short recovered journal is entirely acceptable:

> The party reached the watchtower and entered it. They encountered a sealed door that they were unable to open. The surviving notebook does not establish the full party roster, the means used to investigate the door, or any additional encounters during the visit.

This does not identify the scout, the ward's creator, the mark's origin or the precise reason the door remained sealed. Its summary and scene overview should be proportionate to the short Log. The Party card should identify only confirmed participants, or state that the roster is not documented. An empty reward list is not proof that nothing was obtained.

The next reviewed journal describes the mark at the tower. Its account can refer to the previous visit without pretending that the mark was already noticed during Session 5. The later origin explanation is not backdated into either journal as party knowledge.

### D. Review connected records

| Record | Proposal | Reason |
|---|---|---|
| Briarford | Update history | The party departed to investigate the surrounding road and tower. |
| Watchtower | Create or update after searching existing Places | Established visited location; parent geography and map coordinates not necessarily known. |
| The scout | Defer named NPC note | Identity is not established; describe the encounter in Session 4. |
| The Midnight Lanterns | No change | The earlier question about the darkness remains resolved. |
| Ward creator mystery | Update only if a supported clue was found | Do not assign an identity from later GM knowledge. |
| New mystery about the sealed door or mark | Consider after reviewing Session 6 | A distinct actionable question may deserve a note; avoid creating duplicate mysteries for the same question. |
| Party roster, class and level | No change without additional evidence | Neither the notebook nor the partial recording establishes a status or progression change. |

The proposal is reviewed and approved before import. If the watchtower already exists under an alias, link the existing note instead of creating a duplicate. Where a Place's history is expanded, use chronological session references with readable aliases.

### E. Close the example batch

The archivist checks the three reviewed journals, the crosswalk, the new or changed Place and Mystery notes, and the clarification ledger. The cancellation and new numbering are recorded, and B01's attribution remains an explicit non-blocking question. No later journal is renumbered outside the approved scope. The next batch begins with the accepted checkpoint and a current snapshot, not the original incomplete archive.

The success of this batch is not measured by its word count. It is measured by the fact that a reader can distinguish a supported short session, a canceled game, an uncertain recording and a later revelation without being misled about any of them.

↑ [[#Chapter 16 — Historical Reconstruction|Back to top]]

## 9. Final checks and batch closeout

### A. Audit the approved scope

The original project's final batch audits compare the latest imported snapshot with the initial baseline and cumulative patch manifest. That permits a check of the actual changes, not just the assistant's intended changes. Normalize harmless line-ending differences when comparing Markdown, but do not disregard meaningful content differences.

Focus on the records created, edited or modified by the batch. Existing unrelated problems may be recorded separately. A reconstruction batch is not a mandate to clean up the entire vault, reformat every old note or alter the framework.

| Check | What to verify |
|---|---|
| Scope and preservation | List new, modified, renamed and removed paths; compare them with the approved manifest. Preserve unrelated text, manual edits, assets and original sources. |
| YAML | All affected frontmatter parses; required fields, types and values match the actual template and supported displays. Check semantic values as well as syntax. |
| Wikilinks | Resolve each affected target using full paths or an unambiguous basename; verify aliases, asset targets and meaningful new references. Flag ambiguous targets instead of creating a guessed note. |
| Relationships | Check affected entries, intended reciprocal or inverse roles, target existence, certainty, chronology and affiliations. Preserve valid pre-existing relationships. |
| Journals | Check session number, date confidence, previous-session chain, summary, attendance, NEW tags, cards, scene order, OOC boundaries and questions. |
| Layout | Verify nested callout quote depth and required separators against a known working journal; check code fences, headings, escaped table aliases and column counts, and meaningful mechanical/currency emphasis. Static structure checks are not proof of rendering. |
| Historical world state | Check status, status date, known location, class/level progression, quests and mysteries at the approved cutoff. Do not apply later discoveries prematurely. |
| Provenance and open issues | Confirm source IDs, correction history, unsupported claims removed or qualified, unresolved questions retained and private information excluded from shared outputs. |
| Live display | Open affected notes, campaign dashboard and relevant automatic viewers; check actual appearance, navigation and results. |

If Dataview appears stale, reload or reopen the affected note first, then restart Obsidian if necessary. Inspect actual values and query requirements before altering the implementation. Report which tests were performed, what they found and which checks could not be performed. Do not claim that a script successfully parsed files that were not available, or that an archive was imported when it was only prepared.

A scoped relationship audit may need to read counterpart notes outside the batch to verify reciprocity. That is a read-only verification unless their modification is approved. If an inconsistent role or absent reciprocal entry is found, propose a targeted correction and record the added scope. Do not claim that all relationships in the vault were audited when only the affected ones were checked.

Review the full contents of each affected worldbuilding note according to [[z_Documentation/12 - Maintaining Your World|Chapter 12]], including descriptions, summaries and current properties, not merely appended history. Check Previous Session footer visibility as well as link destinations.

### B. Import and perform the local review

Keep a recoverable baseline. Review the manifest, then import approved new and replacement files into the correct working vault with their relative paths intact. Do not use a full-vault replacement for a small patch. Check local modifications made since the snapshot; resolve any conflicts deliberately. Remove or rename existing files only when the approved plan explicitly calls for it and relevant references have been reviewed.

A second comparison against a fresh post-import snapshot is especially valuable for complex batches. It can confirm that accepted changes actually arrived, manual corrections were retained, and the intended paths match the working copy. If final corrections are necessary, use a small corrective overlay and verify those paths again. The original project has used this approach repeatedly at batch closeout.

### C. Write a closeout and update the tracker

A closeout is a compact historical and operational handoff. It records the actual accepted checkpoint, not a summary of everything the campaign will eventually contain. It should be useful to the archivist or another reviewer even if the original review conversation is unavailable.

Include the following:

- Scope, canonical and legacy numbers where relevant, evidence inspected and remaining uncertainties.
- Key supported events and approved worldbuilding decisions, including things deliberately left unchanged.
- Chronology corrections, new mapping decisions and any unresolved session-existence questions.
- Scope of static QA, corrections made and remaining live checks.
- Current import and review status, explicitly distinguishing local actions not yet confirmed.
- Non-blocking follow-ups, blocking issues, clarification classifications and Deferred Evidence counters/dispositions, and the recommended evidence packet for the next batch.

Example reusable closeout form:

```markdown
# Batch <number> — Final Closeout

**Campaign:** <campaign>
**Scope:** <canonical sessions; legacy slots if applicable>
**Historical cutoff:** <last reviewed session/date; confidence>
**Baseline:** <latest accepted snapshot identifier>

## Evidence and decisions
- Sources inspected:
- Important supported findings:
- Corrections or superseded interpretations:
- Information still uncertain or deliberately excluded:

## Worldbuilding and chronology
- Approved changes and manifest reference:
- Records deliberately left unchanged:
- Mapping/date changes and implications:

## Final checks
- YAML, links and relationships checked:
- Journal structure, previous-session chain and status checks:
- Source preservation and privacy review:
- Corrections made:
- Checks not performed:

## Local completion
- [ ] Approved changes imported
- [ ] Affected notes and automatic displays checked in Obsidian
- [ ] Baseline/backup and local change record updated

## Handoff
- Blocking issues:
- Non-blocking follow-ups:
- Suggested next batch and evidence:
```

Update the progress tracker when the actual stage changes. A batch with supported journals, approved worldbuilding and passed static QA can be ready for import without yet being locally complete. If uncertainty remains but does not invalidate the supported narrative, record it as non-blocking and proceed. If the uncertainty changes session attribution, identity or a consequential status change, defer the affected update or keep the mapping provisional until the evidence supports a decision.

↑ [[#Chapter 16 — Historical Reconstruction|Back to top]]

### D. Consolidate completed batch documentation without loss

During review, keep individual session reviews, manifests and decision records as needed. At closeout, consolidate batch-specific documentation into one permanent Markdown record per completed batch. Include the full substantive contents of the originals, including evidence excerpts, timestamp anchors, source identifiers, original journal snapshots, clarifications, superseded decisions, worldbuilding, quests/mysteries, Deferred Evidence, corrections and audit/closeout history. This is consolidation, not a summary or deletion of evidence. Preserve the original permitted files byte-for-byte in a recoverable archive with their paths, and record a manifest mapping each original to a uniquely identifiable section of the consolidated record. Use a table of contents and stable section headings; display historical snapshots as literal text where necessary to prevent old frontmatter or executable content from being mistaken for live records.

Keep original recordings/transcripts, cross-batch evidence ledgers, chronology crosswalk, roadmap and other ongoing resources independently accessible. Respect privacy, consent and retention obligations; do not distribute private source archives with the reusable framework.

Before cleanup: back up originals; verify the archive against source bytes (hashes are useful); compare consolidated contents to each source; redirect affected live links to the intended sections and verify their destinations; verify imported records and reference updates against the intended files. Use a dry run or equivalent explicit inventory and obtain local approval before removing only the verified superseded standalone files. Refuse deletion on an unexpected mismatch; retain the backup and manifest. Check the resulting archive and live links locally, and append final verification and closeout to the consolidated record. A later correction should be dated and appended to that record rather than spawning another permanent review file. The exact folder layout, compression format and automation are optional; the integrity and recoverability checks are not optional when performing destructive cleanup.

Track progress against both the original archive milestone (adjusted when confirmed missing sessions change its scope) and the current full campaign catch-up target. Report reviewed and accepted/completed sessions and batches separately, denominators, percentages, remaining counts and provisional future batch boundaries. Update the live target as sessions occur; distinguish normalized numbers from legacy labels and avoid counting a draft batch as closed.

## 10. Reusable reconstruction records

The following records can be Markdown files, local tables or another suitable format. You do not need specialized plugins to maintain them. For smaller projects, combine related records rather than copying the entire directory structure.

| Record | Minimum contents | When to update |
|---|---|---|
| Source-batch ledger | Stable ID, original locator, type, date evidence, candidate match, coverage | When evidence is collected or reattributed |
| Master crosswalk | Legacy slot, journal, proposed/accepted canonical number, associated sources, confidence, existence | When matching or chronology changes |
| Initial session review | Scope, sources inspected, sequence, uncertainty, questions | Before approving each journal |
| Clarification ledger | Evidence issue, attributed response, date, decision, classification, originating batch, reason, next review, relevant evidence scope, Deferred Evidence counter/extension and final disposition/source | After human review or later clarification; review open entries each batch |
| Worldbuilding review and manifest | Cutoff, proposed actions, supporting evidence, path list, deferred decisions | After journal review; before applying connected changes |
| Final checks audit | Baseline comparison, scope, checks and results, corrections, limitations | After approved changes are prepared or imported |
| Final closeout and progress tracker | Accepted checkpoint, review/import state, outstanding issues, next scope | At completion and after verified local actions |

For an AI-assisted worldbuilding review, the following prompt supplements the reusable instructions in Chapter 14:

```text
The attached session reviews and journals have been approved for this batch.
Use the latest supplied working notes and the stated historical cutoff.
Propose only evidence-supported worldbuilding changes. For each affected
note, identify its path, proposed action, source or approved session,
status/knowledge implications and any unresolved decision. Search for
existing aliases and preserve prior histories and unrelated manual edits.
Do not apply later character levels, identities or lore prematurely.

Review the entire affected worldbuilding note, including its summary,
description, properties, mechanics and links, not just history.

After I approve the proposal, prepare only the agreed files and a manifest.
Check affected YAML, link targets, intended reciprocal relationships,
chronology, dashboard structure and preservation of existing data.
Report checks actually performed and limitations. Keep raw sources unchanged.
Do not claim import, live rendering or local completion without confirmation.
```

[[z_Documentation/17 - The AI Collaboration Guide|Chapter 17 — The AI Collaboration Guide]] provides a more comprehensive collaboration guide designed to be handed directly to an unfamiliar assistant. The records above are still useful if you conduct every review yourself.

↑ [[#Chapter 16 — Historical Reconstruction|Back to top]]

## 11. Troubleshooting and scaling the project

| Problem | Recommended response |
|---|---|
| A recording matches several candidate sessions | Review distinctive events, date evidence and scene boundaries; retain multiple candidates until resolved. |
| Several recordings share the same filename or number | Assign stable collection-prefixed IDs; preserve original locators and dates. |
| A journal is empty or missing | Determine whether play occurred; recover from attributable evidence or document the gap. |
| Later session numbers no longer match the projected chronology | Maintain the legacy-to-canonical mapping; avoid a global renumber until its basis is sufficiently established and the scope is approved. |
| An old status conflicts with present-day knowledge | Determine whether the note is a historical checkpoint or a live current-state record; preserve the historical state and later discoveries separately. |
| A later clarification contradicts an accepted review | Record the correction and attribution; revisit affected journals and connected records in a scoped supplemental pass. |
| An assistant keeps proposing speculative details | Return to the underlying evidence and clarification ledger; require explicit uncertainty and approval before new drafts. |
| A batch produces too many changes to review | Reduce scope or separate the journal and worldbuilding passes; consolidate only after review. |
| A new patch would overwrite a manual correction | Stop and reconcile with the latest accepted file; produce a targeted replacement from that baseline. |
| A dashboard looks wrong after import | Reload the affected note, restart if necessary, then check actual metadata and layout; do not assume the historical narrative is wrong. |
| The project reaches the present day | Close the historical tracker at the verified checkpoint and return to the ordinary session workflow. Retain provenance as appropriate and handle later corrections separately. |

Historical reconstruction can become a project without an obvious end if every gap is treated as a demand for certainty. Set a reasonable evidentiary threshold. A supported partial chronicle, an explicitly unresolved question and a reliable map of the evidence may be the best possible result. The vault is meant to support adventures as well as record them.

> [!note] From the archive
> The Archivist has located the missing session, two canceled sessions, and a recording of a conversation that had nothing whatsoever to do with the campaign. This is considered a successful inventory, if not an especially eventful adventure.

**Previous:** [[z_Documentation/15 - From Recording to Chronicle - Ongoing Session Processing|From Recording to Chronicle: Ongoing Session Processing]]  
**Next:** [[z_Documentation/17 - The AI Collaboration Guide|The AI Collaboration Guide]]  
**Return:** [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]

**↑ [[#Chapter 16 — Historical Reconstruction|Back to top]]**
