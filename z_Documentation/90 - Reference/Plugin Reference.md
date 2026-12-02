# Plugin Reference

**Category:** Technical reference  
**Audience:** Archivists, experienced users, assistants and maintainers  
**Scope:** v2 supplied Obsidian vault configuration  
**Source check:** Development 12.zip, with Production Batch 12.zip and Migration Batch 12.zip used for selected configuration comparisons. Subsequent class/subclass template update does not introduce a new plugin dependency.  
**Verification:** Static review of bundled manifests, settings, templates, scripts and notes; clean-install and live interaction testing remain part of final validation.

> [!info] Use this reference when needed
> The vault is supplied with its own configuration. This note explains what the plugins contribute, what must be preserved, and what to check when a feature does not work. It is not an instruction to install a second copy of every plugin or to change every setting to match a screenshot. The Archivist advises against removing an enchantment solely because its name is unfamiliar.

> [!abstract]- Table of Contents
> - [[#1. How the plugin system fits together|1. How the plugin system fits together]]
> - [[#2. Configured plugin inventory|2. Configured plugin inventory]]
> - [[#3. Installation and configuration baseline|3. Installation and configuration baseline]]
> - [[#4. QuickAdd, Templater and Buttons|4. QuickAdd, Templater and Buttons]]
> - [[#5. Dataview|5. Dataview]]
> - [[#6. Meta Bind and interactive properties|6. Meta Bind and interactive properties]]
> - [[#7. Calendarium|7. Calendarium]]
> - [[#8. Leaflet and map data|8. Leaflet and map data]]
> - [[#9. Gameplay and reference plugins|9. Gameplay and reference plugins]]
> - [[#10. Navigation, layout and images|10. Navigation, layout and images]]
> - [[#11. Optional editing and organizational tools|11. Optional editing and organizational tools]]
> - [[#12. Theme, CSS snippets and Style Settings|12. Theme, CSS snippets and Style Settings]]
> - [[#13. Hotkeys and command availability|13. Hotkeys and command availability]]
> - [[#14. Feature-to-plugin lookup|14. Feature-to-plugin lookup]]
> - [[#15. Protect configuration, update carefully and test|15. Protect configuration, update carefully and test]]
> - [[#16. Reference boundaries and further reading|16. Reference boundaries and further reading]]

## 1. How the plugin system fits together

Obsidian reads Markdown files and their properties. The vault adds community plugins, templates, JavaScript helpers, a theme and CSS snippets. These are different layers. The notes are the enduring records; the plugins render or operate on them. Disabling a renderer does not ordinarily delete the Markdown it displays, but the associated interface may stop working. Some plugin state, such as manually placed map markers and fantasy calendars, is stored outside the Markdown notes and must also be preserved.

| Layer | Example | Responsibility |
|---|---|---|
| Obsidian core | Properties, search, outline, backlinks | Editing, reading and navigating notes |
| Creation automation | QuickAdd, Templater | Generate notes and establish their context |
| Interactive controls | Buttons, Meta Bind | Invoke commands or edit note properties |
| Dynamic displays | Dataview | Query notes and render tables and dashboards |
| Feature data and rendering | Calendarium, Leaflet, Fantasy Statblocks | Calendar state, maps and creature statistics |
| Presentation | Fancy-a-Story, CSS snippets, Multi-Column Markdown, Pixel Banner | Layout, banners and visual organization |
| Navigation and convenience | Homepage, Folder notes, Iconize, editing helpers | Reduce the effort needed to work with notes |

### Dependency classifications

- **Core workflow:** Required for the supplied automated campaign/note creation and dashboard workflows to behave as documented. An ordinary Markdown note can still be opened without these plugins.
- **Feature-specific:** Needed to use a particular supported feature, not to maintain every campaign.
- **Presentation:** Needed to reproduce a part of the supplied appearance or layout, not to establish campaign facts.
- **Convenience:** Helpful functionality or an enabled optional tool; not a prerequisite for creating and chronicling campaigns.
- **Disabled in baseline:** Bundled files exist, but the plugin is not in the enabled list. Do not assume it is running.

These are classifications for this vault, not official classifications from plugin developers. Some plugins span multiple roles; the primary role is used in the inventory. Keeping the supplied setup intact is the simplest way to start. Do not disable a plugin simply because it is labeled optional before checking whether you personally use it.

## 2. Configured plugin inventory

The following versions come from the bundled `manifest.json` files in the earlier Batch 12 archives. The December 2 post-editorial framework snapshot intentionally excludes `.obsidian`, so these values are a last-reviewed configuration baseline, not newly confirmed current settings. They are a reproducible configuration baseline, **not** a list of the latest available versions or a claim that every plugin has been independently live-tested. The three Batch 12 snapshots have identical enabled plugin ID lists. Development contains 28 enabled entries and two additional installed but disabled plugins.

| Plugin | Technical ID | Bundled version | Role |
|---|---|---|---|
| QuickAdd | `quickadd` | 2.12.0 | Core workflow |
| Templater | `templater-obsidian` | 2.20.0 | Core workflow |
| Buttons | `buttons` | 0.9.13 | Core workflow |
| Dataview | `dataview` | 0.5.68 | Core workflow |
| Meta Bind | `obsidian-meta-bind-plugin` | 1.5.1 | Core workflow |
| Calendarium | `calendarium` | 2.1.0 | Core workflow |
| Leaflet | `obsidian-leaflet-plugin` | 6.0.5 | Feature-specific |
| Fantasy Statblocks | `obsidian-5e-statblocks` | 4.10.3 | Feature-specific |
| Dice Roller | `obsidian-dice-roller` | 11.4.2 | Feature-specific |
| Initiative Tracker | `initiative-tracker` | 13.0.21 | Feature-specific |
| Multi-Column Markdown | `multi-column-markdown` | 0.9.1 | Presentation |
| Admonition | `obsidian-admonition` | 11.0.3 | Presentation |
| Markdown Attributes | `markdown-attributes` | 1.2.2 | Presentation |
| Pixel Banner | `pexels-banner` | 3.6.18 | Presentation |
| Style Settings | `obsidian-style-settings` | 1.0.9 | Presentation |
| Homepage | `homepage` | 4.6.0 | Convenience |
| Folder notes | `folder-notes` | 1.8.19 | Convenience |
| Iconize | `obsidian-icon-folder` | 2.14.7 | Convenience |
| Image Converter | `image-converter` | 1.4.3 | Convenience |
| Second Window | `image-window` | 1.2.0 | Convenience |
| Kanban | `obsidian-kanban` | 2.0.51 | Convenience |
| April's Automatic Timelines | `aprils-automatic-timelines` | 0.13.10 | Convenience |
| Pane Relief | `pane-relief` | 0.5.9 | Convenience |
| Regex Pipeline | `obsidian-regex-pipeline` | 1.4.0 | Convenience |
| BRAT | `obsidian42-brat` | 2.0.4 | Convenience |
| Various Complements | `various-complements` | 11.2.0 | Convenience |
| Advanced Tables | `table-editor-obsidian` | 0.22.2 | Convenience |
| Copy Block Link | `obsidian-copy-block-link` | 1.0.4 | Convenience |
| Excalidraw | `obsidian-excalidraw-plugin` | 2.22.1 | Disabled in baseline |
| Supercharged Links | `supercharged-links-obsidian` | 0.13.10 | Disabled in baseline |

The technical ID is the directory name under `.obsidian/plugins/` and is often different from the display name used in Settings. For example, Pixel Banner still has the ID `pexels-banner`; Fantasy Statblocks uses `obsidian-5e-statblocks`. Use the ID when matching configuration files, not a guessed folder name.

## 3. Installation and configuration baseline

For a first-time setup follow [[z_Documentation/01 - Getting Started|Getting Started]]. These are the reference checks behind that process.

1. Open the complete supplied vault folder in Obsidian, including the hidden `.obsidian` directory. Keep templates, scripts and assets in their existing relative locations.
2. Inspect the source of the vault and the bundled third-party code before allowing community plugins. In Settings → Community plugins, enable community plugins only for a trusted vault. Check the required plugins are enabled; a folder on disk is not evidence that a plugin is active.
3. If a needed plugin is missing or incompatible, check its manifest ID and version against the inventory. Obtain a trusted compatible release through Obsidian's community plugin interface or the developer's official distribution. Do not overwrite existing `data.json` just to reinstall plugin code.
4. Verify the key settings in sections 4–10, then open `Campaigns/Campaign Index.md` manually if Homepage has not opened it. Open a campaign dashboard, and test automation using a disposable campaign before relying on it for live records.
5. Review the theme and snippets only after the underlying functionality is working.

| Configuration location | Contents | Handling |
|---|---|---|
| `.obsidian/community-plugins.json` | Enabled community plugin IDs | Preserve the baseline; compare when a plugin seems missing |
| `.obsidian/plugins/<id>/manifest.json` | Name, version and compatibility information | Identify the actual installed release |
| `.obsidian/plugins/<id>/main.js`, `styles.css` where supplied | Executable plugin and its presentation | Trusted code only; do not edit casually |
| `.obsidian/plugins/<id>/data.json` where supplied | Plugin settings and sometimes campaign state | Back up; do not blindly replace from another vault |
| `.obsidian/core-plugins.json` | Core feature activation | Check built-in Properties, search, etc. |
| `.obsidian/app.json` | Vault-wide preferences | Keep link updates, attachment path and other intended defaults |
| `.obsidian/hotkeys.json` | Explicit key bindings | Check actual commands, not assumed shortcuts |
| `.obsidian/appearance.json`, `themes/`, `snippets/` | Theme and appearance | Preserve if you want the supplied visual layout |

A plugin with no `data.json` in the archive can still be correctly installed and use its defaults. Some settings are created only after the plugin is used. If a plugin is missing from the community plugin list or refuses to enable, check Obsidian's compatibility and the plugin manifest before changing templates.

### Vault settings worth preserving

| Setting in the Development snapshot | Value | Meaning |
|---|---|---|
| Automatic internal link updates | Enabled | Helps preserve links when notes are renamed inside Obsidian |
| Attachment folder | `z_Assets` | Default location for imported attachments |
| New file location | Current folder | Ordinary new notes are created in the current folder; macros have their own destinations |
| Default view | Reading (`preview`) | Opens notes in their intended rendered view by default |
| Properties in document | Hidden | Properties can still be viewed/edited via Obsidian's Properties interfaces or source mode |
| Ignore filter | `z_Templates/` | Templates are excluded from certain ordinary Obsidian discovery interfaces; do not delete them |

Obsidian's core Templates plugin is disabled in this baseline. Templater is a separate community plugin and is the one the framework relies on. The existence of a core template command or shortcut does not imply it replaces Templater.

## 4. QuickAdd, Templater and Buttons

These three plugins cooperate to create the automated workflow. They are not interchangeable.

### QuickAdd

QuickAdd (`quickadd`, 2.12.0) stores choices and macros in its plugin configuration. A choice can invoke user scripts, run nested template/capture choices, open files or invoke Obsidian commands. The campaign macros use the active note and generated variables to establish destinations and context. This is why creating a quest or session from the correct campaign dashboard matters.

| Setting or component | Baseline |
|---|---|
| Template folder | `z_Templates` |
| Online features | Disabled in the supplied QuickAdd configuration |
| Ribbon icon | Disabled |
| Input prompt | Single-line |
| Template property types option | Disabled |
| Macro commands | Exposed for the creation and reload actions used by the vault |

The configured choice group `Campaign Buttons` contains the standard campaign controls. Top-level macros include New Campaign, Reload Page, Apply Map Settings, New Party Member and New Character Reference.

| Exposed macro command name (after `QuickAdd: `) | What it does |
|---|---|
| `Macro - New Campaign` | Prepares campaign/world context and starter calendar; creates campaign note, reference, Setup Quest, Quest Board, viewers and Session 0 |
| `Macro - New Session Journal Entry` | Determines context and generates a journal |
| `Macro - New NPC` / `Macro - New Place` | Prepares the appropriate world folder and creates a note |
| `Macro - New Organization` / `Macro - New Map` | Creates the corresponding world record |
| `Macro - New Quest` / `Macro - New Mystery` | Creates the campaign-specific record; quest creation also includes a summary capture |
| `Macro - New Note` | Creates a general campaign note |
| `Macro - New Party Member` | Prepares context and creates a character record |
| `Macro - New Character Reference` | Runs the character-reference creation helper |
| `Macro - Apply Map Settings` | Applies the map setup properties to the map block |
| `Reload Page` | Runs `reloadView.js`, rebuilding the active leaf |

The creation macro's nested choices and variable names form part of the framework. Recreating a command with a similar name does not necessarily reproduce its behavior. Preserve choice IDs, script paths and nested choice configuration when transporting the framework. See [[z_Documentation/04 - The Campaign Dashboard|The Campaign Dashboard]] for ordinary use.

### Templater

Templater (`templater-obsidian`, 2.20.0) evaluates `<% ... %>` expressions and calls user scripts to generate note content and properties. QuickAdd coordinates creation, while Templater resolves the template expressions. The generated note should contain actual values rather than unevaluated template code.

| Setting | Supplied value |
|---|---|
| Template folder location | `z_Templates` |
| Script files folder location | `z_Scripts` |
| Trigger Templater on new file creation | On |
| Enable folder templates | On |
| Enable file templates | Off |
| Enable system commands | Off |
| Command timeout | 5 seconds |

The folder-template settings still include an old Sands of Desolation mapping to `Campaigns/Sands of Desolation/Session Journals` and an old template path. It does not match the current framework's `Session Journal` folder and template location. Treat this as a legacy configuration item to review separately, not as a step required when creating a new campaign. The current QuickAdd macros select the appropriate templates explicitly. Do not add a second automatic template rule to compensate for a failed macro without checking the cause: double execution can create duplicate or malformed content.

The vault's user scripts are JavaScript helpers, not shell commands. Enabling system command execution is not required by the supplied configuration. Review scripts before trusting them, and do not paste generated code from an unverified source into a trusted vault.

### Buttons

Buttons (`buttons`, 0.9.13) renders the fenced `button` blocks used throughout the Campaign Index, campaign dashboards and Map Setup. The blocks call registered commands by name. A minimal illustrative example using a configured command:

````markdown
```button
name Add New Campaign
type command
action QuickAdd: Macro - New Campaign
```
````

If the block renders as text, try Reading view and confirm Buttons is enabled. If the button renders but clicking it does nothing, check the named QuickAdd command in the Command Palette. If the command starts but creation fails, troubleshoot the active note, macro steps, Templater and destination paths. Never repeatedly click a creation button before checking whether an earlier attempt already made a partial record.

## 5. Dataview

Dataview (`dataview`, 0.5.68) is the query and rendering engine behind the Campaign Index, party and people tables, Quest Board, Mystery Viewer, Journal Viewer, relationship tables and many overview displays. It reads metadata and files; it does not make unrecorded campaign facts true merely by displaying a row.

| Setting | Development baseline | Why it matters |
|---|---|---|
| DataviewJS queries | Enabled | Required for the supplied `dataviewjs` blocks |
| Inline Dataview | Enabled | Supports inline expressions |
| Inline DataviewJS | Enabled | Supports inline JS expressions where used |
| Inline query prefix | `=` | Standard inline query syntax |
| Inline JS query prefix | `$=` | Standard inline JS syntax |
| Allow HTML | Enabled | Supports HTML-containing rendered query output |
| Automatic refresh | Disabled | Local refresh behavior; not a required universal setting |
| Refresh interval | 120000 ms | Two minutes when automatic refresh is enabled |
| Warn on empty result | Enabled | A valid empty query can show a warning |
| Show result count | Enabled | Presentation preference |
| Default date format | `MMMM dd, yyyy` | Default display format, not a change to stored YAML dates |

Production and Migration Batch 12 both have automatic refresh enabled with the same 120000 ms interval. This difference is deliberate to document as a setting variation, not a defect; the archive cannot establish why it differs. Do not change it solely to make configurations match. Refresh behavior can affect perceived responsiveness and display freshness.

### Diagnosing a display

1. Reload or reopen the affected note. The supplied `Reload Page` QuickAdd command rebuilds the active view; its explicit default shortcut is `Ctrl+R` on Windows (`Mod+R` in the configuration). This is different from re-running a creation macro.
2. If the display remains stale, fully close and reopen Obsidian.
3. Confirm Dataview and the required JS/inline settings are enabled and the note is in an appropriate view mode.
4. Inspect the relevant properties, link targets, property types, status values and campaign/world associations. Consult [[z_Documentation/90 - Reference/Metadata Reference|Metadata Reference]] for the dependencies of the particular table.
5. Only after ruling out data and refresh issues, inspect the query. Distinguish a legitimate empty result from a code error. Copy the exact error and note path when requesting help.

DataviewJS executes JavaScript in Obsidian's environment. The supplied queries are part of the trusted framework. Do not enable it for untrusted notes or run arbitrary code presented as a query fix without reviewing it. Changing the global renderer or a query to hide a missing property is not a substitute for correcting the underlying record.

## 6. Meta Bind and interactive properties

Meta Bind (`obsidian-meta-bind-plugin`, 1.5.1) provides the `INPUT[...]` and `VIEW[...]` expressions in overview panels and Map Setup. These controls display or change actual note properties; they are not merely decorative labels. For example, an NPC's Status and Attitude selectors update `status` and `attitude`, and the map width field edits `map_width_x`.

```markdown
`INPUT[inlineSelect(option(Unknown), option(Alive), option(Dead)):status]`
`INPUT[number:map_width_x]`
`VIEW[{map_height_y} / 2][math]`
```

These are illustrative excerpts (the real status selector offers additional values). The Map Setup unit calculation uses a `VIEW` field and the Apply Map Settings button then updates the Leaflet block; editing the property alone is not the complete map update operation.

| Setting | Baseline |
|---|---|
| Enable JavaScript | Off |
| Preferred date format | `YYYY-MM-DD` |
| Sync interval | 200 ms |
| Syntax highlighting | On |
| Editor right-click menu | On |
| Input/button templates | Empty lists |
| Excluded folders | `templates` (not `z_Templates`) |

Meta Bind's JavaScript option is independent of DataviewJS. The supplied inputs and math views do not require enabling Meta Bind JS. If a control looks wrong, check that the bound property has the intended data type, the note is in a supported rendered view, and Meta Bind is enabled. If the value changes but a separate table does not, follow the Dataview checks rather than repeatedly editing the value. See [[z_Documentation/05 - People, Places, and Organizations|People, Places, and Organizations]] and [[z_Documentation/08 - Maps, Images, and Assets|Maps, Images, and Assets]].

## 7. Calendarium

Calendarium (`calendarium`, 2.1.0) maintains in-game calendars and current dates. It is a functional dependency of normal Session Journal creation, not a requirement that every campaign use a particular fictional calendar system. Session 0 and the initial campaign setup are distinct from normal journal date capture.

| Setting/state | Development baseline |
|---|---|
| Calendars | Empty in the clean Development snapshot |
| Default calendar | Empty |
| Configuration directory | Unset (`null`); supplied settings stored in plugin data |
| Date format | `YYYY-MM-DD` |
| Automatic parsing / date parsing | Off |
| Daily notes integration | Off |
| Event frontmatter | Off |
| Event preview | On |

The empty calendar list is appropriate for a framework snapshot without live campaigns. It is not appropriate to overwrite a live campaign's list with it. Each campaign's name must match the calendar name used by the framework, and its current year, month and day must be valid. The calendar does not dynamically rewrite older journal dates when the current date advances.

`prepareNewCampaign.js` attempts to create an editable starter calendar (January 1, Year 1), preserves a matching existing calendar, and warns if it cannot create one. The implementation uses Calendarium 2.1.0's internal settings store (`settings$.addCalendar`), not a guaranteed stable public creation API. `getThisDate.js` reads calendar data using the plugin ID and converts the zero-based month to the journal's one-based month. These are version-sensitive integration points. The starter calendar is not a declaration of the world's actual date or cosmology.

If automatic creation fails, check Calendarium is enabled, locate or create the correctly named calendar, set its current date, and check for partial campaign/session files before retrying. See [[z_Documentation/02 - Creating Your First Campaign|Creating Your First Campaign]], [[z_Documentation/07 - Session Journals and Character References|Session Journals and Character References]] and [[z_Documentation/99 - Maintainers Workshop/Automatic Campaign Calendars - Development Notes|Automatic Campaign Calendars — Development Notes]]. The latter is for maintainers interested in the implementation.

## 8. Leaflet and map data

Leaflet (`obsidian-leaflet-plugin`, 6.0.5) renders interactive maps in `leaflet` fenced blocks. The supplied fantasy maps use image assets rather than depending on a live geographic tile service. Map Setup combines Meta Bind controls, a QuickAdd button and the map script. Leaflet consumes the resulting configuration.

| Setting/state | Development baseline |
|---|---|
| Manually saved map markers | Empty list in clean snapshot |
| Marker icon definitions | Six configured entries, plus default marker |
| Layer markers | On |
| Marker tooltips | Hover |
| Overlay tooltips | On |
| Drawing support | Enabled |
| Map View | Enabled |
| Default unit type | Imperial |
| External tile defaults | Configured in plugin settings; not needed for the image-map workflow |

The ID in the `leaflet` block associates plugin-side map state with a particular map. Do not regenerate IDs casually or copy a map block to another map without considering uniqueness. Automatically discovered markers rely on note metadata and map discovery settings; manually placed markers rely on plugin data. Both can coexist, and duplicate pins may represent the same location from different sources.

For image maps, preserve the image asset, its dimensions, scale, the map note and its ID, related Place notes, and Leaflet's marker data. If moving the vault or restoring a backup, confirm markers as well as the image render. A working Markdown link to a map does not establish that its markers or image have been restored. See [[z_Documentation/08 - Maps, Images, and Assets|Maps, Images, and Assets]] for calibration, marker discovery and troubleshooting.

## 9. Gameplay and reference plugins

### Fantasy Statblocks

Fantasy Statblocks (`obsidian-5e-statblocks`, 4.10.3) renders `statblock` code blocks and can look up creature definitions. It is configured to discover Bestiary entries in `The Wanderer's Guide to the Multiverse/Bestiary`. The baseline uses the `basic-5e-layout`, automatic parsing is enabled, the built-in SRD is not disabled, link rendering is enabled, and dice-related rendering settings are enabled. Four custom monster entries are present in plugin settings in the Development archive; these are not necessarily the entire available creature library.

| Symptom | Check |
|---|---|
| Statblock displays as a code fence | Plugin enabled and correct `statblock` fence |
| `creature:` lookup fails | Correct registered name, Bestiary search path, parsing and library availability |
| Inline statblock is incomplete | Required fields and YAML format; compare a working example |
| Wrong creature variant | Exact name/edition and campaign-specific variant; avoid replacing it with unrelated default mechanics |

See [[z_Documentation/09 - DM Screen and the Wanderer's Guide|DM Screen and the Wanderer's Guide]] for reference creation and the distinction between reusable creature rules and a named campaign individual.

### Dice Roller

Dice Roller (`obsidian-dice-roller`, 11.4.2) provides interactive dice expressions and optional graphical dice rendering. A dice expression is an action or generated result, not historical evidence that a particular roll occurred during play. Record actual outcomes in the journal where relevant. The supplied Vehicle template contains a dice callout; Fantasy Statblocks also has dice-related settings enabled. Not every numeric table or spell description depends on this plugin.

### Initiative Tracker

Initiative Tracker (`initiative-tracker`, 13.0.21) is an optional combat-management tool. The supplied configuration selects `dnd5e`, prefers statblock links, has Dice Roller integration (`canUseDiceRoll`) off, and has encounter logging off. Do not assume initiative rolls or encounters are written into Session Journals automatically. The plugin's encounter, party, player and combat state can live in its settings. Review or remove old state when making a clean distributable vault, while preserving the actual notes and intended configuration.

The static DM Screen's general rules tables do not require Initiative Tracker, Dice Roller or Fantasy Statblocks merely to be read. The plugins enhance particular gameplay tasks, not the accuracy or edition of the rules library itself.

## 10. Navigation, layout and images

### Homepage and Folder notes

Homepage (`homepage`, 4.6.0) points its main homepage to `Campaigns/Campaign Index.md`, with startup opening enabled. Startup replaces open notes in the saved configuration, while manually opening the homepage keeps other notes open. The homepage also has the QuickAdd Reload Page command configured for both startup and manual opening. It is a convenience, not the only way to find the Campaign Index. If startup behavior is undesirable, adjust Homepage rather than moving the Campaign Index.

Folder notes (`folder-notes`, 1.8.19) associates folders with notes. The supplied settings use the folder name as the note name, store the note inside the folder, hide the duplicate note entry in navigation, synchronize folder/note names and moves, and allow opening via Alt-click. Automatic folder-note creation and synchronized deletion are disabled. A hidden folder note is still a real file. Check the plugin's settings and inspect the file path before assuming a note has disappeared. Opening the handbook or campaign through its wikilink works independently of the folder-note interface.

Iconize (`obsidian-icon-folder`, 2.14.7) supplies optional file/folder icons. Icons are navigational decoration, not the authoritative record type or status. A missing icon does not invalidate a note.

### Multi-Column Markdown and callouts

Multi-Column Markdown (`multi-column-markdown`, 0.9.1) arranges the Campaign Dashboard control panel using `start-multi-column`, `column-settings`, `end-column` and `end-multi-column` markers. If the buttons still work but stack differently, investigate this renderer before changing the button commands. Narrow windows may not offer the same usable space as a desktop window.

Admonition (`obsidian-admonition`, 11.0.3) provides enhanced callout support. The supplied snapshot has no custom user admonitions and its separate snippet option is off. Ordinary Obsidian callouts such as `> [!info]` and `> [!tip]` are built-in Markdown extensions. The vault's `[!grid]` and dashboard callout layouts also depend on CSS snippets; they should not be attributed entirely to Admonition or Multi-Column Markdown. Refer to the actual journal template when repairing nested callouts. See [[z_Documentation/07 - Session Journals and Character References|Session Journals and Character References]].

Markdown Attributes (`markdown-attributes`, 1.2.2) enables extra attributes in supported Markdown contexts. Preserve existing attribute syntax when editing notes. It is supplementary; no dependency on it for the principal creation macros was established in this review.

### Pixel Banner

Pixel Banner (`pexels-banner`, 3.6.18) supplies decorative note banners. Its historical plugin ID does not match its current display name. The configured frontmatter aliases include:

| Purpose | Recognized field(s) in snapshot |
|---|---|
| Image | `banner` |
| Horizontal position | `banner-x`, `x` |
| Vertical position | `banner-y`, `y` |
| Content start | `content-start` |
| Height | `banner-height` |
| Fade | `banner-fade` |
| Image display and repeat | `banner-display`, `banner-repeat` |
| Maximum width and alignment | `banner-max-width`, `banner-align` |
| Radius and title color | `banner-radius`, `banner-inline-title-color` |

The global banner height is 350 and content start position is 355 in the supplied settings. Note-specific values and CSS can alter the rendered result. Pixel Banner fields are hidden by its saved setting. Existing image files under `z_Assets` are sufficient for the local banner workflow; using an external image service, account, or AI image generation is not a prerequisite.

The campaign inheritance helper belongs to the vault framework, not to Pixel Banner. It copies the campaign's custom banner when generating eligible notes. Existing notes do not dynamically inherit changes. The inherited spacing property and the configured `content-start` field are not identical; verify the actual result rather than assuming both control the same value. The ornamental journal title and frame are separate CSS features. For details see [[z_Documentation/08 - Maps, Images, and Assets|Maps, Images, and Assets]].

### Image Converter and Second Window

Image Converter (`image-converter`, 1.4.3) assists with image import, resizing, alignment, conversion and other editing. Its selected import settings are conservative:

| Setting | Baseline |
|---|---|
| Folder preset | Asset Folder (`z_Assets`) |
| Filename preset | Keep original name |
| Output conversion | None |
| Resize mode | None |
| Preset dialog | Never |
| Link format | Default (Wikilink, Shortest) |
| Image alignment, drag/scroll resize | Enabled |
| Image resize in Reading view | Disabled |
| Image captions | Enabled |

These are current preferences, not required image dimensions or a mandate to convert all files. Resizing the displayed image is different from altering the underlying image file. Do not batch-convert or resize map backgrounds without considering their dimensions, coordinates and scale. Keep original assets where necessary and test conversions on copies.

Second Window (`image-window`, 1.2.0) is an optional way to view images or notes in additional Obsidian windows. The normal note, image embed and map remain usable without that workflow. No plugin-specific configuration file is bundled in the Development snapshot.

## 11. Optional editing and organizational tools

These plugins are enabled in the baseline, but the core campaign automation does not depend on using their additional workflows. This reference identifies their intended role from the bundled manifests and selected settings; it does not establish a new recommended process for each plugin.

| Plugin | Role and practical cautions |
|---|---|
| Kanban | Markdown-backed boards. An optional alternative way to organize tasks; the existing Quest Board is a Dataview-driven note, not a Kanban board. Changing a Kanban card does not inherently update quest status. |
| April's Automatic Timelines | Generates timelines from compatible records. No specific timeline configuration or required campaign timeline workflow is established by the supplied snapshot. Do not assume every Session Journal appears automatically. |
| Pane Relief | Additional pane/tab navigation and per-tab history. The supplied hotkey includes its maximize command. Useful for arranging a workspace; not a requirement for maintaining records. |
| Advanced Tables | Assists Markdown table formatting and editing. Static tables in the DM Screen can be edited as normal Markdown; dynamic Dataview tables must be changed through their data or query. |
| Various Complements | Offers editing completions. Suggested words and internal links are convenience suggestions, not authoritative aliases or confirmed lore. Verify selections where names overlap. |
| Copy Block Link | Facilitates copying links to blocks and headings. Useful for precise cross-references. Ordinary wikilinks work without it. |
| Regex Pipeline | Provides configurable regex-based formatting. The snapshot stores three quick rules and three quick commands, but does not expose their rule bodies in that settings file. Do not assume they are portable working recipes. Preview transformations on copies before applying them broadly. |
| BRAT | Supports beta plugin installation/testing. Enabled in the baseline, but not needed for ordinary use. Do not install beta updates merely to match this configuration. |

No automatic narrative generation, recording or transcription is implied by any of these tools. Optional advanced processes are covered separately in the instructional handbook.

## 12. Theme, CSS snippets and Style Settings

The supplied appearance is a combination of the **Fancy-a-Story** theme (bundled version 2.7.4; its manifest declares minimum Obsidian version 1.13.0), Style Settings, and custom CSS snippets. ITS Theme and Things are also bundled; Fancy-a-Story is selected in `appearance.json`. The actual appearance can vary with system light/dark mode, application version, display width and editor view.

Style Settings (`obsidian-style-settings`, 1.0.9) exposes configurable theme and snippet CSS variables. The saved values include Fancy-a-Story's `fas-swamp` dark variant, `fas-coffee-light` light variant, adaptive accent enabled, and its own callout infobox option disabled. ITS-related settings also remain in the configuration; their presence does not mean ITS Theme is currently selected. The custom layout snippets are a separate layer.

| Enabled snippet in appearance settings | File in snapshot? | Role / handling |
|---|---|---|
| `S - Images Adjustments` | Yes | Image size, position and border styling; supports vault-specific image formatting |
| `callout-grid` | Yes | Grid callout layouts |
| `dnd-fonts` | Yes | Decorative typography |
| `session-hero` | **No** | Stale enabled reference or omitted file; investigate only if a related visual issue is observed |
| `infobox-snippet` | Yes | Infobox presentation |
| `pub_wrap` | Yes | Table and layout wrapping styling |
| `supercharged-links-gen` | Yes | Generated stylesheet; do not directly edit a file marked as generated |
| `note-hero-banner-overlay` | Yes | Note hero/banner overlay styling |
| `note-hero` | Yes | Note hero presentation |
| `Session Overview Dashboard` | Yes | Full-width journal dashboard styling |

The snapshot contains nine of the ten enabled snippet files. The missing `session-hero.css` is a finding from archive inspection, not evidence that current journal rendering is broken. Do not generate or install a replacement without confirming it is actually needed. The existing `note-hero` and dashboard styles are present.

Excalidraw and Supercharged Links are installed but disabled in this snapshot. Supercharged Links' generated CSS can remain enabled independently of the plugin; this does not mean the plugin is actively updating the stylesheet. Both are optional, not requirements for the current dashboard or property system.

When troubleshooting appearance, compare Reading view with Live Preview, verify the theme and relevant snippets, and reproduce the issue in a copy before editing CSS. Avoid changing data or properties merely to disguise a layout problem.

## 13. Hotkeys and command availability

The following explicit bindings appear in `.obsidian/hotkeys.json`. `Mod` is the platform's primary modifier (Ctrl on Windows and Command on macOS). Obsidian and plugins can also supply default bindings not listed in this file. A shortcut is not proof that the corresponding command is available.

| Shortcut (Windows notation) | Command |
|---|---|
| Ctrl+R | QuickAdd Reload Page (`quickadd:choice:02273120-6a17-46f5-95c9-4ce91a62f760`) |
| Ctrl+Alt+B | Toggle backlinks in document |
| Ctrl+Tab | Next tab |
| Ctrl+Shift+Tab | Previous tab |
| Ctrl+Shift+P | Toggle pin |
| Ctrl+Alt+M | Pane Relief maximize |
| F3 | `insert-template` (core Templates command; core Templates is disabled in baseline) |

The F3 entry is a stored binding, not a verified working shortcut in the supplied configuration. Likewise, some shortcuts mentioned in older notes may be defaults or user-specific rather than explicitly configured. Use Settings → Hotkeys and the Command Palette to confirm the exact current command. Do not overwrite an existing shortcut just because it differs from the handbook.

## 14. Feature-to-plugin lookup

Use this table when a particular feature stops behaving as expected. Dependencies are separated so that a presentation issue is not mistaken for missing data.

| Feature | Primary functional dependencies | Additional layer or first check |
|---|---|---|
| Vault opens at Campaign Index | Homepage | Target path exists; open manually if needed |
| Add New Campaign button | Buttons → QuickAdd → Templater/scripts | Calendarium for starter calendar; inspect partial records after failure |
| New Session Journal | Buttons → QuickAdd → Templater/scripts → Calendarium | Correct campaign context and valid matching calendar |
| New NPC / Place / Organization / Quest / Mystery / Party Member | Buttons → QuickAdd → Templater/scripts | Correct campaign/world context and existing record check |
| Main Quest and Quest Board | Dataview | Priority, status and quest number |
| Campaign Index and dashboard tables | Dataview | Metadata and relevant search scope |
| People and Journal Viewers | Dataview | Campaign association and sort fields |
| Status and attitude selectors | Meta Bind | Property type and valid value |
| Class/subclass display | DataviewJS | Separate ordered properties and updated query/template |
| Journal summary cards | Markdown and callouts | Dashboard CSS; cards are authored, not populated by Dataview |
| Campaign control panel layout | Multi-Column Markdown | Buttons render commands separately |
| Map image and pins | Leaflet | Map ID, asset, discovery settings, marker data |
| Apply Map Settings | Meta Bind → Buttons → QuickAdd/script | Leaflet renders resulting block |
| Banner display | Pixel Banner | Banner property and asset; note hero CSS adds decoration |
| Banner inheritance | Creation scripts/templates | Pixel Banner displays the copied property |
| Statblocks | Fantasy Statblocks | Registered creature name or inline definition |
| Personal Character Reference | Markdown | Templater/QuickAdd for creation, manually maintained content |
| DM Screen / spell list tables | Markdown | Static content; optional theme/table styling |
| Handbook section indexes | Native Obsidian callouts and heading links | No new community plugin required |

For exact property formats and filtering behavior consult [[z_Documentation/90 - Reference/Metadata Reference|Metadata Reference]]. For the feature overview consult [[z_Documentation/90 - Reference/Feature Catalog|Feature Catalog]].

## 15. Protect configuration, update carefully and test

Plugin upgrades can change command names, rendering, stored settings or APIs. The calendar integration is a particularly clear example of a framework feature depending on a version-specific implementation. A newer plugin release is not automatically a better match for an existing vault. Conversely, a pinned version is not an instruction to ignore security fixes; evaluate compatibility and security together before relying on it.

### Preserve user data, not only Markdown

| Plugin data | Risk when replaced from a clean framework or another campaign |
|---|---|
| Calendarium | Lost calendars, current dates or events |
| Leaflet | Lost manually placed markers and map-associated state |
| Fantasy Statblocks | Lost custom creatures or layouts stored by the plugin |
| Initiative Tracker | Lost party, encounter or combat state |
| QuickAdd | Missing or changed macros, choice IDs, commands and variables |
| Templater | Wrong template or script folder, altered creation triggers |
| Pixel Banner / Image Converter | Changed visual/import preferences; potentially private account or service settings |
| Homepage / Folder notes / Iconize / Style Settings | Changed startup, navigation or appearance behavior |

Do not assume every setting is safe to copy, share or publish. A plugin data file can contain personal details, online-service credentials, or campaign-specific state. Remove private data from a *copy* of the vault prepared for sharing, not from the working vault. Review code and external service configuration, and preserve originals and backups. A configuration export is not automatically a complete backup of every campaign asset or plugin's external data.

### Safe update sequence

1. Back up the working vault, including its configuration and assets, before a meaningful plugin change. Use a disposable copy for testing if possible.
2. Record the current plugin version and the feature you are changing. Review the official release information for the intended version.
3. Change one dependency at a time where practical. Preserve the local plugin data unless a deliberate migration requires changing it.
4. Test the affected feature and one complete representative workflow. Check both newly created notes and existing notes. Template changes only affect future creations unless an explicit update is performed.
5. If the test fails, preserve evidence of the error and restore the known-good version/configuration from the backup. Do not rerun creation macros repeatedly to force a successful result.
6. Record any confirmed configuration or version change in the documentation so the next archivist can reproduce the working setup.

### Minimal live smoke test

Use a disposable campaign and world that do not collide with actual campaign names. Do not test destructive changes against existing records.

- [ ] Open the Campaign Index manually and through Homepage.
- [ ] Create a campaign and inspect the generated calendar, Setup Quest, Session 0, Character Reference and viewers.
- [ ] Create Session 1 and verify its captured in-game date, journal number and dashboard entry.
- [ ] Create a party member and NPC; edit a property through Meta Bind and verify the relevant Dataview table after reload.
- [ ] Add a quest and mystery; check priorities, statuses and the related dashboard views.
- [ ] Create a disposable map from a test image and verify its setup controls, scale and marker behavior.
- [ ] Open a known creature statblock and test a local banner image; check layout in Reading view.
- [ ] Confirm a pre-existing campaign's data is unaffected, then remove only the disposable test records, associated assets and plugin state as appropriate.

These are proposed verification steps, not a claim that the test has already been run. The full clean-install walkthrough and AI handoff acceptance test are reserved for Stage 6.

## 16. Reference boundaries and further reading

This inventory describes what was actually configured in the supplied v2 snapshots, not all features of every installed plugin. Plugin interfaces, command labels and settings may vary between releases. Some plugins are present without an established framework workflow; those are deliberately documented briefly. The user remains free to use them independently.

The underlying sources reviewed were the enabled plugin list, core settings, plugin manifests and selected settings files in `Development 12.zip`, selected settings from `Production Batch 12.zip` and `Migration Batch 12.zip`, relevant Story World templates, `z_Scripts`, QuickAdd choices, Campaign Index, DM Screen, the Stage 4 documentation and the subsequent Metadata Reference and class/subclass update. No external release lookup or live installation was performed; versions are the bundled versions. Values specific to the snapshot are not universal recommended settings.

**Related reading:** [[z_Documentation/01 - Getting Started|Getting Started]] · [[z_Documentation/90 - Reference/Feature Catalog|Feature Catalog]] · [[z_Documentation/90 - Reference/Metadata Reference|Metadata Reference]] · [[z_Documentation/90 - Reference/Workflow Catalog|Workflow Catalog]]  
**Return:** [[z_Documentation/The Archivist's Handbook|Handbook]]

[[#Plugin Reference|Back to top]]
