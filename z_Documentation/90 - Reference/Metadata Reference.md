# Metadata Reference

> [!info] Reference · All users and maintainers
> Consult this note when creating, editing, troubleshooting, or reviewing a record's properties. It describes the v2 framework, not a requirement to fill every field. The instructional chapters explain how to use each record; this reference explains what its data means and which features depend on it.

*The Archivist advises that a property named `location` may mean quite different things to a cartographer and to a person. Entering the coordinates of a person into the latter's home address is not recommended.*

> [!abstract]- Table of Contents
> - [[#Reading this reference]]
> - [[#Shared properties and data formats]]
> - [[#Campaign]]
> - [[#Session Journal]]
> - [[#Party Member]]
> - [[#NPC]]
> - [[#People and organization relationships]]
> - [[#Place]]
> - [[#Organization]]
> - [[#Quest]]
> - [[#Mystery]]
> - [[#Map]]
> - [[#Character Reference and viewers]]
> - [[#Other templates and rules references]]
> - [[#Presentation and plugin properties]]
> - [[#Dependency and discovery matrix]]
> - [[#Validation and common mistakes]]
> - [[#Source scope and limitations]]

## Reading this reference

**Handbook:** [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]] · **Related:** [[z_Documentation/90 - Reference/Feature Catalog|Feature Catalog]] · [[z_Documentation/13 - Recordkeeping Conventions|Recordkeeping Conventions]]

The property tables identify the expected storage format, the default supplied by the creation template (where applicable), and its consumers. Defaults are not instructions to replace existing values. An empty property may be a useful placeholder rather than an error.

| Mark | Meaning |
| --- | --- |
| Key | Identity, classification or association used to find a record. Preserve it when editing the note. |
| Feature | Needed for a particular display, relationship or operation to work as intended; not necessarily required to save the note. |
| Optional | Descriptive or supplementary information. Populate only when relevant and supported. |
| Generated | Normally set at creation or by a control; edit deliberately if correcting a record. |

These marks are descriptive, not a formal validation schema. Obsidian permits incomplete notes; Dataview and other plugins may then show blank values or omit them. A field can serve several purposes. The types here describe stored YAML rather than a guarantee that Obsidian's Properties UI offers the same editor for every field. Some nested values are best edited in Source mode.

**Source baseline:** `Development Post Editorial Snapshot.zip` (December 2, 2026) for the supplied framework files, including the class/subclass and reusable rules template updates. Earlier Batch 12 snapshots provide the plugin configuration baseline and examples of existing and legacy records. The latest archive deliberately excludes `.obsidian`; current plugin settings and live behavior are not independently verified. See [[#Source scope and limitations]].

## Shared properties and data formats

### Common fields

| Property | Format | Meaning / usage |
| --- | --- | --- |
| `type` | Text | Key. Exact record classification, e.g. `Campaign`, `Session Journal`, `Creature`, `Quest`, `Mystery`, `Place`, `Organization`, `Map`. Do not change to a human-readable variation just for display. |
| `subtype` | Text | Key for some records (`Creature` + `PC` or `NPC`; `Reference` + `Character Reference`); for quests it is the mission category. Its meaning depends on `type`. |
| `world` | Text | Key. Exact world folder name; drives shared record search paths. Not a wikilink. |
| `campaign` | Text | Key. Exact campaign folder name, used by campaign-scoped notes and Maps. Not a wikilink. |
| `campaigns` | List of text | Key for NPCs, Places and Organizations. Each element is a campaign name. Used to determine which campaign dashboards display the shared note. |
| `date` | Real-world date | Generated when templates create a note (normally `MM-DD-YYYY`). Session Journal date represents the session and may need correction. On other record types it is generally creation/record date, not necessarily a discovery or status date. |
| `summary` | Text | Optional, but useful for previews and tables; a concise description, not the whole chronicle. |
| `status` | Text | Feature. Meaning and valid values vary by record type; see individual sections. |
| `statusAsOf` | Single journal wikilink | Optional/feature on NPCs, PCs, Places and Organizations. Establishes the relevant historical checkpoint; NPC lists also use it as an appearance-order proxy. |
| `aliases` | List of text | Optional. Alternative names for Obsidian search/linking. They do not merge identities or create structured relationships. |
| `tags` | List of text or blank | Optional. Obsidian classification; not a substitute for `type`, `subtype`, or campaign associations. |

### Scalar, list and link syntax

Use a scalar for a single text or link value, a YAML list for multiple entries, a number for numerical calculations, and a mapping for structured values. Quoting wikilinks prevents YAML from interpreting brackets as nested lists. Full paths are useful when names collide; aliases after the pipe control the displayed label, not the target.

```yaml
world: Northmarch
campaign: Briarford Adventures
campaigns:
  - Briarford Adventures
  - Tales of the North
statusAsOf: "[[Campaigns/Briarford Adventures/Session Journal/The Midnight Ward|The Midnight Ward]]"
summary: "The guild's headquarters is open again."
aliases:
  - The Lanternkeepers
level: 5
```

This is a syntax illustration, not a complete note and not a recommendation to place both `campaign` and `campaigns` on every record. All example campaign names and paths in this reference are fictional; substitute real targets from the vault.

| Empty syntax | Interpretation |
| --- | --- |
| `home:` | Null / not supplied; preferable to inventing a home. |
| `people: []` | Empty list; useful where queries expect a collection. |
| `summary: ""` | Empty text. |
| `status: Unknown` | An explicit status choice, not the same as a blank value. |

Do not put `Unknown` in a link property just to fill it. The class/subclass positional placeholder is a documented exception. Do not type YAML lists as comma-separated strings when the consuming query expects a list. Do not use Markdown links in place of expected wikilinks unless the specific feature supports them.

### Scope and placement

A note's properties and its folder location work together. Correct metadata in the wrong folder can still leave a record absent from a viewer. Likewise, a note in the correct folder with a mismatched `type`, `subtype`, `campaign` or `campaigns` may be excluded.

A shared world record can participate in multiple campaigns without duplicating the file. Add the relevant name to `campaigns`, not a second copy of the NPC or Place. This association does not mean all campaigns know the same facts. Maintain campaign-specific history and knowledge in the body.

### Status and evidence

A property's value expresses the approved record state, not necessarily absolute omniscient truth. Preserve the evidence and historical qualification in the note's body. Do not use a status to resolve an uncertain identity, claim, or character fate without sufficient evidence. The exact application of ambiguous statuses can be agreed upon by the archivist and their group.

## Campaign

**Template:** `z_Templates/1. Story World Templates/Notes/Campaign.md`  
**Location:** `Campaigns/<Campaign>/<Campaign>.md`  
**Instructions:** [[z_Documentation/02 - Creating Your First Campaign|Creating Your First Campaign]] · [[z_Documentation/04 - The Campaign Dashboard|The Campaign Dashboard]]

| Property | Format / default | Role and consumers |
| --- | --- | --- |
| `type` | Text: `Campaign` | Key. Campaign Index selects these notes. |
| `campaign` | Text: folder name | Key. Builds paths to Party, Quest Board, Mysteries, Session Journal and other campaign records. |
| `world` | Text: selected world | Key. Builds world People, Places, Organizations and Maps paths. |
| `date` | Generated real-world date | Optional record information. |
| `status` | Text: `active` | Feature. Campaign Index groups/sorts by status. |
| `role` | Text: `player` | Optional. Displayed in Campaign Index. |
| `system` | Text: `D&D 5e` | Optional. Displayed in Campaign Index; does not select or enforce an entire rules engine. |
| `banner` | Asset path: `z_Assets/System/RPG Group.jpg` | Feature. Header presentation and source for custom banner inheritance at note creation. |

Campaign Index sort order: `active`, `planning`, `on hold`, then `completed` and `cancelled` at the same rank; other values follow. Alphabetical within rank. The Index normalizes case and whitespace for ranking. These are known sort values, not a closed input selector on the Campaign template.

The Sessions count in the Index is the highest positive whole `sessionNum` among Session Journal notes under the campaign folder, not the count of files. Session 0 and fractional sessions do not increment it. See [[#Session Journal]].

> [!warning] Renaming a campaign or world
> Changing only the `campaign` or `world` property does not migrate folder paths, names in other notes, macro assumptions, or the matching calendar. A rename is a coordinated operation, not just a property edit.

## Session Journal

**Templates:** `Notes/Session Journal.md` and `Notes/Session 0 Journal.md` under Story World Templates.  
**Location:** `Campaigns/<Campaign>/Session Journal/`  
**Instructions:** [[z_Documentation/07 - Session Journals and Character References|Session Journals and Character References]] · [[z_Documentation/11 - Chronicling a Session|Chronicling a Session]]

| Property | Format / default | Role and consumers |
| --- | --- | --- |
| `type` | Text: `Session Journal` | Key. Index, dashboard, Journal Viewer and Mystery recency lookups. |
| `campaign` | Text: current campaign | Key. Dashboard preview and mystery lookups. |
| `world` | Text: current world | Key context. |
| `date` | Generated real-world date | Feature. Overview, full Journal Viewer, dashboard preview fallback. Correct to actual session date if needed. |
| `sessionNum` | Number: generated; `0` for Session 0 | Feature. Numbering, sort order, campaign session count, NPC and mystery recency. Unique within the campaign is recommended. |
| `fc-calendar` | Text: campaign name | Feature. Calendarium calendar association. |
| `fc-date` | Mapping: `year`, `month`, `day` | Feature. Calendarium event date; standard journal creation needs a valid calendar. |
| `gameDate` | Text: calendar-formatted date | Feature. Human-readable overview. Captured at creation, not a live reference to today's in-game date. |
| `fc-category` | Text: `Sessions` | Feature. Calendarium event category. |
| `summary` | Text: blank (Session 0 has starter summary) | Optional/feature. Dashboard preview, Journal Viewer and journal overview. |
| `displayDate` | Optional text; not initialized | Feature. Overrides `date` in the Campaign Dashboard journal preview only. |
| `party` | Optional: empty, Material Plane, Shadowfell, Joint | Sands of Desolation normal journals only; generated empty, never inferred. Historical party level remains body text. |
| `tags` | Blank / list | Optional. |
| Banner fields | Conditional | See [[#Presentation and plugin properties]]. |

```yaml
sessionNum: 3
fc-calendar: Briarford Adventures
fc-date:
  year: 1
  month: 1
  day: 3
gameDate: "January 3, Year 1"
summary: "The party investigated the midnight ward."
```

`fc-date.month` is one-based in the generated YAML; the calendar API's month is incremented by one during creation. It is not a month name. Use the campaign's actual calendar rather than imposing the Gregorian calendar on it. Session 0, normal Session Journals and Quests omit `fc-date` and use `gameDate: "Not set"` if no valid calendar date is available. Normal Session Journal creation warns and continues with valid numbering and other properties. Generated dates require integer year, zero-based nonnegative API month and day at least 1; year zero and negative years can be valid in a custom calendar. Legacy 0/0/0 mappings are invalid placeholders, not dates. Automatically created calendars provide an editable starting point.

### Numbering, counting and links

- The next normal journal number is floor(highest valid existing session number) + 1, not the total count or first gap. Blank/invalid values are ignored. Fractional entries remain deliberate; correct historical numbering and check the next creation result.
- Dashboard preview selects matching `type` and `campaign` under the journal folder, sorts by numeric `sessionNum` descending and shows up to ten.
- The full Journal Viewer selects journal-type notes in that folder and sorts by number; unlike the preview, it does not separately filter on `campaign`. Its count is entries, including Session 0 and fractional sessions.
- Campaign Index counts the highest whole session number. These displays need not agree numerically.
- Previous Session is a generated body wikilink, not a dynamic metadata field. Check it after inserting, removing or renumbering historical journals.

### Dashboard content is not frontmatter

The five detail cards (Party, Locations, People & Encounters, Gains, Conditions), the detailed scene overview, Log, and Questions & Mysteries are body Markdown/callouts. They are not automatically filled by creating `party`, `gains`, `conditions`, `people`, or `locations` properties. Keep the summary short; place detailed information in the appropriate body sections. NEW markers are formatting conventions, not fields. The optional SOD party field is the operational grouping exception and does not fill the cards. Older journal properties such as `location`, `long_rest`, `short_rest` and `art` occur in legacy records; the current dashboard does not rely on them.

## Party Member

**Template:** `Creatures/Party Member.md`  
**Location:** `Campaigns/<Campaign>/The Party/`  
**Instructions:** [[z_Documentation/05 - People, Places, and Organizations|People, Places, and Organizations]] · [[z_Documentation/12 - Maintaining Your World|Maintaining Your World]]

| Property | Format / default | Role and consumers |
| --- | --- | --- |
| `type` | `Creature` | Key. |
| `subtype` | `PC` | Key. Party table and incoming person relationships. |
| `date` | Generated date | Optional creation information. |
| `campaign` | Text: selected campaign | Key. Party table filter. |
| `world` | Text: selected world | Key. Cross-record relationship context. |
| `player` | Text: selected/entered player | Optional. Party table and overview. Use a name or alias appropriate for the group. |
| `race` | Single link or text: blank | Optional. Overview and Party table. Link to the matching rules note when available. |
| `class` | Link/text or ordered list: blank | Optional. Combined Class display in overview and Party table. |
| `subclass` | Link/text or ordered list: blank | Optional. Combined Class display; separate editable field after subclass framework update. |
| `level` | Number: entered at creation | Optional. Overview and Party table. Update with supported progression. |
| `status` | Text: `Active` | Feature. Selector and Party table rank. |
| `statusAsOf` | Single journal link: blank | Optional. Historical checkpoint for status; not used to sort Party table. |
| `home` | Single Place link: blank | Optional. Overview; home differs from last known location. |
| `location` | Single Place link: blank | Optional. Overview, last known location. |
| `affiliations` | List of mappings: `[]` | Feature. Own affiliations and Organization members table. |
| `relations` | List of mappings: `[]` | Feature. Person relationships and incoming relationships. |
| `aliases`, `tags` | Lists: `[]` | Optional. |
| `summary` | Text: blank | Optional record information. |
| `image` | Asset link or path: blank | Optional/feature. Party table thumbnail. Individual overview does not automatically render this portrait in the reviewed template. |
| `startingLevel` | Optional number; not initialized | Observed in existing notes; useful for progression history, no confirmed current overview/table consumer. |
| `party` | Optional: empty, Material Plane, Shadowfell | Sands of Desolation PCs only; initialized empty and displayed in the PC overview. Do not infer assignment. |

### Status values and sorting

The current selector supports the following statuses. The table lists them in the actual dashboard sorting order, not the selector order. The meaning guidance is recommended, not an automated state machine.

| Rank | Status | Intended meaning |
| --- | --- | --- |
| 1 | Active | Currently participating in the ongoing party. |
| 2 | Away | Temporarily separated or away from the party. |
| 3 | Unknown | Insufficient information about the state. |
| 4 | Missing | Whereabouts or fate unknown after disappearance. |
| 5 | Departed | Character left the party or its active story. |
| 6 | Retired | Character withdrew from active adventuring. |
| 7 | Presumed Dead | Evidence suggests death, but not definitively established. |
| 8 | Dead | Death established. |
| 9 | Player Departed | Player left the campaign; does not establish the character's fate. |

Other status strings sort after the recognized values. Within each group, names sort alphabetically. Absence from a single session is not automatically a change of status. The exact application of uncertain cases remains a review decision, not a compulsory inference rule.

### Class and subclass

```yaml
race: "[[Human]]"
class:
  - "[[Cleric]]"
  - "[[Druid]]"
subclass:
  - "[[Life Domain]]"
  - "[[Circle of Stars]]"
level: 5
```

The updated renderer preserves one Class line / column, pairing class and subclass by position when list lengths match. For a multiclass character whose first subclass is unknown, enter `Unknown` at the corresponding position; the renderer hides that placeholder. If list lengths differ, the formatter displays known information without guessing pairings. Scalar single-class values remain supported. Existing legacy combined entries can still render; do not append the same subclass again. Existing notes have to receive the updated display code separately from template changes.

## NPC

**Template:** `Creatures/NPC.md`  
**Location:** `Worlds/<World>/People/`

| Property | Format / default | Role and consumers |
| --- | --- | --- |
| `type` / `subtype` | `Creature` / `NPC` | Key. People Viewer, campaign preview, Place people queries, incoming person relationships. |
| `world` | Text: selected world | Key. World record paths and relationships. |
| `campaigns` | List of text: originating campaign | Key. Campaign NPC preview and People Viewer filter. |
| `date` | Generated date | Optional. |
| `status` | Text: `Unknown` | Feature. Overview and People lists. |
| `statusAsOf` | Single journal link: blank | Feature. Overview and NPC recency sorting. |
| `attitude` | Text: `Unknown` | Feature. Overview selector; describes relationship/attitude according to available evidence. |
| `location` | Single Place link: blank | Feature. Last Known Location and Place's people-at-location table (including descendants). |
| `home` | Single Place link: blank | Feature. Place's residents/home table. |
| `origin` | Single Place link: blank | Feature. Place's origin table. |
| `affiliations` | List of mappings: `[]` | Feature. Person affiliation display and organization membership discovery. |
| `relations` | List of mappings: `[]` | Feature. Outgoing and incoming person relationships. |
| `aliases`, `tags` | Lists: `[]` | Optional. |
| `summary` | Text: blank | Optional. Campaign NPC preview and People Viewer. |
| `portrait` | Asset link or path: blank | Optional/feature. Overview portrait and People table thumbnail. |

**Status selector:** Unknown, Alive, Undead, Dead, Missing, Presumed Dead.  
**Attitude selector:** Unknown, Helpful, Friendly, Indifferent, Mixed, Unhelpful, Hostile.

The campaign preview shows ten NPCs, newest appearance first, and the full People Viewer uses the same ordering without that cap. The query resolves `statusAsOf` to a journal and reads its numeric `sessionNum`; missing or unresolved values fall back to -1. Equal ranks sort alphabetically. It does not use the file modification date or search the prose for the last mention. The lookup is not restricted to the selected campaign's journals, so shared NPCs with checkpoints from different campaigns may not have comparable recency. Preserve accurate status evidence rather than inventing a newer checkpoint solely to change sorting.

Older NPC notes may contain singular `campaign` instead of `campaigns` or extra fields such as `alignment`. The current People filters expect `campaigns`; adding an association list is different from altering the NPC's history.

## People and organization relationships

Use the exact nested keys consumed by the queries. `relations` is the actual frontmatter property, even when headings or prose say "relationships". Each list item describes one structured relationship. These are not interchangeable with ordinary prose links.

### Affiliations

Applicable to Party Members and NPCs. Direction: person -> organization.

```yaml
affiliations:
  - organization: "[[Worlds/Northmarch/Organizations/Lantern Guild|Lantern Guild]]"
    role: Scout
    status: Active
    certainty: Confirmed
```

| Nested key | Format | Meaning |
| --- | --- | --- |
| `organization` | Single Organization wikilink | Target used by the person affiliation and Organization member queries. |
| `role` | Text | The person's role, not necessarily the organization's leader. |
| `status` | Text | State of affiliation, not the person's own status. |
| `certainty` | Text | Degree or basis of confidence. |

Role, status and certainty are descriptive text, not constrained by the Party status selector. `Active` and `Confirmed` are examples rather than mandatory enumerations. Missing display values may fall back to `-` or `Unknown`. The Organization scans world People and Party folders for campaigns in its own `campaigns` list; an affiliation from a PC in an unassociated campaign may not appear. The Organization's `leader` field is separate; setting it does not create an affiliation automatically.

### Person relations

Applicable to Party Members and NPCs. Direction: current person -> related person.

```yaml
relations:
  - person: "[[Worlds/Northmarch/People/Mira Vale|Mira Vale]]"
    type: Mentor
    certainty: Confirmed
```

| Nested key | Format | Meaning |
| --- | --- | --- |
| `person` | Single person wikilink | Target; typically a Party Member or NPC. |
| `type` | Text | Relationship as expressed from the source note's perspective. |
| `certainty` | Text | Evidence qualification. |

Person notes display stored outgoing relations and discover incoming relations from eligible NPC/PC notes in the same world. Incoming results show the relationship as stated by the source, not an inferred inverse. Reciprocal entries are a deliberate editorial choice where both directions are meaningful. For example, a mentor relationship and its inverse should use appropriate role wording. Do not mechanically copy directional labels or create duplicate entries merely because an incoming row already exists. If a relationship points at a special note outside the scanned types/folders, it may be clickable without being discoverable in reverse.

### Organization relations

Applicable to Organizations. Direction: current organization -> related organization.

```yaml
relations:
  - organization: "[[Worlds/Northmarch/Organizations/City Watch|City Watch]]"
    type: Ally
    certainty: Confirmed
```

The organization query uses `organization`, not `person`, for its target. The nested `type` and `certainty` are text just as for person relations. Organization notes discover incoming relations among same-world Organization records. `parentOrganization` is a separate hierarchical link; it does not require a duplicate generic relationship to populate child organization tables.

For more on creating and reviewing connections, consult [[z_Documentation/05 - People, Places, and Organizations|People, Places, and Organizations]] and [[z_Documentation/12 - Maintaining Your World|Maintaining Your World]].

## Place

**Template:** `Things/Place.md`  
**Location:** `Worlds/<World>/Places/`

| Property | Format / default | Role and consumers |
| --- | --- | --- |
| `type` | `Place` | Key. Place dashboard, hierarchy and geographic relationship queries. |
| `world` | Text: selected world | Key. World Places, People and Organizations paths. |
| `campaigns` | List of text: originating campaign | Key. Campaign Places filter. |
| `date` | Generated date | Optional. |
| `status` | Text: `Unknown` | Feature. Place overview and dashboard. |
| `statusAsOf` | Single journal link: blank | Optional. Historical checkpoint, overview. |
| `attitude` | Text: `Unknown` | Feature. Place overview. |
| `locationType` | Text: `Unknown` | Feature. Location category in overview and dashboard. |
| `parentLocation` | Single Place link: blank | Feature. Child locations, campaign tree and descendant-aware relationship queries. |
| `map` | Single Map link: selected primary map | Feature. Associated Map, incoming-link-based marker discovery (in assigned mode). |
| `mapmarker` | Text: blank | Feature. Leaflet marker category; use an existing configured marker type. |
| `location` | Coordinate pair; not initialized by current template | Feature. Note-based Leaflet marker position; not a Place link on this note type. |
| `aliases`, `tags` | Lists: `[]` | Optional. |
| `summary` | Text: blank | Optional descriptive information. |
| `image` | Asset path or link: blank | Optional/feature. Overview and dashboard thumbnail. |

**Location type selector:** Unknown, Site/Monument, House, Shop, Manor/Castle, Camp/Outpost, Small Village, Large Village, Small Town, Large Town, City, Large City, City-State, Sub-Kingdom, Kingdom, Continent, Other.

**Status selector:** Unknown, Active, Abandoned, Destroyed, Ruined, Occupied, Other.  
**Attitude selector:** Unknown, Helpful, Friendly, Indifferent, Mixed, Unhelpful, Hostile.  
**Map marker selector:** blank/Unknown, Capital, Settlement, Landmark, Region/Nature, Danger, Camp/Outpost.

```yaml
parentLocation: "[[Worlds/Northmarch/Places/Northmarch|Northmarch]]"
map: "[[Worlds/Northmarch/Maps/Northmarch Map|Northmarch Map]]"
location: [320, 670]
mapmarker: Settlement
```

`location` is the coordinate pair in Leaflet's map coordinate system (latitude/y, longitude/x for the simple image map), not the name of a place. A Place-to-Map link alone does not supply coordinates. Use the correct map's bounds and avoid assuming coordinates from one map are transferable to another. The current Place template has no initial `location` field; add it when needed. See [[z_Documentation/08 - Maps, Images, and Assets|Maps, Images, and Assets]].

Parent links establish a hierarchy. Place queries walk descendant relationships when collecting NPC locations, homes, origins, organization headquarters, and related quests or mysteries. They do not infer geography from names or a pin position. Avoid self-parenting and loops. Dashboard trees are filtered to records associated with that campaign; a world-level relationship table may therefore show more than the dashboard.

## Organization

**Template:** `Group/Organization.md`  
**Location:** `Worlds/<World>/Organizations/`

| Property | Format / default | Role and consumers |
| --- | --- | --- |
| `type` | `Organization` | Key. Organization discovery. |
| `world` | Text: selected world | Key. World relationship queries. |
| `campaigns` | List of text: originating campaign | Key. Dashboard filter; also supplies Party folders to member discovery. |
| `date` | Generated date | Optional. |
| `status` | Text: `Unknown` | Feature. Overview and dashboard. |
| `statusAsOf` | Single journal link: blank | Optional. Overview and historical checkpoint. |
| `attitude` | Text: `Unknown` | Feature. Overview. |
| `organizationType` | Text: `Other` | Feature. Category. |
| `parentOrganization` | Single Organization link: blank | Feature. Child organizations and dashboard hierarchy. |
| `relations` | List of mappings: `[]` | Feature. Outgoing and incoming organization relations. |
| `headquarters` | Single Place link: blank | Feature. Overview, Organization dashboard, Place headquarters table. |
| `leader` | Single person link (or descriptive text): blank | Optional. Overview; does not automatically create membership or leadership affiliation. |
| `aliases`, `tags` | Lists: `[]` | Optional. |
| `summary` | Text: blank | Optional. Overview. |
| `image` | Asset path or link: blank | Optional/feature. Overview and dashboard thumbnail. |

**Organization type selector:** Guild, Government, Noble House, Military, Religious, Criminal, Political, Secret Society, Company, Adventuring Party, Other.  
**Status selector:** Unknown, Active, Disbanded, Destroyed, Inactive.  
**Attitude selector:** Unknown, Friendly, Neutral, Hostile, Complicated.

Member lists are derived from person `affiliations`, not a `members` property on the Organization. Parent and child relationships use `parentOrganization`; a headquarters link establishes the location connection but does not automatically set all members' locations. Related Quests are found through quest `organizations` links. The current Organization template does not include a reverse Related Mysteries table.

## Quest

**Templates:** `Events/Quest.md`, `Events/Setup Quest.md`  
**Location:** `Campaigns/<Campaign>/Quest Board/`  
**Instructions:** [[z_Documentation/06 - Quests and Mysteries|Quests and Mysteries]]

| Property | Format / default | Role and consumers |
| --- | --- | --- |
| `type` | `Quest` | Key. Quest Board, Dashboard and related quest queries. |
| `subtype` | Text: `Other` | Feature. Mission Type selector. Setup Quest uses `Setup`. |
| `priority` | Number: `5` | Feature. Main Quest and active quest order. `0` reserved for setup. |
| `questNum` | Generated number | Feature. Tie-breaker, completed quest sorting and display. Setup Quest is 0. |
| `date` | Generated date | Optional. |
| `campaign` | Text: current campaign | Key. Board and dashboard filter. |
| `world` | Text: current world | Key. Related world records. |
| `fc-calendar` | Text: campaign name | Feature. Calendarium association. |
| `fc-date` | Mapping of year/month/day; conditional | Feature. Omitted when a valid calendar date is unavailable. |
| `gameDate` | Text: calendar date or `Not set` | Optional generated date display. |
| `fc-category` | `Quests` | Feature. Calendar event category. |
| `pixel-banner-flag-color` | `blue` | Presentation/plugin-specific field; not a quest priority. |
| `status` | Text: `Active` | Feature. Active/completed queries and toggle. |
| `questGiver` | Single person link: template starts `[]` | Feature. Set to a scalar link when known; related people queries expect one giver. The overview displays — for an empty/unset value, without changing metadata. |
| `assigned` | Text or single journal link: blank | Optional. Displayed in quest overview; record assignment context. |
| `party` | Optional: empty, Shared, Material Plane, Shadowfell | Sands of Desolation only: template initializes empty, displayed in overview, used for Quest Board groups. Other campaigns omit by default; do not assume responsibility. |
| `aliases` | List of alternate names: `[]` | Optional. Editable in the regular quest infobox; preserve established aliases. |
| `people` | List of person links: `[]` | Feature. Involved people (separate from giver), reverse Related Quests. |
| `places` | List of Place links: `[]` | Feature. Related places and descendant-aware Place quests. |
| `organizations` | List of Organization links: `[]` | Feature. Related organizations and their reverse quest tables. |
| `mysteries` | List of Mystery links: `[]` | Feature. Quest related entities and Mystery reverse quests. |
| `summary` | Text; not initialized in ordinary template | Feature. Campaign active quest table summary; add when useful. Setup Quest has a generated summary. |
| `tags` | Blank / list | Optional. |
| Banner fields | Conditional | See presentation section. |

### Priority and mission types

| `priority` | Input selector label | Dashboard label |
| --- | --- | --- |
| 0 | Reserved for Setup Quest | Initial Setup |
| 1 | Time-Critical | Time-Critical |
| 2 | Important | Important |
| 3 | Scheduled | Scheduled |
| 4 | Side Quest | Side Quest |
| 5 | Neutral | Neutral |

Main Quest = active quest with the lowest numerical `priority`, then lowest `questNum`. Dashboard additionally breaks ties by filename. The Setup Quest has both values zero, so it intentionally appears as Main Quest while active. Do not exclude it in an attempt to repair this behavior. The full Quest Board scans campaign notes across `Campaigns` and matches `campaign`, while the dashboard scans the current Quest Board folder; misplaced records can produce different results. The board's Completed list sorts by descending quest number.

**Mission type selector (`subtype`):** Crafting, Delivery, Diplomacy, Errand/Shopping, Fetch, Infiltration, Investigation, Lore, Neutralization, Rescue, Restoration, Survival, Other. Alphabetical, Other last; default Other. Definitions and distinctions are in [[06 - Quests and Mysteries#Mission type standard]]. Classify by primary intended outcome. Setup is reserved for administrative setup quests, not exposed in regular dropdowns. The generated Setup Quest separately has `missionType: Setup` and `subtype: Setup`. `missionType` is not the ordinary quest selector's property.

**Status:** The normal control toggles between `Active` and `Completed`. Other statuses can be stored manually but are excluded from those specific lists. `Undiscovered` is recognized by the Mystery reverse quest filter; it is not a universal privacy/spoiler mechanism. A note may still appear in other views or search. Preserve factual progress in the body, not by inventing unsupported status values.

```yaml
questGiver: "[[Worlds/Northmarch/People/Mira Vale|Mira Vale]]"
people:
  - "[[Worlds/Northmarch/People/Mira Vale|Mira Vale]]"
places:
  - "[[Worlds/Northmarch/Places/Briarford|Briarford]]"
organizations:
  - "[[Worlds/Northmarch/Organizations/Lantern Guild|Lantern Guild]]"
mysteries: []
priority: 2
status: Active
```

If the giver also occurs in `people`, the quest's People table deduplicates by target path, preserving the Quest Giver label. Progression, Developments and Rewards are body sections, not generated by frontmatter changes.

## Mystery

**Template:** `Events/Mystery.md`  
**Location:** `Campaigns/<Campaign>/Mysteries/`

| Property | Format / default | Role and consumers |
| --- | --- | --- |
| `type` | `Mystery` | Key. Dashboard, viewer and related mystery queries. |
| `campaign` | Text: current campaign | Key. Viewer and Dashboard association. |
| `world` | Text: current world | Key. World context (particularly Place queries). |
| `date` | Generated date | Optional. Not the recency sorting key. |
| `status` | Text: `Unresolved` | Feature. Dashboard open filter and viewer status ranking. |
| `summary` | Text: prompted question | Feature. The central question shown in lists. |
| `people` | List of person links: `[]` | Feature. Associated people and reverse person mystery tables. |
| `organizations` | List of Organization links: `[]` | Feature. Associated organizations on the Mystery; no current reverse Organization mystery table. |
| `places` | List of Place links: `[]` | Feature. Associated places and reverse geographic mystery tables. |
| `firstSeen` | Single journal link: blank | Feature. First discovery, session cross-reference and recency fallback. |
| `lastSeen` | Single journal link: blank | Feature. Last meaningful discovery, session cross-reference and primary recency input. |
| `tags` | List: `[]` | Optional. |
| Banner fields | Conditional | Presentation. |

**Canonical status selector:** `Unresolved`, `Partially Answered`, `Resolved`. `Partially Resolved` is a legacy-compatible value recognized by the Dashboard and Viewer; use `Partially Answered` for new records. The Dashboard shows up to ten open mysteries; the full Viewer ranks unresolved, partially answered/resolved, resolved, then other values. Within a rank it sorts by recency and name.

Recency is determined by resolving `lastSeen`, falling back to `firstSeen`, to session journal paths in the current campaign's journal index. It is not a file modification date. If neither resolves, the sort value is -1. If a session link exists outside that indexed campaign it cannot supply that recency value. The Mystery's Sessions Referencing This Mystery table also considers journal outlinks to the mystery, not only its two metadata links. Thus a journal can appear in the cross-reference table without setting `lastSeen`.

The related quests table is derived from Quest `mysteries` links (excluding Undiscovered there). There is no need to invent a corresponding `quests` property on Mystery. What We Know, Discoveries and Related Notes preserve the evolving evidence; status alone does not explain what was learned.

## Map

**Template:** `Things/Map.md`  
**Location:** `Worlds/<World>/Maps/`  
**Instructions:** [[z_Documentation/08 - Maps, Images, and Assets|Maps, Images, and Assets]]

| Property | Format / default | Role and consumers |
| --- | --- | --- |
| `type` | `Map` | Key. Map discovery and Apply Map Settings guard. |
| `date` | Generated date | Optional. |
| `world` | Text: selected world | Key. World Map folder and marker folder. |
| `campaign` | Text: originating campaign | Key. Campaign Maps filter. |
| `campaigns` | Optional list of text; not initialized | Alternative/additional association recognized by Maps filter. |
| `summary` / `description` | Optional text; neither initialized | Campaign map table uses summary then description. |
| `map_width_x` | Positive number: 1080 | Image width in px; bounds x and center longitude. |
| `map_height_y` | Positive number: 748 | Image height in px; bounds y and center latitude. |
| `scale_pixels` | Positive number: 48 | Length of calibration scale measured in pixels. |
| `scale_pixels_range` | Positive number: 50 | Distance represented by calibration scale. |
| `mapCalc1` | Number: 1.0416666666666667 | Meta Bind calculated units per pixel. Script independently recalculates from source inputs. |
| `mapUnit` | Text: `miles` | Unit for Leaflet scale. Selector: pixels, feet, miles, km, meters. Map Setup requires a nonblank explicit unit. |
| `mapImage` | Asset path/link; new maps initialize `z_Assets/System/Template Map.jpg` | Selected background image. Blank preserves existing Leaflet image. |
| `mapDisplayHeight` | Positive number: 500 | Map viewport height in px. |
| `mapMinZoom` | Number: -0.5 | Minimum zoom. |
| `mapMaxZoom` | Number: 1 | Maximum zoom. |
| `mapDefaultZoom` | Number: -0.5 | Initial zoom; must be within min/max. |
| `mapZoomDelta` | Positive number: 0.25 | Zoom step. |
| `mapMarkerMode` | Text: `assigned` | `assigned`, `all`, or `manual` (see below). |

The Leaflet code block is separate from YAML. **Apply Map Settings** (`z_Scripts/applyMapSettings.js`) reads these properties and rewrites managed settings in the first `leaflet` block: bounds, height, lat, long, zoom settings, unit, scale, image if selected, and marker discovery lines. It does not regenerate the entire map, change its ID or move existing manual markers. Positive values are required for dimensions, scale inputs, viewport height and zoom increment. Invalid min/max/default zoom, missing world, missing image target, duplicate managed block settings or missing Leaflet block can stop the operation. Changing frontmatter alone is not equivalent to applying the settings.

| Mode | Generated active discovery |
| --- | --- |
| `assigned` | `linksTo` the map's full vault-relative path; incoming links can qualify notes, not only the `map` field. |
| `all` | `markerFolder: Worlds/<World>/Places` |
| `manual` | Both automatic discovery lines commented out. |

The initial template and Apply Map Settings use the current Map note's explicit vault-relative path for assigned mode. Places created from a Map receive that path as their primary map. Map Setup requires explicit numeric settings, unit and marker mode rather than silently falling back to template geometry on a legacy note. Existing manual pins reside in Leaflet's plugin data, not in Place frontmatter. Retain IDs, plugin data and image geometry when maintaining older maps.

## Character Reference and viewers

| Note type | Properties / defaults | Purpose |
| --- | --- | --- |
| Character Reference | `type: Reference`, `subtype: Character Reference`, `campaign` (generated), `character` (blank), `aliases: []`, `tags` blank | Campaign association and optional character reference link. The body is manually maintained; setting `character` does not synchronize abilities or the Class line. |
| People Viewer | `type: Reference Sheet`, `date`, `campaign`, `world` | Queries the current campaign's associated NPCs. |
| Session Journal Viewer | `type: Reference Sheet`, `date`, `campaign`, `world` | Queries the campaign's Session Journal folder. |
| Mystery Viewer | `type: Reference Sheet`, `date`, `campaign`, `world` | Queries campaign mysteries and their journal recency. |
| Quest Board | `type: Quest Board`, `date`, `campaign`, `world`, `banner`, `banner-x: 49`, `banner-y: 62` | Queries active and completed quests; embeds Main Quest. |
| General Note Frontmatter | `type` (derived from enclosing folder), `date`, `campaign`, `world`, `status`, `summary` | Flexible miscellaneous note metadata. No universal structured schema inferred from this template. |

The viewer properties control their query context, not the records themselves. Editing `campaign` in a viewer is not a supported campaign relocation operation. The Dashboard's default Character Reference link is a body link to the standard filename; extra references are maintained separately. Character identity and history belong in the Party Member note; current expendable resources usually belong on the character sheet.

## Other templates and rules references

These are more loosely structured than the primary campaign records. Some templates are available as reference or legacy material rather than the main dashboard creation path. A property existing in one of them does not establish a current cross-vault dependency.

| Template | Declared properties and controls | Notes |
| --- | --- | --- |
| Story World Creature | `type: Creature`, `subtype: Creature`, `date`, `campaign`, `world`, `summary`, `status`, `tags` | Not the NPC/PC classification; not selected by those specific dashboard lists. |
| New Creature / Mechanics Guide Creature (Inline) | `type: Creature`, `subtype: Creature`, `statblock: inline`, `aliases: []`, `source` blank | Campaign-independent inline Bestiary scaffold. Mechanics are in the fenced statblock; populate verified fields and source before use. |
| Mechanics Guide Creature (lookup) | `type: Creature`, `subtype: Creature`, `aliases: []`, `source` blank | Looks up a registered creature by the generated note title. Does not declare `statblock: inline`. |
| Mechanics Guide Feat | `type: Feat`, `subtype: Normal` | Change `subtype` to `Racial` when appropriate; source and prerequisite belong in the body. |
| Mechanics Guide Magic Item | `type: Magic Item`, `subtype` blank, `rarity: []`, `attunement: false` | Reusable Treasure record, distinct from a campaign Item. Source and variant-specific requirements belong in the body. |
| Item | `type: Item`, `date`, `campaign`, `world`, `subtype`, `rarity`, `attunement: false`, `aliases: []`, `summary`, `tags: []` | Editable Type, Rarity, Attunement and Aliases. Item types: Armor, Equipment, Consumable, Material, Potion, Ring, Rod, Scroll, Staff, Wand, Wondrous Item; unknown is blank. Rarities: Common, Uncommon, Rare, Very Rare, Legendary, Artifact; unknown is blank. Boolean false is the working default until a requirement is confirmed, not evidence of its absence. |
| Vehicle | `type: Vehicle`, `date`, `campaign`, `world`, `summary`, `status`, `transport: null`, `transportType: null`, `aliases: []`, `tags` | Transport: Land, Water, Air, Space, Time, Dimensional, Other. Type: Animal, Cart, Construct, Ship, Airship, Spaceship, Timeship, Other. Free-text status/summary and editable aliases. |
| Old Place | `type: Group`, `date`, `campaign`, `world`, `attitude`, `tags`; controls for `status`, `size`, `summary` | Legacy classification, not current `Place`/`locationType`. Do not use this as a substitute for the current Place template. |

### Magic item reference properties

| Property | Format / default | Purpose |
| --- | --- | --- |
| `type` | Text: `Magic Item` | Reusable rules classification. |
| `subtype` | Text, initially blank | Armor, Potion, Ring, Rod, Scroll, Staff, Wand, Weapon or Wondrous Item. |
| `rarity` | List, initially `[]` | All applicable rarity values; use the source, including variant-specific rarities. |
| `attunement` | Boolean: `false` | Whether attunement is required, not whether a character is currently attuned. |

Verify these values against the source; keep item mechanics, variant-specific requirements and source attribution in the body. General Treasure articles do not require this schema. For examples and the dedicated template, see [[z_Documentation/09 - DM Screen and the Wanderer's Guide#Magic item reference properties|Magic item reference properties]].

### Spell reference properties

The two spell formatting templates (`Spell.md` and `Spell (Paste Template).md`) generate their frontmatter from clipboard text. Preserve capitalization of the generated field names.

| Property | Format | Purpose |
| --- | --- | --- |
| `type` | `Spell` | Classifies spell note. |
| `Level` | Number or blank | Spell level; numbered level lines and school-first cantrip lines are recognized (`0` for a cantrip). Verify generated values against the source. |
| `School` | Text or blank | Magic school extracted from source. |
| `Class` | List of text | Spell-list classes extracted from source. |
| `Subclass` | Blank or list | Optional subclass access information; template initializes blank. |
| `Ritual` | Boolean | Generated ritual classification. |
| `Concentration` | Boolean | Generated concentration classification. |
| `aliases` | Blank or list | Alternative names. |

These are spell reference fields, not the lowercase `class` and `subclass` fields on a Party Member. Spell-list tables in the current library are static Markdown; adding metadata to a spell note does not automatically add it to every table. Verify parsed text against the intended rules edition. The updated Feat, Creature and Magic Item templates declare their own frontmatter as described above. Other Mechanics Guide templates may be body-only scaffolds; inspect the selected template rather than assuming one universal rules schema. Fantasy Statblocks' fenced YAML is separate from note frontmatter; consult [[z_Documentation/09 - DM Screen and the Wanderer's Guide|DM Screen and the Wanderer's Guide]] for creature lookup and inline statblocks.

## Presentation and plugin properties

Presentation settings should not be mistaken for story facts or relationship fields. The current framework uses a mixture of banner settings, CSS snippets, callout flags, and plugin state.

| Property / element | Format | Scope |
| --- | --- | --- |
| `banner` | Asset path or supported plugin value | Campaign header, Quest Board and conditional inheritance. |
| `banner-height` | Number | Height emitted by `getCampaignBanner.js` (380 for regular journals, quests and mysteries). |
| `content-start-position` | Number | Emitted with inherited banner height. The configured display may use another content-start property; verify the actual rendering instead of assuming they are synonyms. |
| `content-start`, `banner-x`, `banner-y`, `banner-radius`, `banner-fade` | Optional presentation settings observed in existing notes | Plugin-specific layout adjustments; do not normalize them indiscriminately. |
| `banner_y`, `cssclasses`, `session-hero` | Properties observed on Campaign Index | Index appearance / custom styling context. Preserve existing conventions; not campaign record identity fields. |
| `portrait`, `image`, `mapImage` | Asset link or path | Note-specific image selection. Refer to the respective record table. |
| `fc-calendar`, `fc-date`, `fc-category` | Calendarium properties | In-game chronology, not real-world `date`. |
| `mapmarker`, `location` (Place) | Marker category and coordinates | Leaflet note-based marker discovery; not general-purpose narrative location fields. |

The campaign banner helper reads the current Campaign note at creation. If the banner is absent or equals the default RPG Group path, it emits no inherited properties. Existing notes retain their saved banner fields. The dashboard's ornamental frame and session detail cards use body callouts and CSS, not a replacement frontmatter schema. For layout and image instructions, see [[z_Documentation/08 - Maps, Images, and Assets|Maps, Images, and Assets]].

## Dependency and discovery matrix

Use this table to work backward from a missing display to the controlling properties. It describes the reviewed template implementation, not a promise that every older campaign note uses that code.

| Display | Search scope / key filter | Controlling fields |
| --- | --- | --- |
| Campaign Index | `Campaigns`, type Campaign | `status`, `system`, `role`, `campaign`; journal `sessionNum` for count |
| Campaign Main Quest | Current Quest Board folder, type Quest, matching campaign, Active | `priority`, `questNum`, `status` |
| Full Quest Board | Campaigns tree, matching campaign, Quest | `status`, `priority`, `questNum` |
| Dashboard journal preview | Current Session Journal folder, type and campaign | `sessionNum`, `displayDate` or `date`, `summary` |
| Full Journal Viewer | Current Session Journal folder, type | `sessionNum`, `date`, `summary` |
| Dashboard Party | Current The Party folder, Creature/PC, campaign | `image`, `player`, `race`, `class`, `subclass`, `level`, `status` |
| NPC preview / People Viewer | World People folder, Creature/NPC, campaigns list membership | `statusAsOf` -> `sessionNum`, `portrait`, `location`, `status`, `summary` |
| Dashboard Places | World Places folder, Place, campaigns list membership | `parentLocation`, `image`, `locationType`, `status` |
| Dashboard Organizations | World Organizations folder, Organization, campaigns list membership | `parentOrganization`, `image`, `headquarters`, `status` |
| Dashboard Maps | World Maps folder, Map, singular or plural campaign association | `campaign` / `campaigns`, `summary` / `description` |
| Mystery preview / Viewer | Campaign Mysteries folder, type and campaign | `status`, `firstSeen`, `lastSeen`, `summary`, linked journal numbers |
| Person relationships | Stored outgoing plus same-world NPCs and PCs | `relations[].person`, `type`, `certainty` |
| Organization members | World People plus Party folders for organization's campaigns | Person `affiliations[].organization`, `role`, `status`, `certainty` |
| Organization hierarchy / relations | World Organizations | `parentOrganization`, `relations[].organization`, `type`, `certainty` |
| Place sublocations | World Places | `parentLocation` |
| Place people / headquarters | World People NPCs, World Organizations; place hierarchy | NPC `location`, `home`, `origin`; Organization `headquarters`; `parentLocation` |
| Person Related Quests | Same-world Quests | `questGiver`, `people` |
| Place Related Quests | Same-world Quests and descendant hierarchy | `places`, `parentLocation` |
| Organization Related Quests | Quest organization associations | `organizations` |
| Person / Place Related Mysteries | Mystery associations; Place query checks world and hierarchy | `people`, `places`, `parentLocation` |
| Mystery Related Quests | Quest mystery associations; excludes Undiscovered | `mysteries`, `status` |
| Mystery Session references | Current journal folder | Journal outlinks, Mystery `firstSeen`, `lastSeen` |
| Leaflet note-based pins | Selected discovery mode | Place `location`, `mapmarker`, incoming links or folder |

## Validation and common mistakes

When a record doesn't appear where expected:

1. Reload/reopen the affected note. If it is still stale, restart Obsidian before assuming the data or query is broken.
2. Confirm the record is stored in the correct folder and uses the expected `type` and `subtype`.
3. Check exact `world`, `campaign` and `campaigns` values. Compare against the source campaign note.
4. Check the relevant field's format (scalar, list, link, number or mapping). Ensure the YAML delimiters, quoting and indentation are valid.
5. Resolve each referenced note. A display alias does not repair an incorrect path. Check for duplicate basenames.
6. Inspect the specific consumer in the dependency matrix. A record may intentionally be omitted by status, a preview cap or a campaign association filter.
7. Only then inspect the query, template or plugin configuration. Older notes may have a different query than the current template.

### A scoped review checklist

- [ ] Required identity and association fields match the record's type and folder.
- [ ] Unknown information remains unknown; empty fields have not been filled with guesses.
- [ ] Real-world dates and calendar dates are not conflated.
- [ ] Numeric fields are valid numbers; ordered class/subclass lists retain their intended pairing.
- [ ] Link targets exist, including images and calendar/session references where applicable.
- [ ] Nested lists use correct key names, direction and evidence qualification.
- [ ] Appropriate reciprocal relationships have been considered, not blindly added.
- [ ] Status changes retain their historical context in the body.
- [ ] Any generated views affected by the change have been checked in Obsidian.

For file-based or AI-assisted review, distinguish static checks from actual plugin rendering. A parseable YAML document is not proof that a query returns the intended rows. Do not rewrite all legacy notes merely to match current templates; make deliberate, scoped corrections. See [[z_Documentation/17 - The AI Collaboration Guide|The AI Collaboration Guide]] for approval and reconciliation practices.

## Source scope and limitations

This reference covers the reviewed v2 Story World templates, their primary frontmatter-driven displays, the spell formatting templates, and relevant plugin-facing fields. It does not enumerate every property supported by Obsidian or every installed plugin, every custom legacy field, or every mechanic in the rules library. Extra fields such as `alignment`, `startingLevel`, `legacyTags`, and historical reconstruction bookkeeping can exist without being consumed by the current primary displays.

Source files reviewed include the 22 Story World Markdown templates, the updated Mechanics Guide rules templates, `Campaigns/Campaign Index.md`, `z_Scripts/applyMapSettings.js`, and `z_Scripts/getCampaignBanner.js`. The current Party Member and Campaign templates match the separate subclass update. Historical campaign snapshots distinguish existing values from template defaults. This is a static source reference; no scripts, templates, settings or campaign records were changed. The latest snapshot excludes `.obsidian`; live behavior and current plugin configuration remain separate validation tasks.

**Return:** [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]] · [[z_Documentation/90 - Reference/Feature Catalog|Feature Catalog]]

[[#Metadata Reference|Back to top]]
