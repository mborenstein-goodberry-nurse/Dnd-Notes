# Chapter 11 — Chronicling a Session

**Category:** Recommended everyday workflow  
**Audience:** Anyone recording or maintaining a campaign's history  
**Where to begin:** The current Session Journal  
**Source check:** Reordered handbook, especially Chapters 3, 5–7 and Workflow Catalog; November 30 Development Session Journal, Quest and Mystery templates.  
**Verification:** Source-reviewed workflow using established recordkeeping conventions; complete worked example pending live walkthrough.

> [!tip] On the art of remembering
> The adventurer who writes down why the party entered the dungeon is doing future generations an enormous service. The adventurer who also writes down how they got out may yet be invited to another dungeon.

[[z_Documentation/10 - Preparing for a Session|Chapter 10]] prepared a journal and the references needed for play. This chapter describes a practical way to capture events and turn them into a readable, accurate account afterward. The same routine works for a few lines of notes on a quiet evening or several pages of material from an eventful session.

A chronicle is not a verbatim account of everything said at the table. It is a record of the adventure, with sufficient context to understand decisions, discoveries and consequences later. Accuracy matters more than length, elegant prose, or completing every field.

> [!abstract]- Table of Contents
> - [[#1. Separate capture from review]]
> - [[#2. Capture the adventure while playing]]
> - [[#3. Review the material after play]]
> - [[#4. Build the finished Session Journal]]
> - [[#5. Update connected records after reviewing the chronicle]]
> - [[#6. A worked example — The Midnight Ward]]
> - [[#7. Close out the session]]

## 1. Separate capture from review

There are two useful modes of work: taking notes while playing, and reviewing those notes when the game is over. During play, capture enough information to preserve what happened without interrupting the game. After play, organize and connect it.

| During play | After play |
|---|---|
| Short bullets, rough names, approximate scene order | Readable chronological scenes and Log |
| Important statements and who made them | Clear distinction between witnessed events and reported claims |
| Provisional gains, conditions, and clues | Confirmed lasting outcomes and open questions |
| Quick links when convenient | Verified links, updated related records, checked properties |

You can type directly into the Session Journal, take handwritten notes to transfer later, or keep a short scratch note. Choose whichever allows you to stay engaged in the game. If you already wrote a clear chronicle while playing, the review may be very brief.

↑ [[#Chapter 11 — Chronicling a Session|Back to top]]

## 2. Capture the adventure while playing

### Start with the actual beginning

At the beginning of the game, confirm that you have the correct journal open. Check the generated session number, actual play date and starting in-game date. Establish which characters participate and which location the group starts in, if known. Use the Party card for participation, not the entire campaign roster.

If the group recaps an earlier game, label those notes as a recap. Information recalled from an earlier session is not a new occurrence. If the recap corrects an earlier account, keep a reminder of the source and correct the affected record during the review. If the game master supplies a newly learned fact about the past, note when the party learned it, separately from when the event is said to have happened.

### Use a simple capture format

Write one or two lines per meaningful event. A new location, decision, encounter, discovery or change of objective is often a convenient scene boundary. Exact timestamps and polished sentences are rarely necessary.

For example, these are rough notes from the fictional third Briarford session:

```markdown
## Rough notes — Session 3
- Return to road outside Briarford; investigate ward at midnight.
- Confirmed: ward conceals magical doorway when lanterns go dark.
- Cause = ward's design, not theft of shipment.
- Creator of ward? Not established.
- No lasting reward/condition recorded in this example.
```

A question mark means the information requires confirmation. It does not mean the most likely answer should later be promoted to fact. Mark unfamiliar names phonetically if necessary, and verify the spelling later rather than creating several versions of the same person.

For a more involved scene, consider recording the following details where relevant:

| Capture | Examples |
|---|---|
| Who and where | Participating characters, new NPCs, significant locations |
| What happened | Choices, conversations, travel, encounters, important actions |
| What was learned | A fact witnessed, a clue, a statement and its speaker, a new question |
| What changed | An objective accepted or completed, a relationship changed, an important injury or acquisition |
| What remains | Unfinished business, promised rewards, unresolved consequences |

For combat, the turning points, meaningful actions and consequences are generally more useful than a round-by-round reproduction. Include particular mechanics, spells or items when they matter to understanding the event. Do not reconstruct exact damage, rolls or resource expenditures that you did not record. The character sheet remains authoritative for the actual resource state.

### Preserve the difference between a fact and a claim

A reliable note captures who said or observed something and how it became known. For example, "Mira said that a ward was built centuries ago" records her statement without confirming its age. "The party observed the ward extinguish the lanterns" records an observation. "Perhaps the guild built it" is a theory, even if it sounds plausible.

If the party is separated, note who witnessed a revelation and whether it was later shared. Avoid treating every player's knowledge of a scene as every character's knowledge. Keep table-only discussion distinct from in-world events. If the table has a private scene, use an appropriate private record for information other participants should not see; collapsed sections are not access controls.

### Use the vault when convenient, not as an interruption

Link known names or open relevant references while playing if doing so is quick. When you need a new note, the creation controls on the campaign dashboard are the safest normal entry point. Some macros depend on the active note being at the campaign root. If creating records would interrupt play, capture the name and the event first, then create and connect the note afterward.

Do not add a new NPC just because an existing NPC has a new title or alias. Search for the person before creating a second record. Likewise, keep a creature's individual identity separate from its general Bestiary reference.

↑ [[#Chapter 11 — Chronicling a Session|Back to top]]

## 3. Review the material after play

Start with the material that actually exists: your journal, scratch notes, handwritten notes, and any relevant clarification from the group. It is helpful to review soon after play while the events are fresh, but the same principles apply if you return to notes later.

1. Read everything once before writing a polished account. Identify the session's beginning, end, and major transitions.
2. Put events into their established order. Separate recaps, flashbacks, reported history, and out-of-character discussion from the present action. If two events cannot be ordered confidently, avoid inventing a sequence.
3. Resolve obvious abbreviations and names using the existing campaign records. When a name or fact remains unclear, label the uncertainty or ask a narrowly framed question about what was actually established in play.
4. Identify the main outcomes, important decisions, new discoveries, and lasting changes. Mark unresolved questions rather than supplying an answer yourself.
5. Write or refine the journal before changing the current-state records. This gives the related updates a clear historical source.

Do not discard rough notes containing unique information until you have checked the finished record. You do not need to copy every aside into the final journal. Retaining a useful source note is reasonable when the meaning of an event may need revisiting.

↑ [[#Chapter 11 — Chronicling a Session|Back to top]]

## 4. Build the finished Session Journal

The journal's structure is described in detail in [[z_Documentation/07 - Session Journals and Character References|Chapter 7 — Session Journals and Character References]]. Here we focus on how to fill that structure efficiently.

### A. Check the identity and date

Confirm the journal belongs to the correct campaign and world. Check `sessionNum` and the date played, not merely the date the note was created. Confirm the starting in-game date where established. If it is wrong, correct `fc-date` and `gameDate` together using the actual calendar's date. If it is unknown, use an honest readable indication and do not manufacture a numeric event date.

You may now rename the journal to a memorable title using Obsidian. The title is independent of `sessionNum`. Review the Previous Session link and important links after renaming. A title can describe the adventure without revealing an answer that the journal does not support.

### B. Write the Log and scene overview

Work from the rough notes into a neutral, chronological account. Write what the characters did and learned; attribute statements and preserve important uncertainties. Give significant choices their context and outcome. Avoid describing the party as having reached a conclusion it did not reach.

For a short session, a few paragraphs and a small scene overview may be enough. For a long session, divide the overview into descriptive chronological scenes and use the Log for the fuller narrative. The overview is a quick index; the Log is the account you can read when you need the detail. Do not copy the entire Log into the scene overview simply to fill both sections.

Link meaningful references to actual notes. When a person or place is genuinely new, put the NEW marker immediately after the name or link in the overview and its first meaningful introduction in the narrative, before punctuation. The marker is an editorial convention and does not create a note or update its properties. Repeated mentions do not need the marker. Link party members when they first appear in a passage, at important actions, or when mentioned again after more than one intervening paragraph; avoid redundant links within a paragraph.

### C. Complete the five cards and summary

Now that the account is established, summarize it. The `summary` property supplies the dashboard's short overview. Aim for a few sentences identifying the significant events and outcome, without speculation or a complete list of names.

| Card | Include | Avoid |
|---|---|---|
| Party | Participating character names/links | Full character biographies or all registered characters |
| Locations | Significant visited locations | Detailed travel narrative |
| People & Encounters | Relevant people and encounters | Dialogue or character descriptions |
| Gains | Brief lasting rewards, items or consequential acquired benefits | Every small transaction and scene-specific detail |
| Conditions | Brief lasting conditions or consequential state changes | Temporary effects already ended and round-by-round combat |

The names/links in the first three cards are for quick reading. Put the important discoveries, conversations and scene-specific outcomes in the scene overview and Log. If the evidence establishes no lasting gains or conditions, `None recorded` is sufficient. If you do not know whether there were any, use `Unknown` instead. The cards are manually maintained; listing a gain does not add it to a character sheet or update a Party Member note.

Format the Party card using the [[z_Documentation/07 - Session Journals and Character References#Party card grouping and ordering|Party card grouping and ordering standard]]: same-player groups, alphabetical unqualified entries, contextual entries at the bottom, general attendance qualifications last, and a target of no more than one extra bullet compared with Locations where possible. Keep all five cards, including a separate full-width Conditions card, even when information is absent.

Preserve the template's existing nested callout markup. If a card disappears or becomes nested in another card, check the quoted separator and quote depths using the example in Chapter 7 before changing CSS. The Session details panel is expanded by default; Detailed scene overview is collapsed by default.

### D. Capture Questions & Mysteries

Read the end of the Log and identify questions the session has actually left open. Add a concise question or link to the relevant Mystery note in **Questions & Mysteries**. Avoid filling this section with conjectural answers or every minor detail that might conceivably matter someday.

If a question has been answered, record the answer in the Log and the existing Mystery, rather than leaving it open to inflate the list. Link the resolved record in the chronicle for historical context. A new question that arises from the answer can become its own Mystery if it is meaningful. A character-specific concern can also be a reminder under Personal Open Questions in the Character Reference.

↑ [[#Chapter 11 — Chronicling a Session|Back to top]]

## 5. Update connected records after reviewing the chronicle

The journal preserves the event; the other notes explain the current state and accumulated history. Do not rely on a mention in the Log to populate structured properties automatically. Review only the records the session materially affects.

| Record | What to consider updating |
|---|---|
| Party Member | Established changes in level, class/subclass, status, last known location, important relationships and history |
| NPC | Relevant new facts, last known location, status/attitude, affiliations or history |
| Place / Organization | Newly established geography, headquarters, relationships or meaningful developments |
| Quest | Progression, Developments, reward received, status, priority or newly relevant entities |
| Mystery | What We Know, chronological Discoveries, status, first/last discovery links and associations |
| Character Reference | Current verified play reminders, motivations, bonds and personal questions |
| Calendar | The established in-game date for the next session, without rewriting this journal's starting date |

Use the creation and property instructions in Chapters 5–7 when you need exact formats. When adding historical entries to a character or world note, keep them chronological, link the supporting journal, and summarize the information relevant to that entity instead of pasting the entire chronicle. The next chapter will expand this world-maintenance process.

Keep **current status** distinct from the event that explains it. If a character is believed missing, do not set Dead until that is established. If a person was last observed in a town and is believed to have moved elsewhere, do not present the suspected destination as a verified last known location. If a relationship is uncertain, describe the uncertainty rather than adding a definite structured connection. When a relationship is meant to be reciprocal, verify the relevant fields and direction on both notes; some tables derive the reverse view from a single property, so an extra property entry is not always necessary.

### A note about incomplete sessions

A useful journal can be short or incomplete. If you missed a session, record only information you can establish and identify its source (for example, a recap from another player). If no reliable account exists, mark the gap instead of turning guesses into a chronicle. Do not treat empty cards as proof that nothing occurred. An uncertain historical date, outcome, or participant can be corrected later. Preserve earlier established records rather than overwriting them with the latest recollection.

↑ [[#Chapter 11 — Chronicling a Session|Back to top]]

## 6. A worked example — The Midnight Ward

Continue Chapter 10's preparation exercise. Session 3 has now been played. Following the fictional outcome established in Chapter 6, the party investigates the ward and confirms that it was designed to conceal a magical doorway at midnight. The ward's design, not the shipment theft, causes the darkness. The identity of its creator remains unknown. For this exercise, no further lasting rewards or conditions are recorded.

### A. Turn the capture into a chronicle

Open the journal for Session 3 and rename it **The Midnight Ward**. Confirm its number and dates against the actual practice campaign. The following is an example of the finished content, not a replacement journal template. Use the existing callouts and replace their placeholders; link the fictional names only after creating the corresponding records in your practice campaign.

**Summary** (`summary` property):

> The party investigated the midnight ward outside Briarford and confirmed that it extinguished the lanterns to conceal a magical doorway. The cause of the darkness was established independently of the shipment theft.

**Session details:**

| Card | Example |
|---|---|
| Party | Links to the actual participating practice characters |
| Locations | Road outside Briarford; link to a Place if one exists |
| People & Encounters | None recorded in this example; do not add Mira merely because she was relevant to preparation |
| Gains | None recorded |
| Conditions | None recorded |

**Detailed scene overview:**

- **Investigation of the ward:** The party examined the ward outside Briarford at midnight.
- **The doorway:** The party confirmed the ward's purpose and its connection to the lanterns going dark.

**Log:**

```markdown
The party investigated the ward beneath the road outside [[Briarford]]. They confirmed that its design caused the lanterns to go dark at midnight in order to conceal a magical doorway. The recovered shipment was not the cause of the darkness, answering [[The Midnight Lanterns]]. The identity of the ward's creator remained unknown.
```

**Questions & Mysteries:** Who created the ward? If the group considers that a significant new question, create a separate Mystery and link it here. Do not invent a creator or an explanation of why the characters should pursue that question.

### B. Update the existing records

- Keep **Recover the Missing Shipment** Completed. Its conclusion belongs to Session 2; Session 3 does not change it.
- In **The Midnight Lanterns**, revise What We Know to reflect the established answer. Add a chronological Session 3 entry under Discoveries, preserving the earlier Session 1 and 2 evidence. Keep `firstSeen` as Session 1, set `lastSeen` to the Session 3 journal, and select Resolved.
- If you create a new Mystery about the creator, use its own question, initial discovery links and Unresolved status. Connect the earlier mystery through Related Notes where appropriate.
- Do not create a new quest to disable the ward unless the party actually adopts that objective. The confirmed answer is a discovery, not automatically a mission.
- Review the road and any directly relevant world records for newly established information, without adding unsupported affiliations or character appearances.

### C. Check the result

The new journal appears in the Journal Viewer in its Session 3 position. Its title does not change the session count. The completed shipment quest remains in the completed records and the resolved blackout Mystery no longer belongs in the open dashboard preview. The Mystery remains accessible in its full viewer and related journals. If a new creator Mystery was created, it appears as its own open question.

This is the important transition: the journal records what happened, while the connected notes preserve what that event means for future play.

↑ [[#Chapter 11 — Chronicling a Session|Back to top]]

## 7. Close out the session

Use a quick check rather than an exhaustive audit of the entire vault. A short session with no meaningful state changes may only require the journal.

```markdown
- [ ] Correct campaign, unique session number, title and real-world date.
- [ ] Starting in-game date verified or explicitly uncertain.
- [ ] Chronological Log and useful scene overview; claims and uncertainties distinguished.
- [ ] Summary and five cards agree with the Log.
- [ ] Meaningful links resolve; NEW markers appear only where appropriate.
- [ ] Quest and Mystery changes supported by recorded events.
- [ ] Affected character and world records updated; no unearned knowledge added.
- [ ] Next-session calendar date and useful character reminders reviewed.
- [ ] Dashboard, journal viewer and changed relationship tables display as expected.
```

If a display has not refreshed, reload or reopen the affected note first. If that does not help, fully close and reopen Obsidian. Then check the source note's properties, location, exact status values and relevant query requirements. Do not alter valid source data simply because a display is temporarily stale.

Keep an appropriate backup of the campaign records. Review a correction to an earlier session separately if it is needed; the current journal should not become a dumping ground for unrelated historical fixes.

**Expected result:** The next time you open the campaign, the chronicle tells you what actually occurred, related records reflect established changes, and unanswered questions remain easy to find. The session is sufficiently complete when those needs are met, not when every field has been filled with something.

> [!note] From the archive
> A short truthful account is preferable to a magnificent account of an adventure that did not occur.

**Previous:** [[z_Documentation/10 - Preparing for a Session|Preparing for a Session]]  
**Next:** [[z_Documentation/12 - Maintaining Your World|Maintaining Your World]]  
**Return:** [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]

**↑ [[#Chapter 11 — Chronicling a Session|Back to top]]**
