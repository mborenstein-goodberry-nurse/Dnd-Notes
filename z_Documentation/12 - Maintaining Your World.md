# Chapter 12 — Maintaining Your World

**Category:** Recommended everyday workflow  
**Audience:** Anyone maintaining an ongoing campaign; players and game masters  
**Where to begin:** A reviewed Session Journal and the campaign dashboard  
**Source check:** Reordered handbook, Chapters 5–7 and 11; November 30 Development templates, December 1 class/subclass framework update, and representative Migration campaign records.  
**Verification:** Source-reviewed workflow; the worked exercise and its resulting displays require a live walkthrough.

> [!tip] On keeping a world in order
> Kingdoms rise and fall, guildmasters retire, and people occasionally become dragons. The conscientious archivist will discover that none of these events reliably updates a property on its own.

[[z_Documentation/11 - Chronicling a Session|Chapter 11]] established how to turn session notes into a chronicle. This chapter takes the next step: maintaining the people, places, organizations and story threads affected by that chronicle. [[z_Documentation/05 - People, Places, and Organizations|Chapter 5]] and [[z_Documentation/06 - Quests and Mysteries|Chapter 6]] remain the detailed references for their fields and displays.

The goal is not to rewrite the world after every adventure. It is to keep the parts that matter accurate enough to use next time, while preserving what the party learned and how it learned it.

