# Chapter 7 — Session Journals and Character References

**Category:** Core functionality, with recommended recordkeeping practices  
**Audience:** An archivist who has created a campaign and understands its people, places, quests and mysteries  
**Where to begin:** Your campaign dashboard  
**Source check:** November 30, 2026 Development snapshot: Session 0 Journal, Session Journal, Session Journal Viewer, Campaign, Campaign Index and Character Reference templates/notes; QuickAdd configuration; session numbering, previous-session, calendar/banner and reference-creation scripts. Existing Migration journals and Character References were consulted for practical conventions.  
**Verification:** Source-reviewed. Automatic calendar creation and normal session creation were previously live-tested; the complete walkthrough and edge cases in this chapter have not been live-tested.

> [!tip] On the preservation of adventures
> A chronicle is a record of what happened. A character reference is a reminder of what one might do when something happens again. Confusing the two produces a remarkably long document that is of very little use when a dragon is approaching.

> [!abstract]- Table of Contents
> - [[#1. Choose the right record]]
> - [[#2. Creating and finding Session Journals]]
> - [[#3. Journal properties: what drives the automatic features]]
> - [[#4. The Session Overview dashboard]]
> - [[#5. From notes to a readable chronicle]]
> - [[#6. A connected example: the empty wagon]]
> - [[#7. The Journal Viewer and campaign session count]]
> - [[#8. Your Character Reference]]
> - [[#9. Troubleshooting]]
> - [[#A short practice checklist]]

## 1. Choose the right record

[[z_Documentation/03 - Your First Session|Your First Session]] introduced the basic session routine. This chapter explains the journal and character-reference features in more detail, including which information is entered by you and which is generated automatically.

| Record | Purpose | Example |
|---|---|---|
| Session 0 | Establish the starting circumstances, expectations and known history before the adventure | The party agrees to meet in Briarford |
| Session Journal | Preserve the events and outcomes of a particular session | The party finds the abandoned lantern shipment |
| Session Journal Viewer | Navigate the campaign's journal history | Find Session 2 by number or title |
| Party Member note | Maintain a character's identity, status, relationships and chronological campaign history | A character gains a new affiliation |
| Character Reference | Keep useful character-specific abilities, reminders and motivations within easy reach during play | An ability's action type or a personal oath |
| Character sheet | Maintain actual character mechanics and resources | Current HP, spell slots, prepared spells, equipment quantities |
| DM Screen | Look up general rules that apply to play | Combat or spellcasting rules |

A journal is a historical record, not a continuously updated summary of the entire campaign. A Character Reference is a working aid, not a second character sheet. Link to the appropriate record rather than copying its complete contents into every note.

↑ [[#Chapter 7 — Session Journals and Character References|Back to top]]

## 2. Creating and finding Session Journals

### Session 0: establish the beginning

New Campaign creates `Campaigns/<Campaign>/Session Journal/Session 0.md` along with the other starting records. Open it from the Journals section of your campaign dashboard or the file explorer. It is intended for the setup of a campaign, including initial backstories, ground rules, starting circumstances and knowledge that the characters already possess.

Session 0 has `sessionNum: 0`. Its dashboard includes the same five detail cards as a normal journal, but it does not contain a Detailed scene overview or generated Previous Session footer. Its displayed date cell is the literal text *Pre-campaign — no session held*, even though the note stores a real-world creation date in `date`. The default Gains and Conditions entries indicate that this is a setup session; replace them if your Session 0 genuinely established relevant gains or conditions. If you actually held a Session 0 meeting and want to record that, update the prose or displayed label to reflect it, rather than treating the default label as a claim about your campaign.

Use the Log to record the starting situation, agreed expectations, and established character background. Separate information known by the characters from information discussed only by the players. Record meaningful initial questions in Questions & Mysteries. Avoid recording later revelations as though they were known before play.

Session 0 can exist without a valid campaign calendar. When the template cannot obtain a date, it stores `gameDate: "Not set"` and omits `fc-date`. If you establish a starting date later, update the record only if that date is appropriate for Session 0. It will not fill itself in automatically.

### Create a regular Session Journal

1. Open the campaign's **main dashboard** (not the Campaign Index or an individual journal).
2. Check the current in-game date in the campaign's Calendarium calendar. Make any known time-skip adjustments first.
3. Click **New Session** in Controls.
4. Wait for the new note to open and its template to finish processing. It will normally be named `Session 1`, `Session 2`, and so forth.
5. Check the Session Overview's number, real-world date and in-game date. Correct only information that needs correcting.
6. Record events in the Log, then complete the summary and detail cards when you have enough information.

The creation command expects the active note to be at the campaign root. Starting it from a nested note can produce an incorrect destination. Regular journals belong immediately inside `Campaigns/<Campaign>/Session Journal/`; keep them there unless you are deliberately changing the framework.

If the calendar or its current date is unavailable, normal journal creation warns and generates a valid numbered journal with `gameDate: "Not set"` and no `fc-date`. If the actual in-game date becomes known later, enter it deliberately; do not create a duplicate journal.

### Session numbers, titles and the previous-session link

The filename and the `sessionNum` property serve different purposes. You can rename `Session 1.md` to `Trouble in Briarford.md` without changing its `sessionNum: 1`. The viewer will use its new filename as its title while retaining Session 1 in its numerical position.

The numbering script searches immediately within the campaign's Session Journal folder for notes whose `type` is Session Journal and whose `sessionNum` converts to a finite number. It takes the highest number and adds one; if it finds no eligible numbers, it returns 0. In a normally initialized campaign, Session 0 already exists, so the next number is 1. This is not a gap-filling algorithm. If Session 2 is missing and Session 3 exists, it will produce Session 4, not Session 2.

**Recommended:** use unique whole numbers for normal sessions. An interlude may be numbered 2.5 when it needs to sit between Sessions 2 and 3. Normal creation now returns the next whole number above the maximum (for example 3 after 2.5). Create fractional records deliberately by editing their number and filename and review navigation. Blank/invalid values are ignored; the helper does not automatically detect every duplicate. Do not create several new journals in quick succession without checking that the previous note has been indexed.

When it can find the note numbered exactly one less than the new journal, the template inserts a **Previous Session** footer with a link displaying the previous journal's title. This is created once, not a live navigation query. After inserting historical sessions, renumbering, or correcting gaps, review the footer manually. An interlude or a missing previous number may leave this link absent or pointing past an interlude. This is not a reason to invent a journal for a session that did not happen.

Rename through Obsidian rather than an external file manager when practical, so its internal-link update behavior can help preserve connections. Verify important links after a rename, particularly if automatic link updates are disabled.

↑ [[#Chapter 7 — Session Journals and Character References|Back to top]]

When auditing navigation, verify both the intended Previous Session destination and the footer itself. Compare its quote depth and blank-line separators with a known working journal. The footer must remain outside the collapsed Detailed Scene Overview and visible in normal Reading view. Check the previous-session chain after inserting or renumbering a journal; inspect actual rendering locally rather than treating a valid link as proof that the footer is visible.

## 3. Journal properties: what drives the automatic features

The fields at the top of the note are its properties (the underlying YAML frontmatter). Most are populated on creation. Do not remove the generated identifiers simply to make the Properties panel shorter.

| Property | Value / expected format | Purpose |
|---|---|---|
| `type` | `Session Journal` | Identifies the note to the numbering script, journal viewers and other session-related queries. Use the exact template spelling. |
| `campaign` | Exact campaign name | Identifies the campaign; the dashboard journal preview requires it to match. |
| `world` | Exact world name | Preserves world context for the journal and its connections. |
| `sessionNum` | Number, normally a whole number | Chronological sorting, next-session numbering, previous-session selection and references to discoveries. |
| `date` | Real-world date, template uses `MM-DD-YYYY` | Date of the session, initially the date the note was created; correct if creating the journal later. |
| `summary` | Brief text, optionally with wikilinks | Appears in the Session Overview and the campaign's journal tables. |
| `fc-calendar` | Exact matching calendar name | Identifies the campaign calendar for Calendarium. |
| `fc-date` | Optional mapping containing numeric `year`, `month`, `day` | Stores the in-game calendar event date. The template converts the internal zero-based month index to a one-based month value. |
| `gameDate` | Readable in-game date string, or `Not set` | Appears in the journal's Session Overview; separate from the calendar event date. |
| `fc-category` | `Sessions` | Categorizes the record for Calendarium. |
| `displayDate` | Optional display text | The Campaign Dashboard uses it in preference to `date`. It is not created by the journal template; the full viewer and overview still use `date`. |
| `banner`, `banner-height`, `content-start-position` | Optional generated appearance properties | A regular journal copies a non-default campaign banner at creation, when one is available. |
| `tags` | Optional tags | Additional categorization; not a substitute for `type` or `campaign`. |

The following is an illustrative excerpt of a normal journal's properties for a campaign using a simple January-to-December calendar. Your actual calendar name and date format may differ. These are example values, not instructions to replace your existing metadata wholesale.

```yaml
type: Session Journal
campaign: Example Campaign
world: Example World
sessionNum: 2
date: 12-01-2026
fc-calendar: Example Campaign
fc-date:
  year: 1
  month: 1
  day: 3
gameDate: "January 3, 1"
fc-category: Sessions
summary: The party recovered the missing shipment and discovered that a ward beneath the road deliberately extinguishes the lanterns.
tags: []
```

Keep linked values in valid YAML. For example, a summary with a link can be entered in the Properties panel or stored as a quoted string:

```yaml
summary: "The party returned the missing shipment to [[Mira Vale]] in [[Briarford]]."
```

Use the shortest unambiguous wikilink. If several notes share a name, qualify the path and use a short display alias. Escape the alias pipe inside Markdown table cells (`[[Name\|Display]]`). The journal title, real-world date and summary are intentionally distinct: a title tells you which adventure it is; the date tells you when you played; the summary tells you what changed.

### Real-world time and in-game time

The `date` and `gameDate` fields do not describe the same clock. A session played on Tuesday could take place over several days within the fictional world. The normal template captures the current in-game date once, at creation; it does not follow the calendar as the party travels.

For an adventure spanning several days, keep the journal's starting in-game date as the usual anchor and describe the passage of time in the Log. Advance the campaign calendar as appropriate for future play. If the anchor is wrong, correct both `fc-date` and `gameDate` using the actual calendar format and date. Changing one does not automatically recompute the other. If the historical date cannot be established, indicate that it is unknown in the readable field and avoid inventing a numeric event date; remove an invalid or unverified `fc-date` rather than substituting all zeroes. Check how Calendarium displays the record afterward.

The banner behaves similarly: the normal template copies the campaign's custom banner properties at creation. It does not set up a permanent synchronization with the campaign banner. See the forthcoming maps and assets chapter for appearance customization.

↑ [[#Chapter 7 — Session Journals and Character References|Back to top]]

## 4. The Session Overview dashboard

A standard journal opens with a decorative header, then a full-width Session Overview. Its layout is intended to let you regain the context of an adventure without reading the entire chronicle.

| Part | Default behavior | How to maintain it |
|---|---|---|
| Session / Date / In-game date | Visible metadata table | Edit the corresponding properties, not the inline display expressions. |
| Summary | Visible beneath the metadata table | Edit `summary`; use one short paragraph identifying the important developments. |
| Session details | Expanded by default | Maintain the five cards as concise reference lists. |
| Detailed scene overview | Collapsed by default (normal journals only) | Expand to review chronological scenes and key events. |
| Previous Session | Shown if generated | Navigate to the previous journal; correct manually if chronology changes. |
| Log | Ordinary note content below the dashboard | Write the fuller chronological chronicle. |
| Questions & Mysteries | Ordinary section below the Log | Maintain meaningful unresolved questions and links to relevant Mystery notes. |

The top three metadata cells and summary are Dataview inline expressions; the cards and scenes are ordinary Markdown inside styled callouts. Editing the Party card does not set character attendance properties, and editing a Gains entry does not add an item to a character sheet. The dashboard is a readable view of what you have recorded, not an automated character-state editor.

### The five cards

| Card | Recommended content | Keep elsewhere |
|---|---|---|
| Party | Names or links of party members who participated; note uncertainty if attendance is unknown | Character biographies, full party roster, player absences that have no in-world consequence |
| Locations | Significant locations visited or encountered | Descriptions of the locations, detailed route and travel events |
| People & Encounters | Relevant NPCs, creatures or significant encounters, preferably linked | Conversation summaries, combat events and NPC descriptions |
| Gains | Concise, lasting rewards, notable acquired items, favors or meaningful acquired benefits | Every transient resource change, lengthy discovery accounts and detailed reward distributions |
| Conditions | Lasting conditions or consequential state changes relevant after the session | Round-by-round damage, temporary conditions already removed, ordinary short-lived spell effects |

The first three cards should usually contain names or links only. If a name is unknown, a brief identifying label such as `Unidentified wagon guard` is sufficient. If no lasting gain or condition was recorded, say `None recorded`; if the information is unavailable, say `Unknown` rather than implying none occurred. Never treat an empty card as proof that nothing happened.

**NEW markers (recommended):** On the overview and the first meaningful introduction in the journal, mark a genuinely new person or place with the vault's inline marker. Place it immediately after the linked name, before punctuation or additional description. For example:

```markdown
- [[Mira Vale]] <span class="new-tag">new</span>
```

The marker is a presentation convention, not a YAML field, discovery date, or automatic relationship. It identifies a first established introduction in the adventure, not the date you happen to create a note. Do not mark every subsequent mention. If someone was introduced in an earlier session and you only now create their note, link the appropriate earlier introduction without treating the current session as their first meeting.

### Party card grouping and ordering

Use the following standard to keep attendance readable and the Party and Locations cards reasonably balanced. Establish the participating characters and any attendance uncertainty before formatting the list.

1. **Group characters by player.** Keep characters controlled by the same player together in a single comma-separated entry when they participate without distinct qualifications. Do not infer attendance or player ownership merely to create a group.
2. **Separate contextual entries.** Give a character requiring additional explanatory text (such as an uncertain presence, capture or shared-body qualification) a separate bullet. Place these entries below the unqualified participants. If a shared-player group contains a character requiring distinct context, preserve the qualification even if the group must be separated.
3. **Alphabetize unqualified entries.** Sort the characters within a same-player group alphabetically by displayed name, and sort the unqualified groups and individual entries by their first displayed character name. Contextual entries are exempt from alphabetical ordering.
4. **Balance the Party card.** Aim for the number of Locations bullets + 1 Party bullet when practical. Group same-player characters and preserve meaningful shared-body or contextual entries. Unqualified unrelated characters may share a comma-separated bullet to balance the cards; keep alphabetical ordering and do not fabricate attendance or relationships. If the target conflicts with accurate grouping or a small roster, preserve accuracy.
5. **Put general attendance qualifications last.** A statement such as `Remaining attendance unverified` belongs on its own final bullet. If attendance is entirely undocumented, use `Not documented` rather than guessing a roster.

The cards may have unequal heights. Retain separate entries and useful qualifications rather than forcing equal height.

For example, with three Locations bullets and six established participants (Alden and Rowan share a player), an additional qualified participant can be listed as follows:

```markdown
- [[Alden]], [[Rowan]]
- [[Briar]]
- [[Cora]]
- [[Dara]]
- [[Elin]]
- [[Finn]] (presence unverified)
```

This produces six Party bullets, keeps the shared-player pair together, separates unrelated players, and places the attendance qualification last. A general attendance note, if needed, follows the qualified character entries. Keep verified wikilinks and short display aliases; the grouping does not alter character records or session metadata.

### Editing the callouts without breaking their layout

Use the existing card placeholders where possible. The `>` characters define the level of each nested callout. In the template's two-column grid, the individual card headers and contents use four `>` characters; the blank separator between cards uses three. Preserve this structure when adding list entries. Here is a short fragment to show the indentation, not an entire replacement dashboard:

```markdown
> > > [!grid|col-2]
> > > > [!todo|cyan no-title no-icon]
> > > > ### Party
> > > > - [[Your Character]]
> > >
> > > > [!todo|brown no-title no-icon]
> > > > ### Locations
> > > > - [[Briarford]]
```

The Conditions card is a separate callout at the three-quote level. Scene headings and bullets belong inside the scene callout at the two-quote level. Leave a quoted blank line between distinct parts rather than inserting a horizontal rule within the card grid. If a section appears to swallow another, check the quote depth in Source mode before editing the styling. The `+` and `-` after a callout header mean expanded and collapsed by default; click its header to toggle it when reading.

↑ [[#Chapter 7 — Session Journals and Character References|Back to top]]

## 5. From notes to a readable chronicle

The Detailed scene overview and Log are complementary. The scene overview is a quick, chronological index of important events; the Log is the fuller account. You can write a short session with relatively little duplication, or expand the Log when complexity warrants it. Do not feel obliged to repeat every line in both places.

| Section | Recommended level of detail |
|---|---|
| Summary | A few sentences about the overall outcome |
| Detail cards | Names, links and short lasting outcomes |
| Detailed scene overview | Short labeled scenes with bullets on decisions, clues, consequences and significant scene-specific gains |
| Log | Chronological prose explaining what happened, who acted, and what is known about the consequences |
| Questions & Mysteries | Unanswered questions worth revisiting; link dedicated Mystery notes when available |

### Write what happened, not what you expect happened

Use a neutral narrative voice for the normal journal. A witnessed event, a character's claim, and an inference are not interchangeable. For example, "Mira reported that the ward was damaged" is more precise than "The ward was damaged" if the party has only heard her claim. If the evidence is incomplete, state what remains uncertain. Do not add dialogue, exact motives, outcomes, or mechanical details that were not established in play.

Record out-of-character observations or speculation separately if useful, such as in a clearly labeled collapsed callout or a linked theory note. A collapsed callout is a reading convenience, not a privacy or spoiler-control mechanism. Do not place information a reader must not access in a shared note merely because it is collapsed.

### Use links where they provide context

Link meaningful mentions of people, locations, organizations, quests, mysteries, artifacts and spells to existing notes. Check that the intended link exists; do not create unnecessary duplicate records just to make every name clickable. Link party members when they first appear in a passage, at significant actions, and when a new mention occurs after more than one intervening paragraph. Avoid linking every repeated occurrence within the same paragraph. These are recommended readability conventions, not query requirements.

Use the emphasis and table-link conventions in [[z_Documentation/13 - Recordkeeping Conventions|Chapter 13]]: bold meaningful terms without a verified note, whole significant mechanical phrases (including verified links), and monetary amounts. Keep these selective and evidence-supported.

When referring to another session, use a specific path with its short journal title as the displayed text if names could be ambiguous:

```markdown
Session 1 — [[Campaigns/Example Campaign/Session Journal/Trouble in Briarford|Trouble in Briarford]]
```

A link to a Mystery from the journal has a particularly useful effect: it can make the journal appear in that Mystery's Sessions Referencing This Mystery table. Chapter 6 explains the criteria and the separate `firstSeen`/`lastSeen` fields. Other links primarily provide navigation and context; do not assume every link changes a structured relationship automatically.

↑ [[#Chapter 7 — Session Journals and Character References|Back to top]]

## 6. A connected example: the empty wagon

Continue the fictional Briarford campaign from [[z_Documentation/05 - People, Places, and Organizations|People, Places, and Organizations]] and [[z_Documentation/06 - Quests and Mysteries|Quests and Mysteries]]. In Session 1, Mira Vale asked the party to recover a missing shipment, and the party heard about the lanterns going dark at midnight. For this exercise, suppose Session 2 establishes the following: the party finds the wagon, recovers the missing lanterns, returns them to Mira, and observes that a ward beneath the road deliberately extinguishes the lanterns. Its purpose remains unknown. For this exercise only, additionally assume Mira gives the party a small reward of unspecified amount and that no lasting conditions are established.

### A. Create and title the record

Open the campaign dashboard, check the calendar, create the new journal, and verify `sessionNum: 2`. Rename the note **The Empty Wagon**. If Session 1 is already titled Trouble in Briarford, the generated Previous Session link should point to that journal. Edit the summary to describe the recovered shipment and the new clue in a concise paragraph.

### B. Complete the cards

Use actual links from your practice campaign; the following table describes what the cards could contain, not a required fictional party roster.

| Card | Example contents |
|---|---|
| Party | Links to the participating characters |
| Locations | Briarford; the road outside Briarford (link only if a corresponding Place exists) |
| People & Encounters | Mira Vale |
| Gains | Small Lantern Guild reward; amount not established in this example |
| Conditions | None recorded |

Mira and Briarford were introduced in Session 1, so neither gets a NEW marker here. If you decide to add a newly met guard to the exercise, use the marker only at that guard's initial introduction.

### C. Write the scenes and Log

The scene overview might read as follows:

```markdown
> > **The abandoned wagon**
> > - The party located the missing wagon outside Briarford and recovered the lanterns.
> >
> > **Return to the Lantern Guild**
> > - The shipment was returned to [[Mira Vale]], completing [[Recover the Missing Shipment]].
> > - The party received a small reward from the Guild.
> >
> > **An unanswered question**
> > - The party observed a ward beneath the road deliberately extinguishing lanterns; its purpose remained unknown.
```

A corresponding short Log might be:

> The party followed the missing shipment's trail to the abandoned wagon outside [[Briarford]]. They recovered the lanterns and returned them to [[Mira Vale]], completing [[Recover the Missing Shipment]]. The Lantern Guild provided a reward.
>
> During the investigation, the party observed a ward beneath the road deliberately extinguishing lanterns. The discovery narrowed the question recorded in [[The Midnight Lanterns]], but did not establish why the ward had been built.

The Log can include further conversation, travel or discoveries if they are established. In this exercise we do not invent specific clues, an exact reward amount, or a culprit to make the chronicle longer.

### D. Record the unresolved question and update the connected notes

Add an entry under Questions & Mysteries:

```markdown
- [[The Midnight Lanterns]]: Why does the ward deliberately extinguish the lanterns?
```

Open the Quest **Recover the Missing Shipment** and set it to Completed. Update its progression and reward information with the established outcome. Open **The Midnight Lanterns**, set `lastSeen` to The Empty Wagon, and use Partially Answered as its status. Record the discovery with the journal reference. Keep the original `firstSeen` link to Trouble in Briarford.

If the story reveals something new about Mira or the town, add a dated or session-linked entry to the relevant record's Campaign History & Knowledge or history section. Do not invent new relationship properties solely to mirror the journal. The relevant field explanations in Chapters 5 and 6 describe when to update structured connections.

### E. Verify the expected result

The campaign dashboard should show Session 2 above Session 1 and Session 0, with the new title and summary. The full Journal Viewer should list those three journal notes. The Campaign Index should report two sessions, because it displays the highest whole session number rather than the number of journal files. The Quest Board should retain the completed quest, and the Mystery Viewer should still show the open question. The Mystery's session-reference table should include both relevant journals if their links and metadata are correct.

If an automatic display does not change immediately, reload or reopen the affected note before investigating its data. The example is a set of expected outcomes based on the source queries; it is not a claim that the fictional campaign already exists in your vault.

↑ [[#Chapter 7 — Session Journals and Character References|Back to top]]

## 7. The Journal Viewer and campaign session count

Click **Journals** on the campaign dashboard to open `Campaigns/<Campaign>/Session Journal/Session Journal.md`. This is a Reference Sheet, not another session. It builds a table from notes with `type: Session Journal` in that folder and its subfolders, sorted by numeric `sessionNum` descending. The table contains the title, session number, real-world date, and summary, with working links to the journals and linked entities in summaries.

| View | Scope and ordering | What the count means |
|---|---|---|
| Campaign Dashboard, Journals | Latest ten matching campaign journals, numeric session number descending | Number of rows in the preview, at most ten |
| Full Session Journal Viewer | All journal-type notes in the campaign's Session Journal folder tree, numeric session number descending | Number of journal rows, including Session 0 and interludes |
| Campaign Index, Sessions | Journal notes of the exact type under the campaign folder | Highest positive whole session number, or 0 if none |

The Dashboard preview additionally requires the `campaign` property to match. The full viewer uses the folder and type rather than that additional filter. Keep the folder, type and campaign consistent to avoid differing results. The dashboard Date column uses `displayDate` if present, otherwise `date`; the full viewer uses `date`. Neither automatically derives a date from the title or the Log.

For example, Session 0, 1, 2, 2.5 and 3 would produce five journal rows and a Campaign Index count of three. This is intentional: interludes and setup records remain accessible without inflating the whole-session indicator. A gap, duplicate number or incorrectly filed journal can also affect these views; the Index is not proof that every numbered session exists.

↑ [[#Chapter 7 — Session Journals and Character References|Back to top]]

## 8. Your Character Reference

The Character Reference is a compact personal play aid. It complements the journal and Party Member note rather than duplicating them. Keep it open during a session to find the abilities, resources and motivations most relevant to the character you are playing.

### Use the default reference or create another

New Campaign creates `Campaigns/<Campaign>/Character Reference.md`. The dashboard's **My Character Reference** link points to this generic filename. Open it and customize the placeholders for your character. If this is your only character, using the existing generic note is simplest.

For an additional character, use the command palette (normally `Ctrl + P` on Windows) and choose **QuickAdd: Macro - New Character Reference**. With a note inside the desired campaign active, the macro infers the campaign from its folder. If it cannot infer one, it offers a campaign selection. Enter the character name when prompted. It creates and opens `<Name> - Character Reference.md` at the campaign root. The name must be suitable for a filename; invalid characters and reserved names are rejected. Canceling the prompt creates nothing, and running the macro again with the same name opens the existing reference instead of replacing it.

The named reference receives the character's name as text in its `character` property and in its heading. It does not automatically find a Party Member note or import character-sheet information. Link the relevant character yourself. The dashboard's generic link is not automatically changed to point to the new named note. To make a named reference your primary one, keep the generic note as a navigation page or explicitly edit the dashboard link. Do not delete the target without updating the link.

### Character Reference properties

| Property | Expected value | Purpose |
|---|---|---|
| `type` | `Reference` | Identifies this template's kind of note. |
| `subtype` | `Character Reference` | Identifies personal references, including the new-campaign macro's check for existing references. |
| `campaign` | Exact campaign name | Records campaign context; the script also fills in links to the campaign's main note. |
| `character` | Blank initially, a character name for a named reference, or a link you set manually | Identifies the intended character; does not populate the body automatically. |
| `aliases` | Optional list | Additional names for the reference. |
| `tags` | Optional tags | Additional categorization. |

The template does not generate a `world` property or synchronize with the Party Member note. Existing customized references may have extra metadata. Preserve those fields if they are useful. A reference linked to your character could contain `character: "[[Your Character]]"`; ensure it points to the actual Party Member note rather than an identically named reference or NPC.

### Quick Access and layout

Quick Access at the top contains links to sections of the current note and to Campaign Home and the universal DM Screen. Use the Back to Quick Access links to jump back from lower sections. Keep the section headings or update their matching links if you rename them.

| Section | What to add |
|---|---|
| Character at a Glance | Link to the Party Member, class/subclass, level and race; a few lines on the roleplay compass. |
| Abilities & Reactions | Actual class/subclass features, racial traits, feats and other abilities; when to use them and short reminders. |
| Convictions & Roleplay | Relevant ideals, oath tenets, faith, obligations and tensions that guide decisions. |
| Spells & Resources | Signature powers, spells or maneuvers; optional useful prepared or known spell links, with short constraints. |
| Bonds & Purpose | Personal relationships, goals and commitments, with concise explanations of why they matter. |
| Personal Open Questions | Questions the character would actually care about; links to relevant Mysteries or past experiences. |

The class and subclass shown here are manually written. The separate `class` and `subclass` properties in the Party Member note are maintained there; the reference does not automatically mirror their combined display. Likewise, a level change in the Party Member note does not rewrite this quick-reference text. Check these fields whenever the character changes.

### Populate the reference for actual play

A useful ability row contains the name or link, its action type or trigger, and the detail you tend to forget. Look up the exact feature in your character sheet or the Wanderer's Guide before writing the reminder; the guide must match the rules version and any table-specific changes. If you have not established the ability, leave it blank rather than assume access to it based on class alone.

For spellcasters, add links only to spells that the character actually knows, prepares, or otherwise has access to. Note useful constraints such as concentration or a range when known. Do not use this section as the authoritative tally of remaining resources. For noncasters, adapt the same section to maneuvers, equipment, limited-use features, or similar powers.

In Convictions & Roleplay, record reminders that help you choose actions without scripting your character's decisions. Bonds & Purpose can link to a personal Quest or an important person without copying the entire Quest Board. Personal Open Questions are not a place to record answers the character has not learned.

For our practice adventure, a character who promised to help the Lantern Guild might add the following row under Bonds & Purpose:

```markdown
| [[Mira Vale]] | Promised to return the missing shipment and assist the Guild. |
```

Once the promise is fulfilled, update the reminder as appropriate. Under Personal Open Questions, a character genuinely interested in the blackout might write:

```markdown
| [[The Midnight Lanterns]] | Who would benefit from extinguishing the town's lights? |
```

A character's active goals can evolve without changing the historical journal. Keep earlier decisions and discoveries in the relevant chronicle and Party Member history.

### Keep your workspace useful

Open the campaign dashboard, current Session Journal and Character Reference in separate tabs if helpful. Pin a reference tab when you want to keep it available. The supplied configuration assigns `Ctrl + Shift + P` on Windows to toggling the pin, and `Ctrl + Tab` / `Ctrl + Shift + Tab` to moving between tabs. Use Quick Switcher (`Ctrl + O` in a typical Windows configuration) to find other notes. The reference template also mentions `Alt + 1 / 2 / 3` as personal shortcuts; these are not defined as custom bindings in the supplied hotkeys file, so check **Settings → Hotkeys** before relying on them. Shortcuts can vary with platform or personal configuration.

For general rules, use the DM Screen. The Character Reference should help you act quickly, not require you to search a copy of every rule in the game.

↑ [[#Chapter 7 — Session Journals and Character References|Back to top]]

## 9. Troubleshooting

If a Dataview result seems stale, **reload or reopen the affected note first**. If it remains incorrect, fully close and reopen Obsidian. Then inspect the relevant properties, file paths and filters before attempting to alter a query or script.

| Symptom | What to check |
|---|---|
| New Session warns of unavailable calendar/date | The numbered journal is valid with `Not set` and no `fc-date`. Configure a matching calendar if you use one; update the existing note only if its actual date is known. Older partial template notes need separate review. |
| Journal creation still fails with a calendar present | Check the plugin is enabled and has a valid current year, month and day. Confirm QuickAdd and Templater are enabled. Create from the campaign dashboard, not a nested journal. |
| Template commands appear as literal text or properties are incomplete | The template may not have finished processing. Check Templater and the creation command; preserve any manually entered notes before replacing an incomplete file. |
| New journal starts at 0 or has the wrong number | Confirm Session 0 and existing journals are directly inside the Session Journal folder with the expected type and numeric session numbers. Check whether metadata is indexed. The algorithm uses the maximum, not the first available gap. |
| A fractional interlude causes unexpected numbering | Normal creation uses floor(highest valid session number) + 1; after 2.5 expect 3. Check the generated filename, property and Previous Session link; use fractional numbers deliberately. |
| Previous Session is missing or points to the wrong note | Check the exact preceding number and whether there are duplicate numbers or gaps. The footer was generated once; adjust it to the intended journal when necessary. |
| A journal is absent from the dashboard but visible in the full viewer | The preview shows only ten rows and requires the matching `campaign` field. Verify its number, type, campaign and folder. |
| The Index count differs from the viewer count | Compare the highest whole session number with the number of journal files. Session 0, fractional interludes, gaps and duplicates can produce differences. |
| Journal date differs between views | Check whether `displayDate` exists. Only the campaign preview uses this optional override. The full viewer and standard overview use `date`. |
| In-game date does not change after advancing the calendar | The journal stores a creation-time snapshot. Correct `fc-date` and `gameDate` only if the recorded date itself was wrong. |
| A Session Journal shows Not set for the in-game date | This is supported if there was no valid calendar date at creation. Enter the known date later if appropriate. |
| A dashboard card merges into another or loses its styling | Check the nested callout prefixes and separator lines; compare with an untouched journal template. Check the relevant theme and CSS snippets if the markup is correct. |
| Overview summary is empty but the Log is filled | Enter `summary` separately; it is not extracted from the Log. |
| Mystery does not list the relevant journal | Check the actual wikilink or first/last discovery reference and the journal's type and folder. Review Chapter 6 for the query scope. |
| New Character Reference creates no file | Check that you selected or opened the intended campaign and entered a valid name. An existing reference may have been opened rather than duplicated. |
| My Character Reference opens the wrong note | The dashboard links to the generic `Character Reference.md`; it does not choose among named references automatically. Update the link or use the generic note to navigate to your named references. |
| Reference level or abilities disagree with the character sheet | The reference is manually maintained. Verify the sheet and update the relevant reminder; there is no automatic synchronization. |
| Quick Access links or shortcuts do not work | Check section heading links and your current hotkey configuration; template text is not itself a hotkey binding. |

↑ [[#Chapter 7 — Session Journals and Character References|Back to top]]

## A short practice checklist

- [ ] Review Session 0 and distinguish starting knowledge from later discoveries.
- [ ] Create a normal journal with a valid campaign calendar and confirm its number and dates.
- [ ] Rename the journal to a meaningful title while retaining its number.
- [ ] Enter a summary, fill in the five detail cards, and write a short scene overview and Log.
- [ ] Link an unresolved question to a Mystery and update the relevant Quest and Mystery notes.
- [ ] Open the dashboard preview and full viewer; compare their results with the Campaign Index.
- [ ] Open the generic Character Reference and replace its placeholders with verified character information.
- [ ] Create a named reference using the command palette, then check that creating it again does not overwrite it.
- [ ] Check Quick Access navigation and the link to the DM Screen.
- [ ] Confirm the character sheet remains authoritative for changing resources and mechanics.

> [!note] A final word from the archive
> The perfect chronicle is not necessarily the longest one. It is the one that tells you, six months later, why the party is carrying a lantern into a perfectly well-lit room.

**Previous:** [[z_Documentation/06 - Quests and Mysteries|Quests and Mysteries]]  
**Next:** [[z_Documentation/08 - Maps, Images, and Assets|Maps, Images, and Assets]]  
**Return:** [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]

**↑ [[#Chapter 7 — Session Journals and Character References|Back to top]]**
