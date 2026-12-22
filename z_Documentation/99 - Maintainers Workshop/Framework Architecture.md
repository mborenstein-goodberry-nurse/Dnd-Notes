# Framework Architecture

**Category:** Maintainer's Workshop  
**Audience:** Maintainers and interested customizers  
**Scope:** The v2 framework, before the planned visual redesign  
**Verification:** Static source review of `Development Post Editorial Snapshot.zip` (December 2, 2026), compared with Development 12 and the subsequent class/subclass patch. Configuration and macro registry details remain based on the earlier Batch 12 `.obsidian` snapshot; the latest archive intentionally excludes it. Live plugin execution has not been independently inspected.

> [!info] Read this when changing the machinery
> This reference maps the components that cooperate to create and display notes. It is not a prerequisite for running a campaign. For ordinary operation, start with [[z_Documentation/01 - Getting Started|Getting Started]]. For a malfunction, start with the [[z_Documentation/90 - Reference/Troubleshooting Reference|Troubleshooting Reference]] rather than rewriting a script.

*The Archivist advises that understanding the machinery beneath the archive is useful. Removing it to see whether the archive still works is a somewhat less efficient means of acquiring that understanding.*

> [!abstract]- Table of Contents
> - [[#1. Architecture at a glance]]
> - [[#2. Folder and file responsibilities]]
> - [[#3. Runtime contracts and sources of truth]]
> - [[#4. QuickAdd macro registry]]
> - [[#5. Script inventory]]
> - [[#6. Template inventory]]
> - [[#7. Campaign creation lifecycle]]
> - [[#8. Session and quest creation lifecycle]]
> - [[#9. World records and character creation]]
> - [[#10. Query and relationship architecture]]
> - [[#11. Map architecture]]
> - [[#12. Presentation architecture]]
> - [[#13. Configuration and state boundaries]]
> - [[#14. Change impact matrix]]
> - [[#15. Compatibility and known limitations]]
> - [[#16. Maintainer verification checklist]]

**Return:** [[z_Documentation/99 - Maintainers Workshop|Maintainers Workshop]] · [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]

**Companion references:** [[z_Documentation/90 - Reference/Metadata Reference|Metadata Reference]] · [[z_Documentation/90 - Reference/Plugin Reference|Plugin Reference]] · [[z_Documentation/90 - Reference/Troubleshooting Reference|Troubleshooting Reference]]

## 1. Architecture at a glance

The vault is a collection of Markdown files and supporting assets, not a separate campaign database. Obsidian indexes their properties and links. Plugins and local JavaScript coordinate note creation, data entry, queries and display. The framework supplies the conventions that allow these components to cooperate.

```mermaid
flowchart TD
    A[Campaign Index or Dashboard] --> B[Buttons or command palette]
    B --> C[QuickAdd macro]
    C --> D[User script: context, validation, variables]
    D --> E[QuickAdd template step or direct creation]
    E --> F[Templater: properties, links, filename]
    F --> G[Markdown record]
    G --> H[Obsidian metadata cache and Dataview index]
    H --> I[Queries and automatic tables]
    G --> J[Markdown, callouts and CSS]
    K[Calendarium state] --> F
    L[Meta Bind controls] --> G
    G --> M[Leaflet or Fantasy Statblocks blocks]
    N[Plugin-owned data] --> M
```

This represents the usual creation path, not a promise that every command uses every stage. For example, the Character Reference script writes a note directly, Map Settings edits an existing block, and ordinary property editing bypasses the creation pipeline.

| Layer | Responsibility | Does not automatically do |
| --- | --- | --- |
| Markdown and YAML | Store campaign facts, links, prose and embedded configuration | Verify historical accuracy |
| Obsidian | Resolve files, links, cache properties, render Markdown | Infer missing campaign associations |
| QuickAdd | Orchestrate steps, prompt for input and expose commands | Maintain all records after creation |
| Templater | Resolve creation-time expressions and helper calls | Update previously generated notes when a template changes |
| Dataview | Read and display indexed information | Write missing metadata or infer reciprocal relations |
| Meta Bind | Provide interactive controls that edit note properties | Populate unrelated notes automatically |
| Leaflet / Calendarium / gameplay plugins | Feature-specific rendering and state | Replace the underlying campaign chronicle |
| CSS and theme | Control appearance of supported markup | Repair missing quote nesting or broken data |

Treat the actual Markdown record as authoritative for recorded campaign information. Plugin-owned calendar and marker data have their own authority for those features. The rendered dashboard is a derived view, not a separate authoritative copy of the record. A rendering problem does not necessarily indicate lost data.

## 2. Folder and file responsibilities

| Path from vault root | Responsibility | Change considerations |
| --- | --- | --- |
| `Campaigns/Campaign Index.md` | Landing page, handbook link, campaign creation and cross-campaign list | Shared framework entry point; check count and status sorting |
| `Campaigns/<Campaign>/<Campaign>.md` | Campaign identity, dashboard and creation controls | Generated from Campaign template; contains its own queries |
| `Campaigns/<Campaign>/The Party/` | Campaign-specific party records | Preserve actual character metadata and histories |
| `Campaigns/<Campaign>/Session Journal/` | Session records and full journal viewer | Preserve chronology, filenames, calendar metadata and prose |
| `Campaigns/<Campaign>/Quest Board/` | Quests and Quest Board viewer | Includes Setup Quest, not just narrative quests |
| `Campaigns/<Campaign>/Mysteries/` | Mystery records and viewer | Preserve status and discovery references |
| `Campaigns/<Campaign>/People.md` | Full campaign NPC viewer | References shared world records; not a second NPC store |
| `Campaigns/<Campaign>/Other/` | General campaign notes | Contents depend on user needs |
| `Worlds/<World>/People/` | Shared world NPCs | Campaign associations determine campaign visibility |
| `Worlds/<World>/Places/` | Shared geography and Place records | Parent location, map association and coordinates are independent |
| `Worlds/<World>/Organizations/` | Shared organizations | Links and structured affiliations support related displays |
| `Worlds/<World>/Maps/` | Interactive map notes | Map IDs, images, coordinates and plugin marker state matter |
| `DM Screen/` | Campaign-neutral quick reference | Mostly static Markdown; do not inject campaign-specific state |
| `The Wanderer's Guide to the Multiverse/` | Shared rules and gameplay reference library | Maintain separately from an individual's campaign history |
| `z_Assets/` | Images, decorative resources and other attachments | Distinguish shared system assets from campaign artwork |
| `z_Templates/` | Source templates for new notes and formatting tasks | Changes usually affect future notes only |
| `z_Scripts/` | Local JavaScript helpers and actions | Inspect both QuickAdd and Templater callers |
| `z_System/` | Supporting system files, default calendar, workspace preset and older instructions | Not every file is active runtime code |
| `z_Documentation/` | Handbook, reference notes and maintainer material | The documentation itself is not a runtime dependency |
| `.obsidian/` | Obsidian settings, plugin configuration/data, themes and snippets | Contains both framework settings and user/campaign state |

The Development 12 snapshot contains these roots except that individual campaign/world content may be absent or limited. Working vaults can additionally contain reconstruction materials and other user-created directories. Do not move those directories merely to match this diagram.

### Shared worlds and campaign context

A world may serve more than one campaign. Party members and story-specific objectives belong to their campaign, while shared NPCs, places and organizations belong to the world. Their `campaigns` associations determine which campaign dashboards discover them. Maps are world-level notes with their own campaign context. Read the actual schema for each type instead of normalizing all properties to `campaign` or `campaigns`.

Moving a note may affect both its links and folder-based discovery. A link that still opens correctly does not prove a query will still find the note. See [[z_Documentation/05 - People, Places, and Organizations|People, Places, and Organizations]] and the Metadata Reference.

## 3. Runtime contracts and sources of truth

### Three different types of evaluation

| Syntax or mechanism | Evaluated by | Timing |
| --- | --- | --- |
| `{{VALUE:World}}` and other QuickAdd variables | QuickAdd | During a choice or macro's template step |
| `<% ... %>` and `<%* ... %>` | Templater | When the template is executed |
| `tp.user.getThisCampaign(tp)` | Templater user script | During template execution |
| `dataview` / `dataviewjs` fenced blocks | Dataview | When the note is rendered and refreshed |
| Inline Dataview expressions | Dataview | At display time |
| Meta Bind inputs | Meta Bind | When the control is used |
| `leaflet` / `statblock` blocks | Relevant plugin | At render time, using stored configuration |
| Callout markup and CSS | Obsidian, theme and snippets | At render time |

Do not confuse a QuickAdd placeholder with a property name. Variable names are case-sensitive in JavaScript and the macro configuration. The new campaign script provides both upper- and lower-case variants for subsequent steps; that does not make all other variables interchangeable. When modifying a template, trace the actual value producer before changing the consumer.

### Two JavaScript entry conventions

QuickAdd user scripts commonly export a function accepting `params`, whose `app`, `quickAddApi`, `variables` and sometimes `obsidian` members provide context. The macro's next step receives shared `variables`. Templater helpers commonly export a function accepting `tp`, and may use the Obsidian `app` global. Some helpers depend on Dataview's API or Templater's other helpers.

A conceptual example of the QuickAdd contract (not a new installed script):

```js
module.exports = async (params) => {
    const { app, variables } = params;
    const file = app.workspace.getActiveFile();
    if (!file) throw new Error("Open a campaign first.");
    variables.examplePath = file.path;
};
```

These scripts run in the Obsidian environment. Running them directly with Node is not a meaningful functional test unless the necessary runtime objects are mocked. A syntax check is useful but establishes syntax only.

### Generated copies are independent

A dashboard contains the queries copied into it when created. A Party Member note contains its own overview. A journal contains its own callouts. Changing the source template does not retrofit these files. For any enhancement, identify whether the new template suffices, whether existing notes need a scoped migration, or whether the change is entirely a presentation change through shared CSS.

Do not overwrite an existing campaign or world note with an empty new template as a shortcut to upgrading its layout. The narrative and metadata are the content the framework exists to preserve.

## 4. QuickAdd macro registry

The configuration source is `.obsidian/plugins/quickadd/data.json`. Choices are stored under `choices`; macro steps are nested in each Macro choice's `macro.commands`. The `Campaign Buttons` Multi choice groups the eight primary creation macros. The snapshot contains thirteen command-enabled Macro choices. A button generally names its command through `action QuickAdd: Macro - …`.

The following table documents the actual configured sequence, with template choices shortened to their source filename. `→` means the next configured step, not an automatic dependency outside the macro.

| Command name (QuickAdd prefix omitted) | Configured steps | Normal output or effect |
| --- | --- | --- |
| Macro - New Campaign | `prepareNewCampaign` → Campaign → `reloadView` → `createCharacterReference` → Setup Quest → Quest Board → Session Journal Viewer → Mystery Viewer → People Viewer → Session 0 Journal → Open campaign → `collapseAndReveal` → reveal current file | New campaign and associated world folders, starter calendar if available, initial records |
| Reload Page | `reloadView` | Rebuild active leaf |
| Macro - Apply Map Settings | `applyMapSettings` | Rewrite managed values in active map block |
| Macro - New Session Journal Entry | `getThisGameFilename` → Session Journal | New journal under campaign Session Journal folder |
| Macro - New NPC | `createPeopleFolder` → NPC | Shared-world NPC |
| Macro - New Place | `createPlaceFolder` → Place | Shared-world Place |
| Macro - New Quest | `getThisGameFilename` → Quest → Capture - Quest Summary → `reloadView` | Campaign quest and captured headline |
| Macro - New Mystery | `prepareMystery` → Mystery | Campaign mystery |
| Macro - New Map | `createMapFolder` → Map | World map |
| Macro - New Organization | `createOrganizationFolder` → Organization | Shared-world organization |
| Macro - New Note | `getThisGameFilename` → Note Frontmatter | Campaign Other note |
| Macro - New Party Member | `prepareNewPartyMember` → Party Member | Campaign party member |
| Macro - New Character Reference | `createCharacterReference` | Named personal quick-reference note |

The New Quest capture step writes `summary: "{{VALUE:Headline}}"` after `status: Active` in the active file. If the template changes that line, changes its initial status, or already creates a summary property, review the capture step as well. The snapshot's capture step is configured not to create the insertion point if it is absent.

QuickAdd choices have their own IDs, distinct from IDs of macro objects and their steps. Preserve choice IDs where possible during edits because configured hotkeys can refer to them. The Reload Page choice ID is `02273120-6a17-46f5-95c9-4ce91a62f760`, used by the Mod+R binding in `.obsidian/hotkeys.json`. Verify actual bindings rather than assigning every advertised shortcut by assumption.

### When a command fails

Inspect the button action, the registered choice, the ordered steps, script paths, template paths and variables in that order. A macro can fail after creating folders or a partial file. It is not a transaction with automatic rollback. Check the destination before retrying. Preserve any useful data already written.

## 5. Script inventory

All 25 JavaScript files under `z_Scripts` are listed here. Classification is based on direct references in the supplied QuickAdd macro registry and current Story World template sources (including the subclass patch), not exhaustive proof that a script is unused elsewhere in a user's vault. Before deleting a helper, also search existing notes, personal macros and other settings.

### QuickAdd action and preparation scripts

| Script | Active configured caller | Responsibility / contract |
| --- | --- | --- |
| `prepareNewCampaign.js` | New Campaign | Prompts campaign and existing/new world; validates names; creates folders; attempts starter calendar; exposes `Campaign`, `World`, `campaign`, `world`, `campaignFolder`, `worldFolder`. |
| `prepareNewPartyMember.js` | New Party Member | Requires exact dashboard context; prompts character, player and level; rejects duplicate; suggests highest positive integer level (or 1); exposes `character`, `player`, YAML-safe `playerYaml`, `campaign`, `world`, `level`. |
| `createCharacterReference.js` | New Campaign; New Character Reference | Creates generic or named reference using the existing Character Reference template; checks for an existing target; supports selection of a campaign if context is unavailable. |
| `createPeopleFolder.js` | New NPC | Reads world from active note and campaign from its parent folder; prompts name, creates world People path, checks duplicate; exposes `world`, `campaign`, `peopleFolder`, `npcName`. |
| `createPlaceFolder.js` | New Place | Accepts dashboard or Map context; assigns the active map's exact vault-relative path as `primaryMap` when appropriate; exposes `world`, `campaign`, `placesFolder`, `placeName`, `primaryMap`. |
| `createOrganizationFolder.js` | New Organization | Accepts dashboard or Map context; prepares world Organizations path; exposes `world`, `campaign`, `organizationsFolder`, `organizationName`. |
| `createMapFolder.js` | New Map | Reads world and campaign from dashboard context; prompts name and prepares world Maps path; exposes `world`, `campaign`, `mapsFolder`, `mapName`. |
| `prepareMystery.js` | New Mystery | Locates campaign from active path; prompts name and central question, validates name, prepares folder; exposes `Campaign`, `Mystery`, YAML-safe `mysteryQuestionYaml`. |
| `getThisGameFilename.js` | New Session Journal Entry; New Quest; New Note | Derives `folderName` from active file's parent and sets `thisGameFilename` using older session counting logic; current Session Journal choice instead uses literal `New Session` and renames in Templater. |
| `applyMapSettings.js` | Apply Map Settings | Requires complete explicit map properties (no fallback legacy geometry), validates numeric limits, resolves selected image, updates managed first Leaflet block, handles marker modes, checks file has not changed before writing. |
| `reloadView.js` | Reload Page; New Campaign; New Quest | Calls `app.workspace.activeLeaf.rebuildView()`; depends on active leaf/runtime API. |
| `collapseAndReveal.js` | New Campaign | Collapses explorer folders deepest first using internal `fileItems` and `setCollapsed`, then reveals active file. Version-sensitive presentation/navigation convenience. |

`getThisGameFilename.js` remains active because of the folder variable it supplies. Its older count of notes with `type === 'session'` is **not** the current journal number generator or Campaign Index count. Do not repair journal numbering by changing that old count without first tracing the current template.

### Direct Templater helpers

| Script | Direct current template callers | Responsibility / contract |
| --- | --- | --- |
| `getThisCampaign.js` | Campaign-scoped notes and viewers, older Creature/Item/Place/Vehicle templates | Determines campaign from folder structure; ordinarily uses second path component. |
| `getThisWorld.js` | Same families of templates | Resolves campaign dashboard path and reads its `world` from metadata cache. |
| `getThisGameNum.js` | Session Journal; indirectly `getLastGameTitleAlias.js` | Scans direct Session Journal children of matching type; ignores invalid/blank numbers; returns floor(maximum valid nonnegative session number) + 1 (or 0 when none). |
| `getThisQuestNum.js` | Quest | Scans direct Quest Board children with Quest type; ignores blanks and invalid/noninteger/negative numbers; returns maximum valid questNum + 1 (or 0). |
| `getLastGameTitleAlias.js` | Session Journal | Uses next number minus one; finds exact numeric match and returns path plus display-name alias; sentinel when none. |
| `getCampaignBanner.js` | Session Journal, Quest, Mystery | Reads campaign banner; emits YAML only for a nonempty non-default string; writes `banner`, `banner-height`, `content-start-position`. |

### Retained helpers with no direct current macro/template reference found

| Script | Observed behavior | Maintainer consideration |
| --- | --- | --- |
| `completeQuest.js` | Assigns `tp.file.status = "complete"` | Not the current Meta Bind status control; do not rely on it to write YAML. |
| `createMysteriesFolder.js` | Creates campaign Mysteries folder from `variables.Campaign` | Campaign preparation now creates it; mystery preparation also ensures it exists. |
| `createWorldSessionbtn.js` | Returns literal Templater expression calling `getThisGameNum` | Older helper, no direct current reference found. |
| `getCampaignList.js` | Queries older `type: world` and `type: session`, emits Markdown table | Current Campaign Index has its own DataviewJS query. |
| `getLastGameTitle.js` | Queries and sorts session journals, returns second-last path | Current journal explicitly calls `getLastGameTitleAlias`, not this helper. |
| `getSessionDate.js` | Uses older `type: session` count and real-world date formatting | Current Session Journal captures dates directly through template logic. |
| `getThisDate.js` | Reads older internal Calendarium data using folder name, returns numeric date components or zeroes | Current regular and Session 0 templates use named calendar API instead. |

This inventory totals 12 QuickAdd scripts, six directly referenced Templater helpers and seven retained helpers. These categories describe verified references, not an instruction to remove the final seven files.

## 6. Template inventory

The snapshot contains 38 Markdown templates: 22 under `1. Story World Templates`, 15 under `2. Mechanics Guide`, and one at the template root. QuickAdd uses a subset; the remaining templates support reference formatting or older/manual creation methods. Template names that are identical in separate folders refer to different files.

### Story World Templates

All paths in this table are relative to `z_Templates/1. Story World Templates/`.

| Template | Role / creation route |
| --- | --- |
| `Creatures/NPC.md` | New NPC; world-level person record and related displays |
| `Creatures/Party Member.md` | New Party Member; character metadata and overview; subclass patch supplies combined Class display |
| `Creatures/Creature.md` | Older/general campaign-context creature template, not current New NPC choice |
| `Creatures/New Creature.md` | Campaign-independent inline creature scaffold, identical to the Mechanics Guide Creature (Inline) template; no direct macro reference found in the earlier configuration |
| `Events/Quest.md` | New Quest; numbering, overview and captured summary |
| `Events/Setup Quest.md` | New Campaign; priority 0, questNum 0, initial setup checklist |
| `Events/Mystery.md` | New Mystery; question, discovery/history sections, related records |
| `Group/Organization.md` | New Organization; membership, hierarchy and relationship displays |
| `Notes/Campaign.md` | New Campaign; buttons, previews and Party table; subclass patch updates renderer |
| `Notes/Character Reference.md` | Read by `createCharacterReference.js`; manual at-the-table information |
| `Notes/Mystery Viewer.md` | New Campaign; complete mystery index |
| `Notes/People Viewer.md` | New Campaign; full campaign-filtered NPC index |
| `Notes/Quest Board.md` | New Campaign; quest listing and creation button |
| `Notes/Session Journal Viewer.md` | New Campaign; full journal list |
| `Notes/Session 0 Journal.md` | New Campaign; pre-campaign baseline and optional calendar date |
| `Notes/Session Journal.md` | New Session; date capture, numbering, dashboard and Log |
| `Notes/Note Frontmatter.md` | New Note; lightweight campaign-associated record |
| `Things/Map.md` | New Map; Leaflet configuration and interactive setup fields |
| `Things/Place.md` | New Place; current world-level geographic record |
| `Things/Old Place.md` | Older place format; not current New Place template |
| `Things/Item.md` | General item template, no current creation macro |
| `Things/Vehicle.md` | General vehicle template, no current creation macro |

### Mechanics Guide and other templates

| Folder | Files | Intended scope |
| --- | --- | --- |
| `2. Mechanics Guide/Abilities/` | `Feat.md`, `Spell.md`, `Spell (Paste Template).md` | Formatting reusable abilities and spell records |
| `2. Mechanics Guide/Dangers/` | `Creature.md`, `Creature (Inline).md`, `Disease.md`, `Hazard.md`, `Poison.md`, `Trap.md` | Reusable creature and hazard reference formats |
| `2. Mechanics Guide/Equipment/` | `General Equipment Article.md`, `Mundane Armor_Shield.md`, `Mundane Item.md`, `Mundane Weapon.md`, `Magic Item.md`, `Vehicle.md` | Reusable equipment reference formats |
| `z_Templates/` | `Mondster.md` | Retained template with original spelling; no current creation macro references found |

For library formatting and statblock procedures, consult [[z_Documentation/09 - DM Screen and the Wanderer's Guide|DM Screen and the Wanderer's Guide]]. The current Creature lookup and inline templates use campaign-independent properties and source attribution; the Feat and Magic Item templates now have explicit frontmatter. Both spell formatting templates recognize school-first cantrip lines as level 0 in addition to numbered levels. These are manual reference creation formats, not new QuickAdd macros; the current macro configuration was not included in the latest upload. Many library indexes and the DM Screen are static Markdown, so a newly created reference may need manual inclusion in the relevant list.

## 7. Campaign creation lifecycle

The Campaign Index's Add New Campaign button invokes `Macro - New Campaign`. `prepareNewCampaign.js` first validates the supplied name, prevents an existing campaign root from being reused accidentally, and lets the user choose an existing world or create one. The script creates missing campaign and world subfolders. Existing world folders are preserved.

### Calendar preparation

The script then attempts to create a basic calendar by reading `z_System/Default Campaign Calendar.json`, assigning a campaign-matching name and fresh IDs, and calling Calendarium's internal `settings$.addCalendar` method. It verifies that the new calendar is retained. An existing exact-name calendar is preserved, not reset. If the method or template is unavailable, creation continues with a warning. This specific integration is version-sensitive, and should be tested against the installed Calendarium version before changing it.

See [[z_Documentation/99 - Maintainers Workshop/Automatic Campaign Calendars - Development Notes|Automatic Campaign Calendars - Development Notes]] for the dedicated design and testing notes.

### Generated artifacts

The QuickAdd sequence creates the dashboard, generic Character Reference, Setup Quest, three folder viewers and People Viewer, then Session 0. The folder viewers are Quest Board, Session Journal and Mystery Viewer. The final steps open the dashboard and adjust explorer navigation. The macro creates records through distinct steps, not by copying a complete campaign folder.

Session 0, a regular journal and a Quest tolerate a missing calendar: they record `gameDate: "Not set"` and omit `fc-date` if no valid date is available. A regular journal also warns without aborting generation. The Setup Quest prompts the archivist to review the calendar and other initial information.

### Change implications

- Renaming the campaign folder convention affects `getThisCampaign`, `getThisWorld`, macros, dashboard path assumptions, viewers, calendar name resolution and existing notes.
- Adding a viewer requires its template, the new-campaign macro step, dashboard navigation, correct query context and a strategy for existing campaigns.
- Modifying the calendar default changes future calendars, not existing ones.
- Changing Setup Quest priority or status may affect Main Quest selection. The existing reserved priority and number are intentional.

For the user-facing creation sequence see [[z_Documentation/02 - Creating Your First Campaign|Creating Your First Campaign]].

## 8. Session and quest creation lifecycle

### Regular Session Journal

1. New Session calls `getThisGameFilename.js` to supply the destination campaign folder; the configured template choice creates a placeholder named `New Session`.
2. Templater's regular journal template resolves the campaign from its path and uses `window.Calendarium.getAPI(campaignName)` to get the date and display text. Missing or invalid dates produce a warning and allow the rest of the journal to generate.
3. The template generates `type: Session Journal`, real-world date, campaign/world, numeric session number, `fc-calendar`, `fc-date`, `gameDate`, `fc-category` and summary. When a valid date is available it converts the API month from zero-based to one-based for `fc-date`; otherwise it omits `fc-date` and uses `Not set`.
4. The template obtains a custom inherited banner if appropriate and renames the file to `Session <number>`.
5. `getLastGameTitleAlias` resolves an existing previous journal using the next number minus one, if found. The footer is generated once.
6. Markdown callouts provide the journal structure; inline Dataview expressions display properties. The archivist fills the detail cards, scene overview and Log manually.
7. Dataview discovers the newly indexed record in campaign displays.

The creation script’s legacy count, current numeric helper, and display counters are independent. Normal journal generation captures the next whole number above the maximum valid session number once for metadata, filename and Previous Session lookup. The Campaign Index deliberately uses the highest positive whole number; the full Journal Viewer counts entries. Review historical chronology separately from automated numbering.

Session dates and inherited banners are captured, not synchronized continuously. Rewriting the template to read the current calendar on every render would change the meaning of a historical record.

### Quest creation

The New Quest macro reuses `getThisGameFilename` for the destination, creates a Quest note, captures the summary after the literal status line, then reloads the view. `getThisQuestNum` supplies the next number. The Main Quest is selected among active quests using lower numeric priority first, then lower quest number, then name as a stable fallback. Setup Quest is a normal participant with intentional priority 0 while active. Completing checkboxes is independent of setting the quest's status.

The New Quest button within the nested Quest Board deserves a smoke test: the shared folder helper derives campaign context from the active note's parent path and can therefore identify the wrong destination when invoked from that nested viewer. The campaign root dashboard is the supported safer route in the current documentation. The same helper is used for New Note and New Session. Avoid claiming those commands are context-independent without changing and testing the helper.

See [[z_Documentation/06 - Quests and Mysteries|Quests and Mysteries]] and [[z_Documentation/07 - Session Journals and Character References|Session Journals and Character References]].

## 9. World records and character creation

NPC, Place, Organization and Map macros collect active-note context and pass shared variables to template choices. The world-level file is created once and linked to campaigns through the appropriate metadata. The NPC script uses the active parent folder for its campaign; Place and Organization scripts specially handle a Map note's campaign property. Place creation from a Map also supplies a map link; coordinates are still separate. The New Map script expects dashboard context.

The Party Member script is stricter: it verifies the exact campaign dashboard path, checks metadata and rejects duplicate character paths. The suggested level comes from existing positive integer levels in the Party folder, not a separate authoritative campaign-level timeline. The user confirms or changes that suggestion. Do not extend this heuristic into a universal automatic level-up mechanism.

The later subclass patch changes both `Creatures/Party Member.md` and `Notes/Campaign.md`. It keeps `class` and `subclass` as separate properties while rendering both in one Class display. Positionally aligned lists support multiclass characters. Missing or mismatched information must not create fictitious associations. Existing character notes and dashboards need their own scoped upgrade; updating the templates is not sufficient.

The Character Reference script supports two contexts: campaign creation supplies `variables.Campaign` for the generic file, while standalone use determines or prompts for a campaign and character name. The script reads the Character Reference template, replaces the literal `%%CAMPAIGN_YAML%%`, `%%CAMPAIGN_TEXT%%` and `%%CAMPAIGN_NOTE_PATH%%` tokens, and fills the character name for standalone creation. It writes a separate note directly through Obsidian rather than invoking a QuickAdd template choice. No automatic character-sheet or Party Member synchronization is implemented. Keep individual character references independent of the campaign-neutral DM Screen.

## 10. Query and relationship architecture

Most queries live inline inside the Markdown templates or existing notes. There is no centralized Dataview query library in the inspected v2 configuration. When changing a filter, locate every copy and corresponding view rather than expecting a single template edit to update all existing dashboards.

| View / owner | Query scope and data contract | Architectural implication |
| --- | --- | --- |
| Campaign Index | `Campaigns` folder; exact Campaign and Session Journal types; session paths grouped under campaign root | Index count is maximum whole session number, not a record count |
| Campaign dashboard quest section | Campaign Quest Board; Quest type, campaign, active status, priority and number | Quest Board has separate queries; update both if selection rules change |
| Campaign dashboard mysteries | Campaign Mysteries and referenced session numbers; open preview | Full viewer has a separate complete listing including resolved records |
| Campaign dashboard Journals | Campaign session folder, type and campaign context; preview | Full viewer filters type within the folder, counts entries and uses `date`; preview supports `displayDate` |
| Campaign dashboard Party | Campaign party folder, character subtype/association and status; class/subclass renderer | Separate Party Member overview has its own display code |
| Campaign dashboard People | World People folder, NPC type/subtype and campaign association; `statusAsOf` linked session number | Full People Viewer repeats the filter and sort without preview limit |
| Place and Organization previews | World folders and appropriate campaign associations | Hierarchy and image rendering are local query logic |
| NPC/Party relationships | Structured `relations` and `affiliations`, other world records and relevant notes | Incoming relations are computed, not necessarily stored reciprocal entries |
| Place | `parentLocation`, NPC `home` and `location`, organization/place relations and associations | Place containment and residence are distinct from map coordinates |
| Organization | Person `affiliations`, leadership/location/hierarchy and organization `relations` | Membership is primarily sourced from the linked person records |
| Mystery | Discovery-session references and associated records | Not all note types have reverse mystery queries |

Refer to the [[z_Documentation/90 - Reference/Metadata Reference|Metadata Reference]] for the exact data formats and the full dependency matrix. This table is an architectural index, not a replacement for reading the query before editing it.

### Rendering and performance

The current Journal Viewer builds a lightweight HTML table using Dataview CSS classes and creates link elements for journal titles and summary wikilinks; the People and Mystery viewers likewise use custom lightweight rendering. The People Viewer caches resolved appearance numbers before sorting. The campaign Party display was optimized to avoid unnecessary rendering overhead. These are deliberate choices, especially for large campaigns and hover previews. A visually equivalent replacement may perform quite differently.

When adjusting queries:

- Scope the search to the relevant campaign or world before sorting/rendering where possible.
- Resolve metadata and links once per record where practicable; avoid repeated work in comparison functions.
- Distinguish strings, Dataview link objects, arrays and DataArrays. Preserve actual clickable links and aliases, not just their display text.
- Keep source filters and rendered columns independent; changing the appearance of a table should not silently alter eligibility or sort order.
- Test empty results, missing properties, legacy records, duplicate basenames, and records belonging to another campaign in the same world.
- Test on a substantial campaign, not only an empty disposable one, when claiming a performance improvement.

Dataview JavaScript uses the Obsidian environment and can perform operations beyond ordinary declarative queries. Review code from unfamiliar sources before executing it. In this framework, automatic display queries are intended as readers, not silent metadata writers.

## 11. Map architecture

The Map template combines three components: YAML properties for configuration, Meta Bind controls for editing those properties, and a Leaflet code block for actual rendering. The Apply Map Settings command bridges the first two components to the third.

`applyMapSettings.js` checks the active note's `type: Map`, requires explicit dimensions, scale, zoom, display, unit and marker discovery settings, checks positive dimensions/increment and zoom ordering, and calculates `scale = scale_pixels_range / scale_pixels`. It converts width and height to bounds `[[0,0], [height,width]]`, sets center, display height, zoom, unit and scale, and optionally resolves the selected image to its vault path. It changes only managed keys in the first matching Leaflet block, rejects duplicate managed keys and preserves unrelated settings. It checks the content again before writing so a concurrent note edit is not silently overwritten.

The marker mode controls which discovery lines are enabled:

| Property value | Managed configuration |
| --- | --- |
| `assigned` | `linksTo` the exact vault-relative map path; folder discovery commented out |
| `all` | `markerFolder: Worlds/<World>/Places`; incoming-link discovery commented out |
| `manual` | Both discovery lines commented out |

Incoming-link discovery is not an exact filter on the Place's `map` property. Places can still require valid coordinates and marker metadata. Manual markers use Leaflet-owned data and are distinct from note-based markers. The script does not regenerate the map ID or rewrite a Place's geographic position. Renaming map notes, changing dimensions or replacing an image may affect existing discovery/positions; review those relationships separately.

When updating this feature, inspect the Map template, `applyMapSettings.js`, QuickAdd action, Place template and `createPlaceFolder.js`, the Leaflet plugin's configuration/data, and existing map notes. A new template setting will not be written to an existing block unless the script manages it or the user updates it manually. See [[z_Documentation/08 - Maps, Images, and Assets|Maps, Images, and Assets]].

## 12. Presentation architecture

The v2 visual language combines Fancy-a-Story, plugin-rendered layouts and CSS snippets. It is not a single stylesheet. Keep markup, display queries and styles distinguishable so a future visual redesign can preserve behavior.

| File in `.obsidian/snippets/` | Observed purpose |
| --- | --- |
| `callout-grid.css` | Grid callouts, responsive columns and nested layout |
| `dnd-fonts.css` | Manuscript palette and typography |
| `infobox-snippet.css` | Nested `fas-infobox` card styling |
| `note-hero.css` | Session hero frame and view-specific layout |
| `note-hero-banner-overlay.css` | Session hero and banner-overlay styling; selectors overlap with note-hero |
| `pub_wrap.css` | Shared table and layout styles |
| `S - Images Adjustments.css` | Image size/position modifiers and borders |
| `Session Overview Dashboard.css` | Opt-in full-width `session-dashboard` callout, leaving other floating infoboxes unchanged |
| `supercharged-links-gen.css` | Generated plugin CSS; file warns that it can be overwritten; associated plugin disabled in the snapshot |

The `.obsidian/appearance.json` enabled snippet list also mentions `session-hero`, for which no matching CSS file exists in the inspected Development archive. Do not infer that a separate active stylesheet exists. Inspect current Appearance settings before altering the list. Fancy-a-Story is the configured theme; Style Settings and plugin settings can affect final rendering.

### Session dashboard markup contract

The Session Journal uses an outer `fas-infobox` with `full-width no-title session-dashboard` metadata. Nested `session-cards` and `session-scenes` callouts provide separate collapsible sections. The first four cards are inside two `grid|col-2` callouts. Conditions is a standalone third-level callout inside Session details. The custom dashboard CSS targets the opt-in `session-dashboard` metadata, not every infobox.

The correct separator between two grid cards has three quote markers:

```markdown
> > > > [!todo|cyan no-title no-icon]
> > > > ### Party
> > > > -
> > >
> > > > [!todo|brown no-title no-icon]
> > > > ### Locations
> > > > -
```

The Conditions-to-scenes boundary uses the following exact nesting pattern from the regular Session Journal template (sample content substituted):

```markdown
> > > [!todo|red no-title no-icon]
> > > ### Conditions
> > > - *None recorded.*
>
> > [!tip|session-scenes]- Detailed scene overview (expand)
> > -
```

The single `>` keeps the outer overview open; the three-marker Conditions card is outside the two-column grids. An unquoted blank line breaks the outer callout. A four-marker Conditions card would not match the current standalone layout. The outer structure, quote depths and CSS selectors are all part of the layout contract. Test both Reading view and Live Preview before describing a visual change as complete. For repair instructions see the Troubleshooting Reference.

### Banner and image behavior

The ornamental session hero includes an HTML image at `z_Assets/System/Medieval-Banner.png`. It is independent of inherited banner properties. `getCampaignBanner.js` excludes the default `z_Assets/System/RPG Group.jpg` banner and writes custom banner information at creation. It emits `content-start-position`, which may differ from the configured plugin's content-offset property; verify the live result rather than silently normalizing it.

Image properties are interpreted by the relevant template/query; for instance an NPC portrait and Party Member image thumbnail use different fields. Adding or changing a portrait style does not require changing the file's identity, history, or campaign association. A v3 redesign should audit the existing selector scopes and note markup before making shared CSS global.

## 13. Configuration and state boundaries

| Source | Relevant contract | Preservation concern |
| --- | --- | --- |
| `.obsidian/plugins/quickadd/data.json` | Nested choices, commands, macro IDs, variable paths, capture settings | User-specific choices may coexist; preserve IDs and unrelated customizations |
| `.obsidian/plugins/templater-obsidian/data.json` | `templates_folder: z_Templates`, `user_scripts_folder: z_Scripts`, trigger on file creation enabled | Existing folder mappings may be legacy; system commands disabled in snapshot |
| `.obsidian/plugins/dataview/data.json` | JS and inline query support; refresh settings | Development refresh disabled, not a universal requirement; see Plugin Reference |
| `.obsidian/plugins/calendarium/data.json` | Calendar definitions, dates and events | Actual campaign state; never replace wholesale to deploy a template |
| `.obsidian/plugins/obsidian-leaflet-plugin/data.json` | Manual marker and plugin settings | Preserve map-associated state; consult plugin data before renaming IDs |
| `.obsidian/appearance.json` and snippets | Theme and enabled snippet configuration | Local appearance preferences and shared presentation changes can overlap |
| `.obsidian/community-plugins.json` | Enabled community plugins | An installed plugin may be disabled; verify both presence and activation |
| `.obsidian/hotkeys.json` | Command IDs and local shortcut bindings | Preserve custom bindings; names alone do not establish ID compatibility |
| Workspace files and `z_System/Workspace Presets/Framework Workspace.json` | Layout/state or reference preset | Local workspace arrangement should not be treated as campaign history |

The calendar template JSON is framework data; Calendarium's saved calendars are campaign data. Likewise, a Map template is framework code, while a generated map and its associated manual markers are working world data. Copying an entire `.obsidian` directory may conflate these two categories.

See the [[z_Documentation/90 - Reference/Plugin Reference|Plugin Reference]] for installed plugin versions, individual responsibilities and configuration notes. The architecture guide intentionally does not prescribe a Git workflow; version control and project-specific branch operations belong to the separate maintainer procedures.

## 14. Change impact matrix

Use this table as a starting point for planning a change. Follow actual references in the latest code before committing to a migration.

| Proposed change | Components to inspect | Existing-note implications |
| --- | --- | --- |
| New campaign setup item | `prepareNewCampaign`, New Campaign macro, Setup Quest, affected template and navigation | Existing campaigns may need optional initialization, not a fresh setup quest |
| Calendar generation | Default Calendar JSON, campaign script, Calendarium plugin, Session 0/regular Journal templates | Preserve existing dates/calendars; verify capture in new journal |
| Session numbering or history | `getThisGameNum`, `getLastGameTitleAlias`, Session Journal template, Index, preview and viewer | Check historical numbering and footer links; do not renumber just for display |
| New party property or display | Party Member template, Campaign template, creation script if needed, Metadata Reference | Migrate only relevant fields/renderers; keep histories and levels |
| New status option | Meta Bind selector, status display and sort queries, documentation | Preserve historic statuses and deliberate distinctions; test old values |
| Quest ordering | Quest and Setup Quest defaults, Campaign main/active queries, Quest Board queries | Verify existing quest priorities still mean what users expect |
| NPC appearance sorting | Campaign NPC preview, People Viewer, NPC metadata | Check both views, linked sessions and unknown appearances |
| Relationship schema | NPC/Party/Organization/Place templates and related queries | Migration can affect reciprocal/incoming links across world; scope carefully |
| Map calibration or markers | Map template, apply script, discovery mode, Place properties, Leaflet state | Preserve IDs, manual pins and original coordinates; verify scale |
| Banner and portrait styling | Banner helper, relevant templates, existing images, plugin config, snippets | Avoid changing image identity or applying blanket CSS unintentionally |
| Session overview layout | Both Session templates, dashboard CSS, grid and infobox snippets | Existing journals require targeted markup conversion where intended |
| Button label or command rename | Button blocks, QuickAdd choice and IDs, hotkeys, macro references | Existing notes retain old action names; check all callers |
| Shared rules reference | Wanderer's Guide, DM Screen, character links, statblock config | Preserve campaign-specific rulings and distinctions from standard mechanics |

A change affecting only one display may still require changes in multiple copies of the same query. A change to the schema may have broad implications even if its visual result is tiny. The class/subclass standardization is a good example of the latter: separate editable properties, one visual line, and carefully scoped existing-note conversion.

### Worked maintainer example: a new optional NPC field

Suppose a maintainer wants to display an optional occupation in the NPC overview and both campaign NPC lists. This is illustrative, not an implemented feature.

1. Decide what the property means, its type and what happens if empty. Check whether an existing field already serves the purpose.
2. Update the NPC source template and its relevant overview expression.
3. Update the Campaign dashboard NPC preview and People Viewer query separately; preserve filters, sorting and click behavior.
4. Create a disposable NPC with and without the new field, and one not associated with the campaign. Verify both views and the overview.
5. Decide whether existing NPC notes need the property at all, and whether existing dashboard/viewer copies require a targeted migration. Do not overwrite actual notes with the template.
6. Document the field in the Metadata Reference, relevant chapter and change log once available. Include the new field's optional nature and any differences for existing notes.

The process is similar for more substantial schema or layout changes; the number of consumers and compatibility risks increases with the change's scope.

## 15. Compatibility and known limitations

This guide records observations, not an instruction to undertake all outstanding changes immediately.

| Observation from source | Implication |
| --- | --- |
| Some scripts use internal Obsidian APIs (`fileItems`, `rebuildView`) or internal Calendarium settings methods | Plugin or Obsidian upgrades can break previously working behavior; test on copies |
| Older helper scripts coexist with current helpers | Names alone do not establish active use; search references before cleanup |
| Templater folder mapping refers to `Campaigns/Sands of Desolation/Session Journals` and an older template path | Present in snapshot; not the normal current macro route; review before removing |
| New Quest from nested Quest Board may supply wrong path | Prefer campaign dashboard until the context helper is corrected and tested |
| Journal number, viewer counts and legacy filename count differ | Do not conflate intentional display semantics with obsolete helper behavior |
| Party/People/Quest/Journal queries are embedded in copied notes | Template updates do not propagate automatically; migrate only intended records |
| Subclass patch applied after supplied Development snapshot | Architecture describes the later two-template standard; local installation must still be confirmed |
| Banner offset naming and missing `session-hero` CSS file | Inspect rendering and configuration before changing either |
| Quest summary capture depends on literal status line | A template refactor can silently invalidate the insertion point |
| Manual Reference and DM Screen content | No automatic character-sheet synchronization; older Session Reference footer is a documentation/maintenance issue |

Do not claim planned v3 or v4 features are implemented in v2. A proposed shared query library, wider infoboxes for other note types, relationship editing UI or shared world-level People index would be future changes, not components of the reviewed implementation. The current People Viewer is per-campaign. Document future design proposals separately from this baseline.

## 16. Maintainer verification checklist

Use a disposable campaign or isolated copy for destructive or broad testing. A successful syntax check does not establish live Obsidian behavior. For each change, record the exact baseline and scope, what was checked, the result, and what still requires a human or plugin test.

### Static checks

- [ ] Verify all affected template paths, script paths, QuickAdd choice names/IDs and variable names.
- [ ] Check JavaScript syntax; use mocks for isolated logic only where useful.
- [ ] Inspect YAML and generated properties, including empty/legacy values and list types.
- [ ] Check query source folders, filter predicates, ordering, link resolution and relevant reverse displays.
- [ ] Verify no unintended changes to campaign history, plugin data, unrelated templates or settings.
- [ ] Identify existing notes that need migration and keep that operation separately reviewable.
- [ ] Update the relevant Handbook chapter/reference and record limitations.

### Live smoke tests chosen to match the change

- [ ] New campaign in a new and an existing world; generated notes and starter calendar.
- [ ] Regular Session Journal creation, correct date, numbering, previous-session link and appearance.
- [ ] Party Member and NPC creation; single/multiclass display, empty fields and campaign filtering.
- [ ] Quest and Mystery creation; statuses, priorities, recency and full viewers.
- [ ] Place, Organization and Map creation; relations, map association, scale and markers.
- [ ] Reload affected views before restarting Obsidian if displays are stale.
- [ ] Test Reading view and Live Preview, representative theme settings and existing records.
- [ ] Verify existing calendars, maps, character history and other protected state remain intact.

Not every change requires every test. Select the affected features and neighboring dependencies; for broad framework releases use a wider regression pass. If a temporary campaign is removed after testing, verify that its calendar and other temporary plugin state are cleaned up without disturbing existing campaigns.

### Further reading

- [[z_Documentation/90 - Reference/Feature Catalog|Feature Catalog]] — feature inventory.
- [[z_Documentation/90 - Reference/Workflow Catalog|Workflow Catalog]] — supported workflows.
- [[z_Documentation/90 - Reference/Metadata Reference|Metadata Reference]] — field and query dependencies.
- [[z_Documentation/90 - Reference/Plugin Reference|Plugin Reference]] — plugin roles and configuration.
- [[z_Documentation/90 - Reference/Troubleshooting Reference|Troubleshooting Reference]] — symptom-based recovery.
- [[z_Documentation/99 - Maintainers Workshop/Inventory and Roadmap|Inventory and Roadmap]] — documentation and development planning.

**Return:** [[z_Documentation/99 - Maintainers Workshop|Maintainers Workshop]] · [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]

[[#Framework Architecture|Back to top]]