> [!abstract]- Table of Contents
> - [[#1. Start with the changes, not the entire world]]
> - [[#2. Decide whether to create, update or simply link]]
> - [[#3. Maintain the current state and preserve the history]]
> - [[#4. Maintain connections rather than duplicating lists]]
> - [[#5. Shared worlds and separate campaign knowledge]]
> - [[#6. Worked example — after The Midnight Ward]]
> - [[#7. When you find an older mistake]]
> - [[#8. A short world-maintenance checklist]]

## 1. Start with the changes, not the entire world

Review the finished journal's summary, five detail cards, Log and Questions & Mysteries. The overview is a useful starting point, but the Log may contain changes that did not warrant a place in the overview. Identify the records actually affected.

| Change in the adventure | Records to consider |
|---|---|
| The party met a new person or visited a new place | NPC or Place; relevant campaign association; journal links |
| A character moved, left the party, returned or died | Person or Party Member; status, location and supporting history |
| A faction gained a leader, changed allegiance or lost members | Organization and any directly affected Person notes |
| The party accepted, progressed or completed an objective | Quest; progression, status, reward and relevant entities |
| A new clue was found or a question answered | Mystery; discoveries, recency and status |
| A character gained an ability, item or level | Party Member or personal Character Reference where relevant; actual character sheet for mechanical state |
| A location was destroyed or occupied | Place status and history; related records only when their own situation changed |

A battle with an ordinary bandit may require nothing more than a journal entry and a link to the existing Bandit rules reference. A battle with the recurring leader of a named faction might require several records. The significance of the event determines the scope.

For a short session, a handful of edits may be all that is necessary. For a significant turning point, keep a scratch list of affected notes and work through it. Do not start by opening every Person or Place in the world.

↑ [[#Chapter 12 — Maintaining Your World|Back to top]]

## 2. Decide whether to create, update or simply link

Search for an existing note before creating one. Check the name, aliases, world, note type and existing description. Two similar names may refer to different people, and two different names may refer to the same person.

| Situation | Recommended action |
|---|---|
| An existing individual was encountered again | Update the existing record if there is something meaningful to add; link it from the journal. |
| A named, recurring or otherwise important individual is new | Create an NPC using the campaign's creation control. |
| The party briefly encountered an unnamed guard | Describe the encounter in the journal; create a separate note only if useful. |
| A creature type is encountered | Link its existing Bestiary entry if available; create an individual NPC only when identity matters. |
| A new name is revealed for a known person | Add an alias to the existing record once the identity is established. Preserve earlier names in historical entries. |
| Two names might refer to the same person | Keep the uncertainty visible. Do not merge their records on a hunch. |
| A clue introduces a question, but not a commitment | Consider a Mystery rather than creating an automatic Quest. |

Names, objects and locations do not become less real because they lack their own note. A journal can preserve a minor detail until it becomes important enough to track separately.

When creating a note after its first introduction, use the relevant historical journal for its discovery context. Its file creation date is not necessarily the date the party first encountered it. Chapter 13 explains the NEW marker and chronological reference conventions in detail.

↑ [[#Chapter 12 — Maintaining Your World|Back to top]]

## 3. Maintain the current state and preserve the history

Most world records are designed to give a useful overview of their current state. Their **Campaign History & Knowledge** section serves a different purpose: preserving the sequence of events and discoveries that led to that state.

| Part of a record | Maintenance rule |
|---|---|
| Summary | Keep a short, accurate description of the latest established state, without inserting unsupported conclusions. |
| Description and background | Maintain durable information and distinguish established background from reports or uncertain recollections. |
| Current properties | Update only when the relevant information is established. Preserve valid existing fields and links. |
| Campaign History & Knowledge | Add a chronological, journal-linked entry for a meaningful development. Retain earlier entries. |
| Additional Details | Preserve useful context that does not belong in the overview or a chronological entry. |
| Out-of-Character Knowledge (where provided) | Keep explicitly player-only or game-master information separate from what characters know. |

For example, suppose a guild was active in Session 4 and disbanded in Session 6. Set its current status to `Disbanded` when that is established, and preserve the Session 4 activity in the history. Do not rewrite Session 4 to describe a disbanded guild. If Session 6 only established that its headquarters was deserted, disbandment may still be uncertain.

### Review the whole affected worldbuilding note

This is a general standard for all worldbuilding records, not just NPCs. Whenever significant new information is established, review all applicable sections and properties of the affected note, including its summary, description, current state, history, relationships, affiliations, mechanics and links. Check the connected records where a change has reciprocal or downstream implications. Review broadly within each affected note, but edit only what the evidence warrants; do not rewrite unrelated content or apply knowledge beyond the approved checkpoint. In a live vault, preserve established later developments when correcting earlier history.

| Record | Additional checks where applicable |
|---|---|
| People and Party Members | Identity, personality, abilities, status, location and relationships |
| Places | Geography, current condition, inhabitants, governance and relevant connections |
| Organizations | Purpose, leadership, membership, activity and status |
| Items, treasures and other things | Properties, charges, custody, condition and usage |
| Deities, patrons and other lore records | Domains, affiliations, followers, known powers and knowledge boundaries |
| Quests and Mysteries | Summary, objectives or primary questions, progression, evidence, priority and resolution |
| Any other worldbuilding record | All applicable sections and metadata |

Use separate journal-linked history bullets for meaningful developments in different sessions, including item acquisition, transfers and expenditure. Keep earlier and newer artwork when both provide meaningful context; identify reference artwork and its provenance without inferring unestablished mechanics, identities or events from an image. Do not discard or replace an older representation merely because a new one is available.

### People: a focused update

Check identity, status, location, affiliations and the relevant history. Distinguish a temporary absence from a departure, and a confirmed death from a presumed death or disappearance. The exact NPC and Party Member status selectors are different; use the values offered by the appropriate note (see Chapter 5).

Where a player’s departure is established, use the Party Member status `Player Departed` rather than leaving the character Active. Keep historical participation and established character fate distinct from player availability. Do not invent a departure date or session; leave the status-date property unset if unsupported and explain the limitation in prose.

`location` represents the last known location in the character overview. It does not mean that the character can never move elsewhere, and `home` is a separate property. Do not update a character's location to the party's destination simply because the party traveled there. If the person was not present, their last known location may remain unchanged.

Use `statusAsOf` as a journal reference supporting the recorded status or relevant information. On NPCs it also controls the recency order of the People Viewer and the dashboard preview. For example, an NPC seen again in a new session may warrant a newer reference even if their status has not changed. Do not replace the historical reference with today's file-edit date. For a Party Member, record the journal supporting a status change; a routine profile edit is not a new story event.

For party characters, maintain race, class, subclass and level according to established information. Use separate `class` and `subclass` properties; their overview displays them together. Keep multiclass lists aligned, using the documented `Unknown` placeholder when needed. Do not derive a level from an impressive spell or infer a subclass from a character's personality. A character who missed a game is not necessarily Away or Departed: attendance in a particular journal and ongoing membership are different facts. If a campaign has multiple adventuring groups, update levels from evidence for the appropriate group rather than assuming all characters advanced together.

### Places: separate geography, condition and map position

Check the Place's current condition, `parentLocation`, map association and any newly established description. A damaged building is not necessarily destroyed; a party's departure does not make a town abandoned. A newly discovered geographical relationship may warrant a parent link without any known map coordinates.

As explained in [[z_Documentation/08 - Maps, Images, and Assets|Chapter 8]], map association and marker coordinates are independent of the geographic hierarchy. Do not add guessed coordinates to make a marker appear. If a new parent relationship is established, check the parent's Locations Within list rather than typing a duplicate list into its generated section.

### Organizations: distinguish membership from leadership

Review `status`, `attitude`, `headquarters`, `leader`, `parentOrganization` and any directly relevant relations. A leader's death does not establish the successor; the loss of one member does not establish that an organization disbanded. A Person's affiliation records membership and role; the Organization's leader property records leadership. Update both where both facts are established, rather than assuming one automatically writes the other.

**Organization status presumption.** Treat an established organization as `Active` unless meaningful evidence calls its continued existence or operations into question. Mere lack of recent encounters, uncertain leadership, lost political authority, or the death of an individual member or leader does not establish organizational dissolution. Use `Unknown` if existence is inadequately supported or substantial contrary evidence creates genuine uncertainty; explain why in prose. Use `Inactive` only for confirmed cessation of operations without established dissolution, `Disbanded` for confirmed dissolution, and `Destroyed` for confirmed elimination as a functioning organization.

Keep `statusAsOf` tied to the latest relevant actual observation or attributed report, not the file-edit date. An Active status may be a reasonable continued-existence presumption with a historical checkpoint; it does not assert recently verified operations, leadership, membership, headquarters, attitude, or political authority. Preserve the distinction between observation and presumption in the history and description.

### Quests and Mysteries: close only what the evidence supports

Maintain the objective in the Quest and the question in the Mystery. Add useful progression or discovery entries with journal links. Use the actual quest status selector and preserve the objective's original meaning. A change in priority can legitimately alter the Main Quest without changing any other Quest's status.

For Mysteries, maintain `firstSeen` as the original established discovery and advance `lastSeen` when new relevant information is established. Use `Partially Answered` when some important part of the question remains open, and `Resolved` when its defined question has been answered. Resolve when the investigative purpose is fulfilled. Related important follow-up questions may remain in the same investigation; a sufficiently distinct question can be recorded separately without automatically reopening the old one. Create or update a linked Quest for an actual actionable objective beyond gaining the knowledge. For a paused but still intended objective, keep the Quest Active, adjust its priority if appropriate and record the pause in Developments. See [[z_Documentation/06 - Quests and Mysteries|Chapter 6]]. Keep earlier discoveries, including incomplete explanations, in chronological order.

↑ [[#Chapter 12 — Maintaining Your World|Back to top]]

## 4. Maintain connections rather than duplicating lists

Many of the vault's tables are generated from the source properties of other notes. Chapter 5 describes the exact formats and reverse displays. Before changing a table, determine which note actually owns the information.

| You want to record | Edit the source of the information |
|---|---|
| A person belongs to an organization | Person's `affiliations` entry |
| An organization is based in a place | Organization's `headquarters` |
| A place belongs within a larger location | Child Place's `parentLocation` |
| An organization belongs within another organization | Child Organization's `parentOrganization` |
| A quest involves a particular NPC | Quest's `people` or appropriate `questGiver` link |
| A mystery involves an organization | Mystery's `organizations` list; do not expect a reverse Mystery table on every Organization note |
| A journal references a mystery | A meaningful link in the Session Journal; the Mystery's session-reference query can discover it |

A Markdown link gives the reader navigation and context. A link in a structured property may additionally drive a query. They are not interchangeable.

### Reciprocal relationships

A personal relationship can have two meaningful directions. For example, if a mentor and apprentice relationship has been established between two characters, the mentor's note can identify the apprentice and the apprentice's note can identify the mentor. Check the wording in each direction. Do not copy the same role label blindly.

Illustrative entries, using existing Person notes:

```yaml
# In the apprentice's properties
relations:
  - person: "[[Tomas Reed]]"
    type: Mentor
    certainty: Confirmed
```

```yaml
# In Tomas Reed's properties
relations:
  - person: "[[Mira Vale]]"
    type: Apprentice
    certainty: Confirmed
```

These are examples of the schema, not additional established Briarford story events. The values of `type` and `certainty` are descriptive; the template does not enforce a fixed vocabulary. Edit or append the relevant entry in the existing list rather than replacing unrelated relationships. A reverse **Referenced By** table may already show the other direction; not every one-way reference needs a reciprocal entry. Record both explicitly when the reciprocal roles carry useful information of their own.

Affiliation membership status is distinct from a person's life status. For example, membership ending does not require changing the NPC's status to Dead or the PC's status to Departed. A former affiliation can be retained with a descriptive membership status and historical context if that information is useful.

↑ [[#Chapter 12 — Maintaining Your World|Back to top]]

## 5. Shared worlds and separate campaign knowledge

NPC, Place and Organization records live in the world and can be associated with several campaigns through their `campaigns` list. Party Member notes, Quests, Mysteries and Session Journals are campaign-specific. Adding an association can make a world note appear in another campaign's dashboard, but does not create a separate copy of the world note.

If two parties visit the same city at different times, a shared current summary may no longer describe the city's condition at both points in the story. Keep clearly labeled campaign histories and dated changes. Do not rewrite an older party's journal merely because a later party has discovered more. Where parallel timelines or different knowledge boundaries make a shared note unsuitable, decide explicitly how to separate the information rather than silently treating the two parties as one.

A collapsed Out-of-Character callout is a reading convenience, not a permission system. If people with different spoiler boundaries share the vault, keep genuinely private information in a separately controlled record or workspace. Do not rely on a collapsed section or a status value to hide it.

↑ [[#Chapter 12 — Maintaining Your World|Back to top]]

## 6. Worked example — after The Midnight Ward

In Chapter 11, the party established that the ward beneath the road extinguished Briarford's lanterns to conceal a magical doorway. The earlier shipment quest was already completed in Session 2. The identity of the ward's creator remains unknown.

Here is a small maintenance pass using only those facts.

### A. Identify the affected notes

Open the Session 3 journal, **The Midnight Lanterns** Mystery, the established road or Briarford Place note if it is useful to record the discovery there, and the completed **Recover the Missing Shipment** Quest for a quick consistency check. Do not update Mira Vale's last appearance or the Lantern Guild's leadership simply because those notes were part of the earlier adventure.

### B. Update the question and its history

The Midnight Lanterns is now `Resolved`. Keep its original `firstSeen` link to *Trouble in Briarford*. Set `lastSeen` to *The Midnight Ward*, the actual Session 3 journal. Update What We Know and append a Session 3 discovery explaining the purpose of the darkness. Preserve the earlier observation from Session 2 that the ward deliberately extinguished the lanterns.

The completed shipment quest remains Completed. No new objective is established by the discovery alone.

### C. Decide what else deserves a note

If the party wants to track the unknown creator, create a separate Mystery with a clear question such as "Who created the midnight ward?" Use Unresolved, and link the new Mystery to the existing discovery and relevant Place or prior Mystery where supported. If this question is only a passing curiosity, the journal's Questions & Mysteries section may be enough for now.

If the road has an existing Place note, add a short entry under Campaign History & Knowledge:

```markdown
- **Session 3 — [[Campaigns/Example Campaign/Session Journal/The Midnight Ward|The Midnight Ward]]:** The party confirmed that the ward beneath the road extinguishes Briarford's lanterns to conceal a magical doorway. The ward's creator remained unknown.
```

Replace `Example Campaign` with the actual campaign folder when practicing, and link Briarford or the Mystery to the verified targets as appropriate. No new geographic parent, marker coordinates, or Place status follows from this discovery.

### D. Check the affected views

The completed Quest should retain its status. The resolved Mystery should no longer appear in the open dashboard preview, but remains available in the full Mystery Viewer. A newly created creator Mystery should appear as an open question if it meets the preview's recency limit. The Place history should link back to the journal, and the journal should preserve the discovery. If a change does not appear, reload the affected note first; restart Obsidian if necessary, then check the relevant property and query criteria.

This maintenance pass may take only a few minutes. Its success is measured by preserving the right information, not the number of notes changed.

↑ [[#Chapter 12 — Maintaining Your World|Back to top]]

## 7. When you find an older mistake

Distinguish a new discovery from a correction to the historical record.

- A **new discovery** changes what the characters know now. Preserve earlier uncertainty and add the new information to the current history.
- A **correction** repairs an earlier recording mistake (for example, a misheard name or an incorrect journal reference). Fix the affected record and any dependent information that is actually wrong. For a meaningful correction, note its basis so the older interpretation does not return later.
- An **unresolved discrepancy** needs a question or explicitly marked uncertainty, not a forced decision.

If renaming or consolidating an established note, check Obsidian's link-update setting, review aliases, and inspect affected links and structured properties afterward. Do not delete the old record until its useful history and relationships have been preserved and its references have been checked. Keep a backup before widespread changes.

↑ [[#Chapter 12 — Maintaining Your World|Back to top]]

## 8. A short world-maintenance checklist

```markdown
- [ ] Start with the reviewed journal; identify only affected records.
- [ ] Search for existing notes and aliases before creating new ones.
- [ ] Update established current properties without overwriting unrelated data.
- [ ] Append meaningful history in chronological order with journal links.
- [ ] Review changes to objectives, discoveries, memberships and locations.
- [ ] Verify relationship targets, role direction and any appropriate reciprocal entries.
- [ ] Preserve uncertainty, prior discoveries and separate party knowledge.
- [ ] Check relevant dashboards and relationship tables; reload the note if stale.
```

**Expected result:** The records needed for the next adventure reflect the latest established information, while earlier journals and history entries still explain how the world reached its present state.

**Previous:** [[z_Documentation/11 - Chronicling a Session|Chronicling a Session]]  
**Next:** [[z_Documentation/13 - Recordkeeping Conventions|Recordkeeping Conventions]]  
**Return:** [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]

**↑ [[#Chapter 12 — Maintaining Your World|Back to top]]**
