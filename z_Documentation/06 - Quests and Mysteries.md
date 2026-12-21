# Chapter 6 — Quests and Mysteries

**Category:** Core functionality, with recommended recordkeeping practices  
**Audience:** An archivist who can create campaign records and connect people, places, and organizations  
**Where to begin:** Your campaign's dashboard  
**Source check:** Development vault (November 30, 2026), Quest, Setup Quest, Mystery, Quest Board, Mystery Viewer and Campaign templates; QuickAdd configuration and creation scripts; associated character and world templates. Cross-checked against existing campaign notes.  
**Verification:** Source-reviewed; the complete example below has not been live-tested in Obsidian.

> [!tip] On the nature of quests
> An objective is something you intend to accomplish. A mystery is something you intend to understand. Adventurers are remarkably adept at acquiring both, usually while attempting to dispose of the first.

> [!abstract]- Table of Contents
> - [[#1. When to use a Quest or a Mystery]]
> - [[#2. Create and maintain a Quest]]
> - [[#3. Create and maintain a Mystery]]
> - [[#4. Connect the records instead of duplicating the information]]
> - [[#5. A connected example: the missing shipment of Briarford]]
> - [[#6. Maintain objectives and questions during an ongoing campaign]]
> - [[#7. Troubleshooting]]
> - [[#A short practice checklist]]

## 1. When to use a Quest or a Mystery

The two types of records serve different purposes, even when they concern the same events.

| Record | Purpose | Example | Location |
|---|---|---|---|
| Quest | Track an objective the party or a character intends to accomplish | Recover the Lantern Guild's missing shipment | `Campaigns/<Campaign>/Quest Board/` |
| Mystery | Track an important question that remains unanswered | Why do the lanterns go dark at midnight? | `Campaigns/<Campaign>/Mysteries/` |
| Session Journal | Record what actually happened during a particular session | The party inspected the shipment's abandoned wagon | `Campaigns/<Campaign>/Session Journal/` |
| General campaign note | Keep related material that does not belong in a more specific note, such as a theory | A possible connection between the lanterns and an old ward | Use the campaign's New Note control |

A quest can be completed without answering a related mystery. A mystery can be answered without completing a related quest. Linking them makes the connection visible; it does not synchronize their statuses. A Mystery exists to gain knowledge and answer its primary questions. An action beyond answering those questions belongs in a related Quest when the party or a character actually adopts that objective. Self-directed and personal objectives are valid quests; do not invent a quest merely because a possible course of action exists.

You do not need to create a Quest for every minor errand or a Mystery for every passing curiosity. Create a dedicated record when an objective or question is worth revisiting across sessions, when it involves several clues or steps, or when losing track of it would make the story harder to follow. A short entry in the Session Journal is sufficient for smaller matters.

↑ [[#Chapter 6 — Quests and Mysteries|Back to top]]

## 2. Create and maintain a Quest

### Create a new Quest

1. Open the **Campaign Dashboard** for the correct campaign.
2. Select **New Quest**.
3. Supply the quest's name and its short headline when prompted. Use an action-oriented title, such as `Recover the Missing Shipment`.
4. The new Quest note opens in `Campaigns/<Campaign>/Quest Board/`.
5. Set its **Mission Type**, **Priority**, and any known associations in the properties. Record the objective and any known steps.
6. Return to the dashboard to confirm the quest appears under **Main Quest** or **Other Active Quests**.

The template starts a normal quest with `status: Active`, `subtype: Other`, and `priority: 5`. It supplies the campaign, world, creation date, and quest number. The creation sequence captures the headline in `summary`. If that prompt was skipped or the summary is missing, enter it in the note's properties.

The full Quest Board also has a **New Quest** button. In the current implementation its macro derives the campaign from the active file's immediate parent folder, so it may not choose the correct destination when launched from the nested Quest Board note. For now, use the Campaign Dashboard for reliable campaign context. If a creation attempt fails or produces an unexpected folder, inspect the file explorer before trying again.

### Understand Quest properties

A property holds structured information that the vault can read. The prose below it provides the story and context. Several properties have corresponding controls in the **Quest Overview**.

| Property | Expected value | Purpose and effect |
|---|---|---|
| `type` | `Quest` | Identifies the note to quest queries; leave the generated value intact. |
| `subtype` | Mission type; defaults to `Other` | The Mission Type selector changes this field. It describes the nature of the objective, not its importance. |
| `priority` | Number 1–5 for regular quests; 0 for Setup | Controls ordering and Main Quest selection. Use a number, not the label. |
| `questNum` | Generated number | Identifies the quest and breaks ties between equal priorities. The first normal quest is usually 1. |
| `status` | `Active` or `Completed` for normal use | Determines whether the quest is in the active selection or Completed table. |
| `summary` | Short text; links are useful where relevant | Shown in the Quest Overview and quest lists. Summarize the objective or its outcome. |
| `campaign` | Exact campaign name | Associates the quest with its campaign's lists. |
| `world` | Exact world name | Used by world-scoped reverse relationship queries. |
| `date` | Real-world creation date | Records when this note was made, not necessarily when the party accepted the objective. |
| `questGiver` | A single link to the known giver, or empty | Shown in the overview and used to identify the giver in related-quest displays. |
| `assigned` | Link to the Session Journal in which the quest was assigned, or empty | Shown in the overview. Set this when the assignment session is known. |
| `party` | Optional: Shared, Material Plane, Shadowfell, or empty | Sands of Desolation: generated empty and shown in the overview; the party assignment controls the Quest Board groups. Use Shared only when both parties have an established responsibility. Do not assign retrospectively just because of participation. |
| `aliases` | List of alternate names: `[]` | Editable Aliases control; preserve established alternate names and old spellings without creating duplicate records. |
| `people` | List of links | People significantly involved in the quest, including PCs or NPCs. |
| `places` | List of links | Locations relevant to the objective. Can populate reverse lists on those places and their parent regions. |
| `organizations` | List of links | Groups involved in the quest. Populates related-quest lists on Organization notes. |
| `mysteries` | List of links | Questions connected to the objective. Populates the Mystery note's Related Quests table. |
| `fc-calendar`, `fc-date`, `fc-category`, `gameDate` | Calendar information | Records the in-game date at creation where available; see below. |
| `tags` | Optional tags | Additional categorization. Not a replacement for the `type`, `campaign`, or relationship fields. |

The `questGiver` field is initialized as an empty list in the current template, but its relationship queries read it as a single link. When a giver is known, use a single linked value; put additional involved people in `people` and explain their roles in the prose. The underlying representation for a single giver is `questGiver: "[[Mira Vale]]"`. Do not put several links into this field and assume the current tables will recognize them all. The Quest Overview displays an em dash (—) for an empty or unset giver and a clickable link when a giver is known. This is a presentation fallback; leave the underlying metadata empty rather than entering a placeholder string.

### Mission type standard

The 13 regular choices are alphabetical, with Other last. The special campaign Setup Quest uses `Setup` exclusively and does not offer the regular mission type selector. New regular quests default to Other until classified.

| Mission Type | Primary objective |
| --- | --- |
| Crafting | Create, modify, or improve an item, magical effect, or other tangible creation. |
| Delivery | Transport something already in the party’s possession to a designated recipient or destination. |
| Diplomacy | Establish alliances, negotiate agreements, or reconcile opposing individuals or factions. |
| Errand/Shopping | Purchase goods, arrange services, or complete a routine task on someone’s behalf. |
| Fetch | Locate, acquire, and secure a designated person, object, or resource, returning it if required. |
| Infiltration | Gain access to or penetrate a restricted, guarded, or hostile location. |
| Investigation | Discover facts, determine whereabouts, identify causes, or establish what happened. |
| Lore | Acquire knowledge about history, mythology, magic, or the nature of the world. |
| Neutralization | Defeat, destroy, disable, or contain an identified threat. |
| Rescue | Free or save an individual or group from captivity, danger, or unwilling confinement. |
| Restoration | Return a person, place, or thing to a desired condition, function, or state. |
| Survival | Endure, escape, or overcome an immediate danger to oneself or one’s companions. |
| Other | Complete an objective that does not meaningfully fit any established mission type. |

**Classify by the primary intended outcome, not every action required to achieve it or a fallback plan.** Fetch acquires/retrieves; Delivery transports an already-acquired target; Rescue frees a target from danger; Restoration restores a condition rather than freedom. Investigation answers a specific question, while Lore gains broader knowledge. Infiltration seeks access, not merely entry as a step toward a different objective. Neutralization stops a threat, while Survival prioritizes enduring or escaping it. Crafting creates/improves, while Restoration returns to a desired condition; commissioned purchases or services are Errand/Shopping. Keep Other for genuinely unmatched or underspecified objectives. Do not force unused categories onto quests.

Mission type is descriptive and does not affect priority, party assignment, completion status or the Main Quest algorithm.

### Dates and the assignment session

The template reads the current date of the Calendarium calendar named for the campaign. When successful, it writes the date into `fc-date` (year, month, day) and its readable form into `gameDate`, with `fc-calendar` identifying the calendar and `fc-category` set to `Quests`. These record the date at creation, not an independently verified date of assignment or completion.

Unlike a standard Session Journal, a Quest can be created without a configured calendar: the template omits `fc-date` and uses `gameDate: "Not set"` if it cannot obtain the date. If you create the note after the session in which the objective was assigned, check whether the recorded date represents what you intend. Set `assigned` to the actual journal, and only correct the in-game date if known. Do not invent a date to fill an empty field. Changing the current calendar later does not rewrite an existing quest's stored date.

### Use the Quest Overview and body

| Section | What to put there |
|---|---|
| Quest Overview | Short summary, completion toggle, mission type, priority, giver, assignment, number and editable aliases. Sands of Desolation also displays its optional Party field; set the assignment in Properties when supported by evidence. Other campaigns do not receive this field automatically. |
| Overview | The objective, its background, and the known conditions for success. |
| Progression | Actionable steps, optionally written as checkboxes. |
| Developments | Significant changes, obstacles, and outcomes, preferably in chronological order with session links. |
| Rewards | Promised and received rewards, clearly distinguished; note any reward still outstanding. |
| Related Entities | Automatically generated links from the structured relationship properties. Do not type entries into the query itself. |
| Additional Details | Relevant supporting information that does not fit elsewhere. |

Example progression:

```markdown
- [x] Speak to Mira Vale about the missing shipment.
- [ ] Inspect the abandoned wagon.
- [ ] Recover the missing lanterns or establish what happened to them.
- [ ] Report the result to Mira Vale.
```

Checking a box in Progression records a step; it does **not** automatically complete the quest. Use the **Completed** toggle (or edit `status`) once the objective is actually complete. If an objective has changed substantially, consider completing the original objective only if its success criteria were met and creating a follow-up quest if needed. Record failure, abandonment, or cancellation honestly rather than marking it Completed solely to hide it. The normal interface does not provide distinct failure or cancellation categories; a custom non-active status removes the quest from both standard Quest Board lists, so retain the outcome in the note and find it via the file explorer or search. Do not use custom statuses unless you understand this limitation.

If an objective is put on the backburner but still intended, keep it Active and adjust priority to reflect the present focus (for example, priority 5 — Neutral). Record the pause and outstanding progress in Developments. Do not mark it Completed or introduce an unsupported On Hold status. Priority describes present pursuit, not necessarily long-term narrative importance.

### How priority determines the Main Quest

The vault does not require you to designate a separate Main Quest. It chooses the eligible active quest with the **lowest numeric priority**, then the **lowest numeric quest number**. The dashboard also uses the filename as a final tie-breaker if both numbers match; the Quest Board sorts by the two numbers only. Keep quest numbers unique to avoid ambiguous ordering.

| Priority | Overview selector | Quest Board / Dashboard label | Use |
|---:|---|---|---|
| 0 | Reserved for Setup | Initial Setup | Initial campaign preparations |
| 1 | Time-Critical | Time-Critical | A significant objective demanding immediate attention |
| 2 | Important | Important | A major objective that is not necessarily immediate |
| 3 | Scheduled | Scheduled | An objective with a deadline or appointed time |
| 4 | Side Quest | Side Quest | A secondary objective |
| 5 | Neutral | Neutral | Default or unprioritized objective |

For example:

| Quest | Number | Priority | Status |
|---|---:|---:|---|
| Setup Quest | 0 | 0 | Completed |
| Recover the Missing Shipment | 1 | 2 | Active |
| Deliver a Message to the Watch | 2 | 2 | Active |
| Purchase Lantern Oil | 3 | 4 | Active |

**Recover the Missing Shipment** becomes Main Quest because it ties for the best active priority and has the lower quest number. If you complete it, **Deliver a Message to the Watch** becomes Main Quest. If you change the message delivery to priority 1, it becomes Main Quest immediately once the view updates. Quest numbers normally remain unchanged throughout the life of the record; changing priority is the appropriate way to change its urgency.

The quest number script takes the highest numeric quest number among Quest notes immediately in the campaign's Quest Board folder and adds one. It is not a count of active quests. Completed quests still participate in numbering. Avoid moving quest notes out of that folder or deleting the highest-numbered record just to tidy the dashboard; that can affect future number assignment.

### Setup Quest and the full Quest Board

The generated Setup Quest has priority 0 and quest number 0 and begins Active. It is intentionally the Main Quest until completed. Review the checklist, fill in the information you know, and use its completion toggle when preparations are finished. You do not need to delete it, change its priority, or exclude it from the Main Quest calculation. See [[z_Documentation/02 - Creating Your First Campaign|Creating Your First Campaign]].

The **Quest Board** heading on the campaign dashboard opens the full board, stored as `Campaigns/<Campaign>/Quest Board/Quest Board.md`. It has three displays:

- **Main Quest:** the highest-priority active quest, embedded as a note so its details can be read directly.
- **Active:** the remaining active quests, ordered by priority and quest number; the Main Quest is not repeated here.
- **Completed:** completed quests, ordered by quest number descending (not by date of completion).

The dashboard itself shows a compact Main Quest table and the remaining active quests. Completed quests remain in the archive and can be opened from the full board. There is no separate active-quest preview limit in the current queries. The board and dashboard filter by exact campaign metadata and Quest type; the dashboard additionally searches the campaign's Quest Board folder, while the full board searches across Campaigns for matching quest records. Keep quests in their intended folder so these views agree.

Some existing records may have `status: Undiscovered`, a convention used to retain objectives not yet known to the party. This is not a normal choice in the completion toggle. Such records are excluded from both the Active and Completed tables, and the Mystery note's Related Quests query excludes them. This is a display filter, **not a secrecy feature**: the files and some reverse relationship tables may still reveal them. For ordinary player records, create the quest when it is actually discovered, or change a pre-existing undiscovered record to Active only when appropriate. Do not use a shared player vault to store secret DM material merely because it has an Undiscovered status.

↑ [[#Chapter 6 — Quests and Mysteries|Back to top]]

## 3. Create and maintain a Mystery

### Create a new Mystery

1. Open the relevant Campaign Dashboard and choose **New Mystery** (in Controls or beside the Mysteries list).
2. Enter a concise name for the question, for example `The Midnight Lanterns`.
3. When asked **What is the question?**, enter a specific question: `Why do the lanterns along Briarford's roads go dark at midnight?`
4. The note opens in `Campaigns/<Campaign>/Mysteries/` and begins Unresolved.
5. Set `firstSeen` to the journal where the question first arose, `lastSeen` to the most recent meaningful discovery if known, and add the relevant people, places, and organizations.
6. Fill in what the party actually knows. Return to the dashboard to confirm that it appears in the open mystery preview, or open the full Mystery Viewer.

The creation script can identify the campaign from an active note inside its campaign folder, creates the Mysteries folder if needed, and rejects empty names, invalid filename characters, and duplicate mystery filenames. Prefer a short title without a question mark; the creation script prompts for the full question and safely serializes it into `summary`. If you already have a note for the same question, update it rather than creating a near-duplicate every time a new clue appears.

### Understand Mystery properties

| Property | Expected value | Purpose and effect |
|---|---|---|
| `type` | `Mystery` | Identifies the record to mystery queries. |
| `campaign` | Exact campaign name | Used by the dashboard and full Mystery Viewer. |
| `world` | Exact world name | Supports world-scoped associations, particularly Place notes. |
| `date` | Real-world note creation date | Not necessarily the date of the first discovery. |
| `summary` | The question in concise text | Displays in The Question and mystery tables. Keep it a question; put answers in the body. |
| `status` | `Unresolved`, `Partially Answered`, `Resolved` | Controls visibility and ordering; editable from the Mystery Overview. |
| `firstSeen` | Link to the earliest relevant Session Journal | Displayed as First Discovered and included in the session-reference table. A fallback for recency sorting. |
| `lastSeen` | Link to the latest relevant Session Journal | Displayed as Last Discovery, included in the session-reference table and used to sort by recency. |
| `people` | List of links | Significantly associated NPCs and PCs; drives their Related Mysteries tables. |
| `places` | List of links | Relevant locations; can populate reverse lists on the Place and its parent areas. |
| `organizations` | List of links | Associated groups, shown in the Mystery's own association lists. |
| `tags` | Optional tags | Additional categorization. |

`firstSeen` and `lastSeen` refer to sessions, not calendar date strings. When the first discovery is also the latest discovery, both can point to the same journal. Leave either unknown value empty. The template does not automatically update these fields as new journals are written. Set them deliberately when the evidence warrants it.

### Use the Mystery body

- **The Question:** displays `summary`; edit the property rather than writing a second, potentially conflicting question.
- **What We Know:** concise established evidence and the current answer, if any. Preserve uncertainty and distinguish what a witness claims from what the party has verified.
- **Discoveries:** chronological clue entries with links to the journals where they occurred. The automatically generated **Sessions Referencing This Mystery** table appears within this section; write your prose outside the code block.
- **Related Quests:** generated from the `mysteries` property of Quest notes, not from a list you must maintain on the Mystery itself.
- **Associated People & Places:** generated lists of people, places, and organizations from the Mystery's own properties.
- **Related Notes:** manually link supporting records, including a separate theory note when useful.

A journal reference table includes Session Journal notes in the same campaign's Session Journal folder that link to this Mystery anywhere in the journal, or that are directly referenced by its `firstSeen` or `lastSeen`. It sorts by numeric `sessionNum` ascending and shows the session number (as a link), journal date and journal summary. It does not extract the particular clue from the journal or automatically write a discovery entry. Link the Mystery from every journal that meaningfully discusses it; the earliest/latest fields alone cannot capture the intervening history.

### Mystery statuses

| Status | Meaning | Example |
|---|---|---|
| Unresolved | The main question remains unanswered. Clues may exist. | The lanterns go dark; nobody knows why. |
| Partially Answered | A meaningful part of the question has been answered, but something material remains unknown. | The lanterns are deliberately extinguished, but by whom and why is unknown. |
| Resolved | The recorded question has been answered to the level justified by the evidence. | The party confirms how and why the ward extinguishes the lights. |

The status does not follow automatically from the number of clues, a quest completion, or a theory. You decide when the evidence supports a change. The template's exact label is **Partially Answered**; older notes using `Partially Resolved` are still recognized by the campaign viewers, but use the current label for new edits. Reopen a resolved mystery if later evidence genuinely undermines its answer; keep the earlier conclusion and its correction in the discoveries rather than silently rewriting history. If the new question is distinct, create a new linked Mystery instead.

**Define the investigative boundary.** Resolve a mystery when its investigative purpose has been fulfilled, not merely when the first question is answered and not only when every conceivable detail is known. Important follow-up questions may remain in the same note if they serve the same investigation. Create a linked successor only when a question is sufficiently distinct and worth tracking; do not close and reopen notes just to divide closely related questions. Preserve previous clues, testimony and knowledge boundaries. For example, identifying a missing person's captor may answer an identity mystery while a rescue quest remains Active; if finding the person's location is central to that investigation, the mystery can remain Partially Answered.

### Dashboard versus Mystery Viewer

The dashboard contains at most ten open mysteries (`Unresolved`, `Partially Answered`, and the recognized older `Partially Resolved` spelling). It sorts them together by the latest linked session number from `lastSeen`, falling back to `firstSeen` if necessary, then alphabetically by filename. Missing or unresolved session references sort as older entries. Merely adding a link in a recent journal does not update this recency ranking unless the discovery property is updated.

Click the **Mysteries** heading to open the full viewer at `Campaigns/<Campaign>/Mysteries/Mysteries.md`. This is a Reference Sheet, not itself a Mystery. It shows all campaign mysteries, including resolved ones, grouped in status order (Unresolved, Partially Answered, Resolved, then unrecognized values), and sorted by the same discovery recency within each group. Its table includes **Mystery**, **Question**, **Status**, and **Last Discovery**. The dashboard omits the Last Discovery column and resolved entries. Neither view requires you to maintain the list by hand.

↑ [[#Chapter 6 — Quests and Mysteries|Back to top]]

## 4. Connect the records instead of duplicating the information

The people, places, and organizations introduced in Chapter 5 are useful here too. The vault's automatic lists use particular properties to discover related records.

| Where to set the link | What it populates automatically |
|---|---|
| Quest → `questGiver` | The Quest Overview and Related Entities (Quest Giver); Related Quests on the linked NPC or PC, within the same world |
| Quest → `people` | Quest's Related Entities (Involved); Related Quests on linked NPCs or PCs in the same world |
| Quest → `places` | Quest's Related Entities; Related Quests on the Place and its ancestor Places in the same world |
| Quest → `organizations` | Quest's Related Entities; Related Quests on the linked Organization |
| Quest → `mysteries` | Quest's Related Entities; Related Quests on the linked Mystery, except for undiscovered quests |
| Mystery → `people` | Mystery's Associated People & Places; Related Mysteries on linked NPCs and PCs |
| Mystery → `places` | Mystery's Associated People & Places; Related Mysteries on the linked Place and its ancestor Places in the same world |
| Mystery → `organizations` | Mystery's Associated People & Places; the current Organization template does not provide a reverse Related Mysteries table |
| Session Journal → a link to the Mystery | Mystery's Sessions Referencing This Mystery table, for journals in the relevant campaign folder |
| Mystery → `firstSeen` or `lastSeen` | Mystery Overview, session-reference table and viewer discovery ordering |
| Quest → `assigned` | Quest Overview; not an automatic list of all sessions involving the quest |

These are directional connections. You do not need to add the same quest to another property on a Person or Place note to make its reverse table work. The reverse table is generated from the source record. A link in prose is still useful for navigation and context, but generally does not substitute for one of the structured fields above. The journal-to-mystery link is an intentional exception: that query examines journal outlinks.

Some reverse lists search across campaigns, rather than only the campaign displayed on your dashboard. Shared-world NPCs and Places can therefore show information from more than one adventure. The Organization quest query and the Person mystery queries match their linked entities without an explicit world filter. Use unambiguous links to the intended records, and check the Campaign column when a note concerns more than one adventure.

For Places, the current queries follow the `parentLocation` hierarchy. A quest linked to a building can appear in that building as **Directly Associated**, and in its town as **Within Area**. Mysteries follow the same concept; the current mystery query compares Place names when walking the hierarchy, so duplicated Place names in the same world can cause ambiguous results. Prefer unique names within a world, and investigate unexpected associations rather than adding redundant links to every ancestor.

↑ [[#Chapter 6 — Quests and Mysteries|Back to top]]

## 5. A connected example: the missing shipment of Briarford

This example continues the fictional town, NPC and organization from [[z_Documentation/05 - People, Places, and Organizations|People, Places, and Organizations]]. Use a practice campaign or adapt the names to your own adventure. It assumes the following records exist and that the relevant Session Journals have been created. The scenario and journal titles are illustrative, not supplied records in the vault.

- **Briarford:** a Place.
- **Lantern Guild:** an Organization headquartered in Briarford.
- **Mira Vale:** an NPC associated with the Guild.

Imagine that in Session 1 (*Trouble in Briarford*), Mira asks the party to recover a missing shipment. The party also learns that the town's lanterns inexplicably go dark every midnight. These are related, but their connection has not yet been proven.

### A. Record the objective

Create a Quest from the Campaign Dashboard named **Recover the Missing Shipment**. Enter the headline: “Recover the missing lanterns and report their fate to Mira Vale.” Set priority to 2 (Important) and mission type to Investigation or Fetch, whichever best fits the objective.

Set the following properties using links to your existing notes. The example below shows an excerpt of the properties in source format; preserve the automatically generated properties in your actual note.

```yaml
subtype: Investigation
priority: 2
status: Active
summary: Recover the missing lanterns and report their fate to Mira Vale.
questGiver: "[[Mira Vale]]"
assigned: "[[Trouble in Briarford]]"
people: []
places:
  - "[[Briarford]]"
organizations:
  - "[[Lantern Guild]]"
mysteries: []
```

A name in brackets should point to a real note. If there are several notes with the same name, select the correct one with Obsidian's link suggestions or use the full vault-relative path.

In **Overview**, explain what Mira requested. Add a few known steps under **Progression**. If she offers payment, record it under **Rewards** as promised, not yet received.

### B. Record the question

Create a Mystery named **The Midnight Lanterns** with the question “Why do Briarford's lanterns go dark at midnight?” Set the following associations:

```yaml
status: Unresolved
summary: Why do Briarford's lanterns go dark at midnight?
people:
  - "[[Mira Vale]]"
places:
  - "[[Briarford]]"
organizations:
  - "[[Lantern Guild]]"
firstSeen: "[[Trouble in Briarford]]"
lastSeen: "[[Trouble in Briarford]]"
```

Under **What We Know**, record the distinction between observation and testimony: Mira reports that the lanterns fail nightly; the party has not yet witnessed it. Under **Discoveries**, add the Session 1 evidence with a journal link.

### C. Link the objective and the question

Return to **Recover the Missing Shipment** and add the Mystery to the `mysteries` property:

```yaml
mysteries:
  - "[[The Midnight Lanterns]]"
```

The association means the question is relevant to the quest. It does not mean the missing shipment caused the midnight darkness. That is still a hypothesis.

In the Session 1 journal, record the assignment and the question where they occurred. Link both records by name. For example, the journal might say that Mira assigned `[[Recover the Missing Shipment]]` and described `[[The Midnight Lanterns]]`. Replace these example links with links to the actual practice records.

### D. Check the automatic results

| Open this note | Expected result |
|---|---|
| Campaign Dashboard | Recover the Missing Shipment is among the active quests (or is Main Quest); The Midnight Lanterns is eligible for the recent open mysteries list. |
| Quest Board | The quest appears as Main Quest or under Active, according to priority. |
| Recover the Missing Shipment | Mira appears as Quest Giver; Briarford, the Lantern Guild and the Mystery appear in Related Entities. |
| The Midnight Lanterns | The quest appears under Related Quests; Mira, Briarford and the Guild appear in its associations; Session 1 appears in the referenced sessions table. |
| Mira Vale | The quest appears under Related Quests and the mystery under Related Mysteries. |
| Briarford | Both records appear in their related sections as Directly Associated. |
| Lantern Guild | The quest appears under Related Quests. The Mystery is linked from its own note; a reverse mystery list is not implemented here. |

If the information does not appear immediately, reload the affected note and check its properties before creating another record.

### E. Follow the story forward

**Session 2 — The Empty Wagon:** The party discovers the shipment abandoned and recovers the lanterns. They report back to Mira, satisfying the objective. They also observe that a ward beneath the road deliberately extinguishes lanterns, but cannot determine why.

- Add the quest outcome to **Developments**, check off the completed steps, and record the reward only if received. Set its status to Completed. It now belongs in the Completed table, not the Main Quest selection.
- Add the new evidence to the Mystery's **Discoveries** and revise **What We Know**. Set its status to Partially Answered, and update `lastSeen` to the Session 2 journal. Keep `firstSeen` pointing to Session 1.
- In the Session 2 journal, link the quest and mystery wherever relevant. Neither the quest's completion nor its removal from the active list removes the connection to the still-open Mystery.

**Session 3 — The Midnight Ward:** The party investigates the ward and confirms that it was built to conceal a magical doorway at midnight. They establish that its design, rather than the theft of the shipment, causes the darkness.

- Add the confirmed answer and the evidence that supports it to the Mystery. Update `lastSeen` to Session 3 and mark it Resolved. Preserve earlier discoveries as they were understood at the time.
- Link the Mystery from the journal. It disappears from the open dashboard preview once refreshed but remains accessible in the full Mystery Viewer, related notes and earlier journals.
- If the party now intends to repair or disable the ward, create a new Quest for that objective. If the identity of the ward's creator remains an important question, consider creating a new Mystery and linking it in Related Notes. Do not keep the original question unresolved solely because it has led to another one.

The result is a record of what the adventurers did, what they learned, and what remains worth investigating. Each note has a different job, without requiring you to maintain the same information in several places.

↑ [[#Chapter 6 — Quests and Mysteries|Back to top]]

## 6. Maintain objectives and questions during an ongoing campaign

A short review after each session is usually enough. For historical reconstruction, perform the same review on the affected quests and mysteries before batch closeout; there is no need to reassess the entire campaign every time. Check whether each investigation has fulfilled its purpose, whether remaining questions belong within that boundary, and whether the party has actually adopted a related actionable objective.

Start with the Session Journal and ask:

- Did the party accept a new objective, change an existing one, or complete one?
- Has a deadline or new complication changed an active quest's priority?
- Did the party receive a reward, or was a reward only promised?
- Was an important question raised, partly answered, fully resolved, or reopened?
- Did a meaningful new discovery change the Mystery's `lastSeen`? Is the relevant journal linked?
- Are there people, places, organizations or mysteries that are now materially associated with a Quest or Mystery?

Update the appropriate records rather than rewriting entire histories. A Quest's summary should still tell a reader what matters about the objective; a Mystery's summary should retain its current central question(s). When adding a substantive investigative question, update the summary to reflect it. Resolve the mystery when its central question is answered; retain secondary historical uncertainties in the evidence rather than indefinitely expanding the mystery. Keep knowledge-gathering questions distinct from actionable objectives, which belong in quests. Keep the more detailed account in the note's history and the Session Journal.

**Recommended recordkeeping:** Separate confirmed information from suspicions, distinguish a witness's claim from a verified discovery, and do not present information the character could not know as if the party had learned it. Keep theories and out-of-character information separate from factual records. Link to supporting records when useful, using a full path with a short display alias if names are ambiguous. For example, `[[Campaigns/Example Campaign/Session Journal/Trouble in Briarford|Trouble in Briarford]]` reads as the journal title while identifying the intended note. Record the numerical session reference outside the link where it adds useful chronological context.

Completing or resolving a record is not the same as deleting it. Retaining old quests and mysteries preserves the adventure's history and lets the relationship tables continue to provide context later.

↑ [[#Chapter 6 — Quests and Mysteries|Back to top]]

### Preserve player theories without promoting them to canon

Record an OOC theory in the appropriate player-knowledge or theory record, with the exact relevant statement, attribution, date or source locator, degree of certainty, and competing explanations where useful. Distinguish a participant’s inference, a GM reaction, explicit GM assent, and an established in-world discovery. A reaction is not confirmation; even explicit OOC confirmation is not automatically character knowledge. Keep OOC evidence in clearly labeled, appropriately restricted sections and cross-reference the theory from affected notes without merging identities or changing canonical relationship properties prematurely. Do not invent discovery dates for OOC-only mysteries. Review supporting and contradictory evidence through play, without a mandatory escalation deadline or spoiler-seeking questions. A collapsed callout is not access control.

## 7. Troubleshooting

For an apparently stale Dataview table, **reload or reopen the affected note first**. If that does not help, fully close and reopen Obsidian. If the display is still incorrect, check the following before editing a query or script.

| Symptom | What to check |
|---|---|
| A new Quest appears in an unexpected folder or has the wrong campaign | Create from the campaign's root dashboard. Check the actual file location and `campaign`/`world` values. The Quest Board's creation button currently depends on a script that assumes the active note is at the campaign root. |
| Quest not visible in the active lists | Check `type: Quest`, exact `campaign`, expected Quest Board folder, and `status: Active`. A Completed quest appears on the full board instead. Other statuses are excluded from both standard lists. |
| Main Quest seems wrong | Compare numeric priorities first, then numeric quest numbers. Setup Quest intentionally wins while active. Do not enter a priority label as the stored numeric value. |
| Quest Overview summary is empty | Check that the headline was captured as the `summary` property. Add it manually if needed. |
| A normal quest has an unexpected or duplicate number | Check the existing `questNum` values and note locations. Numbering reads Quest notes immediately inside the Quest Board folder and depends on Obsidian's metadata index. Do not renumber the entire board solely to fix a display problem. |
| Quest date is missing or incorrect | Verify the matching campaign calendar and its current date; a Quest may legitimately have `gameDate: Not set` and no `fc-date`. For a historical assignment, use `assigned` to link the correct journal. |
| Quest giver shows in the overview but not in a reverse relationship table | Check that `questGiver` is one link, not a list, and that it resolves to the intended character. Check the matching world. |
| All progression boxes are checked, but the Quest is still active | Set the Completed toggle or `status` explicitly. The checklist does not control status. |
| New Mystery creation says the active note must be inside a campaign | Open the campaign dashboard and try again. World notes and the Campaign Index do not provide the required campaign path. |
| Mystery name is rejected or already exists | Avoid invalid filename characters, including question marks; keep the question in `summary`. Search for an existing note before creating a duplicate. |
| Mystery is missing from the dashboard | Open the full Mystery Viewer. Resolved mysteries and open mysteries outside the ten-entry preview do not appear on the dashboard. Check exact campaign, type, folder and status. |
| Mystery is lower in the preview than expected | Verify that `lastSeen`, or its fallback `firstSeen`, links to a Session Journal in the correct campaign folder with a valid `sessionNum`. Recency is based on that reference, not the note's modification date. |
| A journal does not appear under Sessions Referencing This Mystery | Check that the journal links to the intended Mystery or is linked by `firstSeen`/`lastSeen`, is in the correct Session Journal folder, and has `type: Session Journal`. A plain-text mention is not enough. |
| Quest is not listed on a Mystery | Add the Mystery link in the Quest's `mysteries` property. Check that the target resolves and that the Quest is not Undiscovered. |
| A Person or Place doesn't list a related record | Check the Quest or Mystery association property, link destination, and world where applicable. A prose link alone generally does not create these relationships. For inherited Place associations, inspect `parentLocation`. |
| Organization does not show a reverse Mystery list | This is not implemented in the current Organization template. Use the Mystery's Associated People & Places section or a manual link in the Organization note. |

If a file appears in one view but not another, compare the view's scope and filters first. For example, the full Quest Board scans matching quests across Campaigns, while the dashboard scans the intended Quest Board folder. The full Mystery Viewer includes resolved records; the dashboard intentionally excludes them. Different results do not automatically indicate a broken script.

↑ [[#Chapter 6 — Quests and Mysteries|Back to top]]

## A short practice checklist

- [ ] Create a Quest from the Campaign Dashboard and enter its summary, mission type and priority.
- [ ] Confirm that priority and quest number determine the Main Quest, and that completing an objective moves it to the Completed table.
- [ ] Create a Mystery and set its first and latest discovery references to existing journals.
- [ ] Link the Mystery from a Quest and from a relevant Session Journal.
- [ ] Add people, places and an organization through the appropriate association properties.
- [ ] Verify the automatic results on the associated notes and both campaign viewers.
- [ ] Resolve the Mystery and confirm that it remains in the full viewer while disappearing from the open preview.
- [ ] Reload the affected note if its tables appear stale before investigating deeper problems.

> [!note] The final word on mysteries
> A question that has been answered is not a question that should be thrown away. It is a small victory for the archive, and quite possibly the only evidence that the adventurers were paying attention.

**Previous:** [[z_Documentation/05 - People, Places, and Organizations|People, Places, and Organizations]]  
**Next:** [[z_Documentation/07 - Session Journals and Character References|Session Journals and Character References]]  
**Return:** [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]

**↑ [[#Chapter 6 — Quests and Mysteries|Back to top]]**
