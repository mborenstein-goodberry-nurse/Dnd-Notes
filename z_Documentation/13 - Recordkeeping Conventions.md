# Chapter 13 — Recordkeeping Conventions

**Category:** Recommended everyday workflow  
**Audience:** Anyone maintaining readable, dependable campaign records  
**Where to begin:** Any journal or world record you are reviewing  
**Source check:** Reordered handbook, especially Chapters 5–7 and 10–12; current Session Journal and world-note templates; established Migration history and scoped relationship-review examples.  
**Verification:** Source-reviewed conventions and illustrative examples; not a claim that every existing campaign record already conforms.

> [!tip] On the reliability of archives
> There is a considerable difference between "the king is a dragon," "someone said the king is a dragon," and "the party would rather like the king to be a dragon." The royal archivist is advised to distinguish all three.

This chapter collects the recordkeeping conventions introduced throughout the Handbook into a single reference. They are intended to help a reader return to a campaign months later and understand what actually happened, what the characters knew, what was still uncertain, and how the individual records connect.

You do not need to perfect every old note before continuing your campaign. Apply the conventions to new notes, and improve earlier ones when revisiting them or when a correction affects current play.

> [!abstract]- Table of Contents
> - [[#1. Know the difference between a requirement and a convention]]
> - [[#2. Record chronology without inventing precision]]
> - [[#3. Write a neutral chronicle]]
> - [[#4. Give uncertainty somewhere to live]]
> - [[#5. Link intentionally]]
> - [[#6. Keep each layer of a record useful]]
> - [[#7. Maintain properties consistently]]
> - [[#8. Correct carefully, and review only what changed]]
> - [[#9. A portable review checklist]]

## 1. Know the difference between a requirement and a convention

The vault uses properties and links to generate many of its displays. Some formats are necessary for those features to work. Other decisions simply make the archive clearer and more consistent.

| Kind | Examples |
|---|---|
| Functional requirement | Correct `type` and `subtype` where queried; matching campaign/world associations; supported status values; numeric session numbers; valid YAML and structured relationship fields; a valid matching Calendarium calendar when capturing an in-game date. |
| Recommended convention | Chronological history entries; a neutral journal voice; meaningful links; short overview cards; title-only display for session references; consistent uncertainty wording. |
| Flexible presentation | Length of a description, number of scenes, headings in a personal reference, use of additional illustrations, whether a minor encounter warrants a separate note. |

A missing required property may remove a record from a table. A differently worded narrative does not normally break that table. Do not mistake the supplied writing conventions for mandatory software rules.

For the exact property schema, creation methods and supported displays, refer to [[z_Documentation/04 - The Campaign Dashboard|Chapter 4]], [[z_Documentation/05 - People, Places, and Organizations|Chapter 5]], [[z_Documentation/06 - Quests and Mysteries|Chapter 6]] and [[z_Documentation/07 - Session Journals and Character References|Chapter 7]].

↑ [[#Chapter 13 — Recordkeeping Conventions|Back to top]]

## 2. Record chronology without inventing precision

A session has several different dates and identifiers:

| Information | Meaning |
|---|---|
| `sessionNum` | Position of the journal in the campaign's session sequence |
| `date` | Real-world date recorded for the session; check it if the journal was created before or after play |
| `displayDate` | Optional alternate date shown in the campaign dashboard's journal preview; not a replacement for every date field |
| `fc-date` and `gameDate` | Structured calendar date and readable in-game date captured by the regular journal template at creation |
| Note creation or modification time | When a file was made or edited, not necessarily when the party played or learned something |

Keep these distinct. Never substitute a guessed game date just to fill an empty field. If the starting date is uncertain, make that uncertainty explicit in the journal and review the calendar properties; the ordinary template warns and uses `Not set` without `fc-date` when no valid date is available. A historical entry added today may describe a much earlier event.

The recommended order of Campaign History & Knowledge, quest developments, and Mystery discoveries is oldest established event first, newest last. Pre-campaign background belongs before numbered sessions if its timing is known. Fractional session numbers can be useful when an interlude belongs between two whole sessions, but they affect automatic next-session numbering; review the caveats in Chapter 7. Do not silently renumber historical journals merely to eliminate a gap.

Use a session's actual number and title in references. For example:

```markdown
- **Session 1 — [[Campaigns/Example Campaign/Session Journal/Trouble in Briarford|Trouble in Briarford]]:** The party learned that the lanterns went dark at midnight.
- **Session 2 — [[Campaigns/Example Campaign/Session Journal/The Empty Wagon|The Empty Wagon]]:** The party found evidence that a ward deliberately extinguished the lanterns.
- **Session 3 — [[Campaigns/Example Campaign/Session Journal/The Midnight Ward|The Midnight Ward]]:** The party established that the ward concealed a magical doorway.
```

Here the numbers remain outside the links; the displayed links use the journal titles rather than long paths. The full path disambiguates the target. Replace the example campaign folder with your own and verify the files exist. If the exact order of two events is unknown, describe the known sequence without forcing a precise date or scene order.

↑ [[#Chapter 13 — Recordkeeping Conventions|Back to top]]

## 3. Write a neutral chronicle

The journal's Log should make it possible to understand what the party did, why decisions were made, what people said, and what consequences followed. Neutral does not mean humorless or stripped of character. Important jokes, disagreements, reactions and conversations can belong in the narrative when they actually occurred and provide useful context.

Avoid writing motives, private thoughts, causation or certainty that the record does not support. Attribute claims to their speakers and distinguish witnessed action from interpretation.

| Less useful wording | More dependable wording |
|---|---|
| The guild betrayed the party. | Mira reported that the guild withheld the shipment; the party had not verified her claim. |
| The ward was obviously created by the guild. | The party considered whether the guild created the ward; its creator remained unknown. |
| Everyone saw the hidden doorway. | The character who saw the doorway described it to the party. Record who saw it directly if known. |
| The missing courier was killed. | The courier was missing when the party searched the wagon; their fate was unknown. |

These examples illustrate writing choices, not additional established events in Briarford. Do not turn a character's speculation into a setting fact simply because it makes a more satisfying narrative.

Chronicle scenes in the order they occurred. Summaries may condense them; they should not add new conclusions. Preserve meaningful uncertainty at the point where it arose and use the final Questions & Mysteries section for things that remain open. If a question was answered later in the same session, the Log can show its development without treating it as an outstanding question at the end.

↑ [[#Chapter 13 — Recordkeeping Conventions|Back to top]]

## 4. Give uncertainty somewhere to live

A good archive does not require all fields to be filled. It requires readers to understand the basis of the information they encounter.

| Evidence situation | Recommended treatment |
|---|---|
| Directly observed event or established fact | Record it plainly, with relevant journal context. |
| Statement by an NPC or other character | Attribute it; record the statement as something said, not necessarily true. |
| Uncertain recollection | Mark it as tentative and note the source or circumstances when useful. |
| Conflicting accounts | Preserve the competing accounts and their sources; identify the unresolved discrepancy. |
| Inference from clues | Mark it as an inference or theory, not a confirmed discovery. |
| Unknown information | Leave an appropriate property blank or use the supported Unknown status/placeholder; explain uncertainty in prose if important. |
| Later-established answer | Update current records and append the new discovery; keep the earlier journal's historical knowledge intact. |

Avoid overusing hedges when information is genuinely established. Conversely, a strongly held theory is still a theory. Use descriptive certainty values in relationships consistently; they are not a mathematical confidence score and do not replace the narrative evidence.

If the question has a meaningful impact on play, track it in the journal or a dedicated Mystery. If the information is incidental, a brief qualifier may suffice. Not every unknown fact requires a new record.

### Knowledge has an audience and a date

Keep these distinctions explicit:

- What actually occurred, to the extent the record establishes it.
- What a particular character witnessed or was told.
- What the party collectively knows, if shared.
- What players or the game master know outside the characters' experience.

A character who was absent from a scene does not automatically know its discoveries. Record the sharing of information if it happened. A player-only revelation may belong in a clearly labeled OOC section, not in an in-character summary or relationship field that would reveal it. Collapsed callouts are not access controls.

When reviewing older events, preserve the information available at the point being recorded. Current summaries can reflect established later developments, but must not make those developments seem known in earlier sessions. If a shared world record is used across campaigns, label which party or campaign learned something and when.

↑ [[#Chapter 13 — Recordkeeping Conventions|Back to top]]

## 5. Link intentionally

Links provide access to context and, in certain fields, drive the vault's automatic displays. The aim is to make a note useful without turning every sentence into a collection of links.

### Recommended linking rules

Link people, places, organizations, quests, mysteries, artifacts, spells and mechanics when they are meaningfully introduced or relevant to understanding an event. Use verified targets in the correct world or the shared reference library. Where the same name exists in different folders, use a full path and an alias for the displayed text.

For Party Members in journals and history entries, link their first meaningful mention in an independent passage. Relink when the character takes a significant action or appears again after more than one intervening paragraph. Avoid repeated links to the same character within a paragraph unless there is a compelling reason. Do not create self-links in a character's own history just to follow this rule.

For example, a hypothetical scene could begin:

```markdown
[[Mira Vale]] met the party at the Lantern Guild's headquarters. She explained the shipment's expected route and asked whether the wagon had been found. Mira then showed the party the delivery ledger.
```

The first link provides the relevant context. A second link to Mira in the same paragraph is unnecessary. If her role in a later important event warrants another link, add it there. Link the Lantern Guild too if its identity is useful and the correct record exists.

Use aliases to preserve the language of the scene while targeting the established record. A newly revealed identity may justify linking an earlier name to the same note only when the connection is established and doing so does not violate the intended knowledge boundary. Do not replace the earlier name in historical prose merely to match the current filename.

A broken or ambiguous link can be worse than an unlinked name. If the correct target is uncertain, preserve the text and resolve it when there is evidence. Do not create a duplicate rules note simply because the existing spell or creature was filed under a different name.

### Emphasis and table links

Use a verified wikilink for a meaningful gameplay or lore term when a corresponding note exists. Otherwise bold the meaningful term rather than inventing a target. In journals, bold the entire significant mechanical phrase, including any verified link, rather than just its number. Bold monetary amounts as well (costs, rewards, fees and debts). For example:

```markdown
The scout rolls an **[[Arcana]] check of 24**.
The ward requires a **DC 18 [[Wisdom]] saving throw**.
Her **[[Strength]] score decreases by 2**.
He takes **35 fire damage**.
The party advances to **Level 15**.
The material originates from an **Outer Plane**.
The commission costs **50 GP**, with **25 GP** paid in advance.
```

These are illustrative values and link names; verify actual targets in the current vault. If no corresponding note exists, use plain text within the bold phrase. Distinguish a roll total from a DC and an ability score from its modifier. Do not invent mechanical numbers, and avoid bolding incidental numbers that do not aid reading.

Inside a Markdown table, escape the alias separator in a wikilink so it is not read as a column delimiter: `[[Worlds/Example World/People/Mira Vale\|Mira Vale]]`. Outside tables use the ordinary unescaped alias separator. Validate consistent table column counts using unescaped pipes, and inspect live rendering when possible. New note names can also make older short links ambiguous; check affected basenames across the vault and qualify the intended targets, rather than renaming unrelated notes automatically.

When a full path is necessary in ordinary prose, add a concise display alias (for example, `[[Worlds/Example World/People/Mira Vale|Mira Vale]]`) rather than exposing the entire path to the reader. Check aliases in relationship entries as well as prose, using the existing schema and escaping rules. Retain explicit paths when they prevent ambiguity.

### The NEW marker

The Session Journal uses a small inline marker for meaningful first introductions. The established format is:

```markdown
- [[Mira Vale]] <span class="new-tag">new</span>
```

In prose, place the marker immediately after the first meaningful linked name (or name if the note has not been created yet), before punctuation or additional description:

```markdown
The party met [[Mira Vale]] <span class="new-tag">new</span>, a courier of the Lantern Guild.
```

Use it in the relevant dashboard card and at the first meaningful introduction in the journal's narrative or detailed introduction. Do not repeat it in every scene, later mentions or subsequent sessions. A character returning after an absence is not new, and creating a note for an already encountered character does not make their present encounter their first introduction. The marker is a visual convention, not metadata or a query condition.

↑ [[#Chapter 13 — Recordkeeping Conventions|Back to top]]

## 6. Keep each layer of a record useful

The session dashboard, scene overview and Log have different jobs. The following conventions keep them from becoming three copies of the same narrative.

| Section | Recommended content |
|---|---|
| Summary | Short account of the session's most important events and outcomes. |
| Party | Participating characters; distinguish attendance from ongoing roster status. Apply the [[z_Documentation/07 - Session Journals and Character References#Party card grouping and ordering|Party card grouping and ordering standard]]. |
| Locations | Meaningful locations visited or encountered; names and links with NEW markers when appropriate. |
| People & Encounters | Relevant people or encounters; concise names/links and first-introduction markers, not biographies. |
| Gains | Meaningful acquired items, rewards or lasting changes that are worth carrying forward. |
| Conditions | Meaningful continuing conditions or unresolved effects; do not list every temporary combat effect. |
| Detailed Scene Overview | Concise scene-by-scene guide to the session, normally collapsed. |
| Log | Readable chronological account with enough detail to understand decisions and consequences. |
| Questions & Mysteries | Open questions and follow-up matters at the end of the session. |

A temporary effect that mattered during combat belongs in the Log even if it expired before the session ended. A lasting condition that affects next session belongs in the overview as well. If an item was gained and consumed in the same scene, the Log may be enough; the Gains card need not imply it is still owned. Record actual spell slots, health and other changing mechanical resources in the character sheet rather than trying to turn the journal into a second character sheet.

When adding nested callouts, preserve their quote prefixes. Chapter 7 contains the source-format example for the two-column grid. Keep Session details expanded and Detailed Scene Overview collapsed in the standard dashboard layout; a personal change to the reading layout is not a historical event.

↑ [[#Chapter 13 — Recordkeeping Conventions|Back to top]]

## 7. Maintain properties consistently

For fields that drive queries, use the existing names and supported values rather than inventing similar-looking alternatives. Preserve the distinction between a single link and a list of links. For complex lists such as affiliations and relations, use the schema in Chapter 5 and valid YAML indentation.

When a value changes, ask what supports the change. A new appearance may advance an NPC's `statusAsOf`; it does not establish a new affiliation. A renamed Mystery may retain its original `firstSeen` journal. A character can gain a subclass without changing their race or other properties.

For class and subclass, use the separate properties standardized in Chapter 5; the Class line combines them. In a multiclass list, preserve the positional correspondence between classes and subclasses. If the first subclass is not known, for example:

```yaml
class:
  - "[[Cleric]]"
  - "[[Druid]]"
subclass:
  - Unknown
  - "[[Circle of Stars]]"
```

The display is Cleric; Druid (Circle of Stars). Use actual linked rules notes and established values. Do not infer a missing level or subclass from another character's data. If a note includes a historical starting level as supplementary information, preserve it when updating the current level; it is not a required property in the current Party Member template. Keep the current level appropriate to the character and their party, including when a character has left the campaign.

When editing relationships, verify the linked note, relationship direction, role and certainty. A reciprocal entry can clarify a genuinely mutual relationship; an automatically discovered reverse reference is not a reason to duplicate all links. Keep older relationship context in the history if the current relationship changes. Chapter 12 explains the maintenance workflow in more detail.

↑ [[#Chapter 13 — Recordkeeping Conventions|Back to top]]

## 8. Correct carefully, and review only what changed

A typo or wrong link can usually be corrected directly. A substantive historical error warrants more care: identify the source of the correction, preserve relevant prior context, and update only dependent records that are affected. A later revelation is not necessarily a correction of an earlier truthful account of what the party knew then.

For a normal session, review the journal and the records you created or edited. Check YAML validity, supported values, links, related tables and chronological entries. This is a focused check, not an obligation to audit an entire campaign after each game. A broad cleanup of older material is a separate task and should have its own scope and backup.

| Symptom | First useful check |
|---|---|
| Dashboard or table looks stale | Reload or reopen the affected note; restart Obsidian if that fails. Then check source properties and query criteria. |
| Record appears in the wrong campaign | Check the actual `campaign` or `campaigns` association and `world`. |
| Relationship missing or reversed | Check the target, schema and role direction in the note that owns the relationship. |
| Journal chronology seems wrong | Check `sessionNum`, dates and previous-session links rather than sorting by file modification time. |
| A summary contradicts an earlier journal | Determine whether this is a later discovery, an actual historical correction or an unresolved disagreement. |
| A note contains information a character did not know | Move or label the information appropriately; review related summaries and properties for unintended disclosure. |

↑ [[#Chapter 13 — Recordkeeping Conventions|Back to top]]

### Final review of changed records

Review updated entity summaries, descriptions and metadata; keep event chronology in the history. Reconcile mystery summaries with their current questions and resolve answered central questions. Audit journal body emphasis (including monetary amounts and mechanical phrases), NEW tags, shortest unambiguous wikilinks, readable aliases where qualification is required, and escaped alias pipes in Markdown tables. Check nested callout separators as well as the rendered overview. Static checks do not establish live plugin rendering.

## 9. A portable review checklist

Use this short version when reviewing a new journal and its affected world records. It is a recommendation, not a requirement to fill every field.

```markdown
- [ ] Correct record type, campaign/world association, dates and number where applicable.
- [ ] Chronology and current state agree with the established events.
- [ ] Claims, observations, theories and unknowns remain distinct.
- [ ] Character and party knowledge boundaries are respected.
- [ ] Meaningful links resolve; session references show their titles; table aliases are escaped.
- [ ] Significant mechanical phrases and monetary amounts are bolded without inventing values.
- [ ] Affected mysteries and quests retain their separate purpose, supported status and current priority.
- [ ] NEW markers appear at first meaningful introductions only.
- [ ] Overview cards are concise and agree with the scene overview and Log.
- [ ] Affected properties, relationship directions and relevant automatic views checked.
- [ ] Unrelated notes, earlier history and existing valid information preserved.
```

The core user manual and these everyday workflows are enough to maintain a campaign from its first session through an ongoing adventure. The important habit is to preserve useful, accurate records at a sustainable pace. You can return to the individual chapters whenever you need a specific property format or creation procedure.

> [!note] From the archive
> The perfect chronicle is not the one with the most pages. It is the one that allows the party to remember which dragon they promised not to annoy.

**Previous:** [[z_Documentation/12 - Maintaining Your World|Maintaining Your World]]  
**Next (Optional):** [[z_Documentation/14 - Working with AI|Working with AI]]  
**Return:** [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]

**↑ [[#Chapter 13 — Recordkeeping Conventions|Back to top]]**
