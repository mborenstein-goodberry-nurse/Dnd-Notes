# Development and Customization

**Category:** Maintainer's Workshop  
**Audience:** Maintainers and interested customizers  
**Scope:** Safe modification, testing and distribution of changes to the v2 framework  
**Verification:** Procedures derived from the supplied Development 12 framework snapshot, the subsequent Party Class & Subclass update, and the established v2 maintenance process. Examples of proposed changes are identified as such; this note does not implement them.

> [!info] Read this before modifying the framework
> This is an optional maintainer guide, not part of ordinary campaign operation. The [[z_Documentation/99 - Maintainers Workshop/Framework Architecture|Framework Architecture]] identifies the components; this guide explains how to change them safely. If something has stopped working, begin with the [[z_Documentation/90 - Reference/Troubleshooting Reference|Troubleshooting Reference]]. A malfunction is not necessarily a design problem.

*The Archivist recommends experimenting with a duplicate enchanted device before improving the one upon which the entire archive depends.*

> [!abstract]- Table of Contents
> - [[#1. What counts as customization?]]
> - [[#2. The maintenance lifecycle]]
> - [[#3. Establish a safe baseline]]
> - [[#4. Define the change and its acceptance criteria]]
> - [[#5. Trace the actual implementation]]
> - [[#6. Customizing templates and properties]]
> - [[#7. Customizing queries and displays]]
> - [[#8. Customizing presentation and CSS]]
> - [[#9. Customizing commands and scripts]]
> - [[#10. Updating existing notes safely]]
> - [[#11. Worked example — class and subclass standardization]]
> - [[#12. Testing and regression checks]]
> - [[#13. Distribution, installation and recovery]]
> - [[#14. Documentation and sustainable maintenance]]
> - [[#15. Before calling a change complete]]

**Return:** [[z_Documentation/99 - Maintainers Workshop|Maintainers Workshop]] · [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]

**Companion references:** [[z_Documentation/99 - Maintainers Workshop/Framework Architecture|Framework Architecture]] · [[z_Documentation/90 - Reference/Metadata Reference|Metadata Reference]] · [[z_Documentation/90 - Reference/Plugin Reference|Plugin Reference]]

## 1. What counts as customization?

The vault is deliberately editable. The simplest modification is changing a note to suit the person using it. A larger modification changes how future records are created, how existing records are displayed, or how the system interprets information. These are different operations, with different risks.

| Kind of change | Example | Appropriate scope |
| --- | --- | --- |
| Personal note | Add a reminder to a Character Reference | The selected note |
| Personal presentation | Adjust font size, theme or workspace | Local settings; check readability |
| Template customization | Add an optional section to new NPC notes | Source template; existing notes remain unchanged |
| Shared presentation | Refine Session Overview spacing through CSS | Relevant snippet and all matching markup |
| Display or query | Change the People Viewer sorting | All intended copies of that view |
| Metadata contract | Add a new supported status or subclass field | Producers, consumers, existing notes and reference material |
| Creation workflow | Generate an additional note when creating a campaign | QuickAdd choice, scripts, template, output folder and tests |
| Plugin or data change | Replace a map plugin or its stored state | Configuration, compatibility, state preservation and migration |

Do not introduce a new field, macro or plugin when a simple note edit achieves the goal. Conversely, if the same manual correction is needed for every newly generated note, a template fix may be appropriate.

For a campaign-specific addition, first consider whether a shared change is desirable at all. An extra heading in one campaign does not need to become part of every campaign's template. The ordinary note-maintenance guidance is in [[z_Documentation/12 - Maintaining Your World|Maintaining Your World]].

## 2. The maintenance lifecycle

Use the following sequence for changes to the reusable framework. Small changes can pass through it quickly; structural changes should record each stage explicitly.

```mermaid
flowchart TD
    A[Identify need and scope] --> B[Inspect current implementation]
    B --> C[Preserve baseline and make test copy]
    C --> D[Make smallest coherent change]
    D --> E[Static checks]
    E --> F[Live tests in test vault]
    F --> G{Expected behavior and data preserved?}
    G -->|No| D
    G -->|Yes| H{Existing notes need updating?}
    H -->|Yes| I[Preview targeted migration and verify]
    H -->|No| J[Update documentation]
    I --> J
    J --> K[Review and distribute approved changes]
    K --> L[Verify target vault and retain recovery path]
```

A migration is a deliberate update of already-created files, not a consequence of opening a revised template. An update is not complete merely because it works in a fresh note: determine whether existing notes are supposed to inherit the change and test accordingly.

The maintenance method does not require a particular version control arrangement. A named backup and a reviewed list of changed files are enough for small local changes. More extensive development benefits from formal version control, but the specific branch and worktree arrangement used by the original project is separate from this general guide.

## 3. Establish a safe baseline

### Make a separate test vault

1. Finish or save any current edits. Close Obsidian before making a filesystem copy to reduce the risk of capturing inconsistent settings or partially saved files.
2. Copy the vault to a separate directory, including its hidden `.obsidian` directory, templates, scripts and necessary assets. Retain an untouched backup separately. Use local storage where practical; a synchronizing service is not a substitute for an independent backup.
3. Open the copy as a separate vault. Confirm its path before running creation commands or editing files. Give the test vault a recognizable name.
4. Confirm that the relevant plugins, snippets and templates are available. Use the same versions as the target installation where possible. Review community scripts and plugin code before enabling them in a new environment; these components may access local files.
5. Create disposable test data rather than altering actual campaign records for experiments. If a bug only appears in an existing note, reproduce it using a copy of that note and the context it depends on.

A framework-only copy is ideal for testing initial setup and new campaigns. A copy of a populated vault is necessary for testing compatibility, queries involving existing records, and migrations. Use both for substantial changes.

### Record the baseline

Record the vault or framework revision, relevant plugin versions, exact files being changed, expected behavior, and protected data. If a feature depends on live state, record that state as well: for example, calendar name/date, map ID and existing marker count. Do not share secrets or private player information merely to establish a baseline.

| Preserve | Why |
| --- | --- |
| Campaign and world Markdown | Contains the history, properties and relationships the framework exists to serve |
| Images, map backgrounds and attachments | May be shared by many notes; filenames and paths are meaningful |
| Relevant templates, scripts and snippets | Necessary to reproduce the starting implementation |
| QuickAdd and Templater settings | Commands, identifiers, template paths and variables are linked contracts |
| Calendarium and Leaflet data | Contains campaign dates, calendars, events and manually placed pins |
| Gameplay plugin data | May contain custom creatures, encounters or party state |
| Documentation | Establishes the expected behavior before a change |

A backup that cannot be restored is of limited value. Confirm that the copied files are present and readable, and know how you would restore them before proceeding. The Plugin Reference distinguishes framework configuration from plugin-owned campaign data.

## 4. Define the change and its acceptance criteria

Describe the behavior in terms of the user-visible result and the data that should remain intact. A requirement such as “improve Party Member metadata” is too broad to test. “Allow class and subclass to be edited separately while preserving the single combined Class display” is testable.

> [!example]- Reusable change proposal
> **Title:**
>
> **Current behavior / problem:**
>
> **Desired behavior:**
>
> **Scope:** Which features and note types are affected?
>
> **Out of scope:** What should not change?
>
> **Existing-record compatibility:** Should existing records keep working unchanged, or is a migration needed?
>
> **Data to preserve:**
>
> **Acceptance tests:** Include normal, empty, and relevant legacy cases.
>
> **Documentation affected:**
>
> **Recovery plan:**

Choose the smallest coherent scope rather than the smallest possible number of lines. A new metadata field may require several coordinated changes; changing only its display and not its producer is an incomplete implementation.

Use the Change Impact Matrix in the Framework Architecture before editing. If a feature is desirable but not necessary for the current release, keep it in the maintainer's planning notes rather than silently expanding the task.

## 5. Trace the actual implementation

Start with the feature's entry point and follow its data. In this vault, a user may interact with a button, command, property control, or automatic display. Each has a different starting point.

| If changing… | Inspect first | Then trace… |
| --- | --- | --- |
| Button or creation command | Button markup in the current note and its source template | QuickAdd choice, ordered steps, variable producers, destination and template |
| Generated note properties | Source template and the relevant macro | QuickAdd placeholders, Templater expressions, property consumers |
| Dashboard table | Its `dataview` or `dataviewjs` block | Folder source, filter, sorting, value formatting, equivalent views |
| Interactive selector | Meta Bind `INPUT` expression | Property name, allowed values, sort orders and other consumers |
| Note layout | Actual rendered Markdown, callouts and headings | Theme and `.obsidian/snippets/` CSS selectors |
| Map behavior | Map note and its `leaflet` block | `applyMapSettings.js`, Place metadata, marker configuration and plugin state |
| Calendar behavior | Campaign creation script and Session Journal template | Default calendar JSON, Calendarium settings, name matching and date capture |

Search the vault for references to a property, command name, script filename or CSS selector. Include hidden configuration files, source templates, and the already-generated notes that matter. A helper may be referenced by an existing historical note even if it is absent from the current macro registry.

Do not rename a variable based on a similar-looking property name. QuickAdd variables, Templater arguments and YAML keys are different contracts. Inspect their exact spelling and casing. The same applies to a field such as `campaign` versus `campaigns`: they are not interchangeable by default.

Example: adding a new Party status is not just editing the `INPUT[inlineSelect(...):status]` expression in the Party Member template. The Campaign template has a sort order, existing Campaign notes may contain their own copies of that order, and existing Party notes retain the old selector until updated. The Metadata Reference and Chapter 5 also describe the supported statuses. All intended consumers should be considered.

## 6. Customizing templates and properties

The Story World templates are in `z_Templates/1. Story World Templates/`. A template is a source for future notes, not a parent that existing notes inherit from at render time.

### Add an optional field

1. Check the Metadata Reference for a suitable existing property. Prefer reusing an existing meaning instead of introducing a second spelling or competing field.
2. Define the field's type, allowed values, default, and whether it is optional. Decide what absence, an empty value and `Unknown` mean. They need not be equivalent.
3. Add the field to the appropriate template. Do not introduce a QuickAdd placeholder unless the macro actually produces it or intentionally prompts for it.
4. Add any intended display or control. Make it handle an empty value without displaying `undefined` or throwing an error.
5. Find other queries which need the information. Update them only if they are part of the intended change.
6. Test new records and older records lacking the field. Decide whether a migration is needed. Optional properties may be left absent from older notes if all consumers safely handle absence.

For example, a proposed optional NPC `occupation` field (not part of the reviewed v2 implementation) might begin as an empty YAML property. Its display could be omitted when empty or rendered as a dash. Adding this property alone will not make either NPC list display it; those lists need their own query changes if that is desired.

```yaml
occupation:
```

Keep link properties as links where the framework expects them. In YAML, quote wikilinks; distinguish a scalar from a list, and do not replace structured lists of mappings such as `relations` or `affiliations` with unstructured prose. The [[z_Documentation/90 - Reference/Metadata Reference|Metadata Reference]] documents existing shapes.

### Modify a status or other enumerated value

Changing a status value affects more than its label. Establish the meaning, supported storage spelling, sort position, relevant filters and display. Existing stored values should not be silently reinterpreted. If renaming a value, decide whether it is a presentation-only change or a data migration. Do not overwrite an archivist's historical status decisions merely to make every note fit a new list.

### Validate generated output, not just the source

A template may contain QuickAdd placeholders and Templater expressions that are not valid final YAML. Inspect generated notes after execution. Verify that no unresolved placeholders, malformed quote marks, duplicate properties or broken headings remain. Recheck the resulting properties in Obsidian as well as the source Markdown.

## 7. Customizing queries and displays

Dataview reads indexed data; changing a query normally does not change the underlying records. A display that hides a record does not establish that the record has been deleted.

When changing a query, isolate the following parts:

- **Source:** Which folder or collection is searched?
- **Identity filter:** Which `type`, `subtype`, campaign or world values identify eligible records?
- **Relationship resolution:** Which links are compared, and are they resolved relative to their containing note?
- **Sorting and limits:** Which values determine order, and is this a preview or a complete viewer?
- **Formatting:** How are blanks, lists, links, legacy values and unknown information rendered?

For a simple local experiment, duplicate the relevant note in a test vault and adjust only its display code. Be aware that a copied note with the wrong file path or campaign metadata may produce different results even when the query is identical. When the behavior is correct, transfer the tested query into its source template and any selected existing copies.

For example, the Campaign dashboard NPC preview and the full People Viewer both discover campaign-associated NPCs, but the preview limits its results. A change to appearance sorting may require both queries to be revised. Removing a filter or preview limit to make a missing record appear can introduce unrelated records and obscure the original problem.

### Test representative records

| Test case | Expected outcome |
| --- | --- |
| Eligible record with all relevant fields | Appears with correct values and working links |
| Eligible record with optional fields empty | Appears without errors or fabricated values |
| Record from another campaign or world | Excluded when the feature requires that scope |
| Multiple records with equal sort keys | Predictable ordering consistent with the intended tie-breaker |
| Older record using a supported legacy format | Remains readable; no silent misclassification |
| No eligible records | A sensible empty display, not an exception |

Prefer narrow source folders and filters where possible. Do not repeatedly scan the entire vault for each table row if the same data can be collected once. If changing performance-sensitive queries, compare the same campaign and similar cache conditions before and after. Measure if possible, and distinguish observed improvement from expected improvement. A very small test vault cannot establish performance in a large campaign.

If a view appears stale, reload the affected note first. Restart Obsidian if needed, then inspect data and queries. Do not mistake an indexing delay for a failed implementation.

## 8. Customizing presentation and CSS

Presentation changes should preserve the information and behavior of notes. Begin by identifying whether the undesired appearance is produced by the Markdown markup, the theme, an enabled snippet, or a plugin. Inspect the current HTML structure with developer tools when useful; CSS selectors can change with theme, plugin or Obsidian updates.

The reviewed v2 vault uses shared snippets in `.obsidian/snippets/`, including `callout-grid.css`, `infobox-snippet.css`, `note-hero.css`, `note-hero-banner-overlay.css` and `Session Overview Dashboard.css`. Check the active configuration before editing. A snippet file that exists but is not enabled will not affect the view.

Prefer a narrow selector tied to the intended note or callout rather than a broad rule that changes all tables or callouts. Make a small adjustment, reload and inspect it in context. Test both Reading view and Live Preview, light and dark modes if supported, and narrow and wide panes. Check that links, property controls, collapse toggles and buttons remain usable.

> [!warning] Markup is not a CSS problem
> A malformed nested callout cannot reliably be repaired by adding margins or hiding an element. Match the template's quote depth first. In the current Session Overview, adjacent cards inside the grid are separated by `> > >`, while the standalone Conditions section and Detailed scene overview are separated by a line containing a single `>`. The Conditions card itself uses three markers. See the exact examples in the Troubleshooting Reference.

A shared CSS edit can improve existing notes immediately if they already use the relevant markup. A layout redesign that replaces the markup itself requires updating the templates and, if desired, converting existing notes separately. A mixture of supported old and new layouts may be preferable during a staged transition.

Do not remove an older style merely because a new template no longer uses it; inspect existing notes first. If compatibility styling is necessary, label its purpose rather than allowing it to become an unexplained permanent dependency.

## 9. Customizing commands and scripts

QuickAdd coordinates actions. Templater resolves creation-time expressions. Local JavaScript helpers run inside Obsidian and can modify real files and plugin state. Keep experiments in the test vault.

### Modify an existing command

1. Locate the configured choice in QuickAdd and its button action in the source template and existing notes. Record the choice name and ID.
2. Inspect its sequence. Identify the active-file assumptions, prompts, variables, folder preparation, template steps, captures and refresh actions.
3. Change only the necessary step or helper. Preserve the choice ID where possible so hotkeys and other references remain intact. Renaming a command may require updating button actions in existing notes.
4. Test invocation from the intended context. Where a command should reject an unrelated note, test that too. If input is canceled or context is invalid, the operation should stop safely without leaving unnecessary files.
5. Inspect the generated output and any changes to settings or plugin state. Test repeat invocation, name collisions and partial failures where relevant.

### Add a command

Define the required inputs, output location, and whether the action creates or edits a record before implementing it. Use a distinct command name. Register the choice and expose it as a command if needed, then wire the button or hotkey to that actual command. Avoid manually inventing IDs or copying an existing ID into another choice. Use the plugin interface where it can safely perform the configuration.

Follow the established script contract for the caller: QuickAdd action scripts receive `params`; Templater helpers receive `tp`. Use the real macro and helper as a model rather than assuming they can be swapped. For a new script, explicitly validate required context and variables before writing files. Avoid silently overwriting an existing note; where duplicate creation is legitimate, define a clear naming or confirmation behavior.

A JavaScript syntax check is useful but cannot execute Obsidian-specific APIs. If Node.js is available, a maintainer can check an ordinary JavaScript helper without executing it:

```powershell
node --check "z_Scripts/prepareNewCampaign.js"
```

Run from the test vault root. This command is an optional development check, not a prerequisite for using the vault. It verifies JavaScript syntax only. DataviewJS and Templater snippets may need different static checks because their runtime context and syntax differ from standalone helpers.

### Plugin APIs and failure paths

Prefer supported APIs where available. If a feature must rely on an internal plugin method, document the tested plugin version, method dependency, and fallback. The existing automatic calendar feature is a useful example: it relies on the reviewed Calendarium integration and must preserve existing calendars. See [[z_Documentation/99 - Maintainers Workshop/Automatic Campaign Calendars - Development Notes|Automatic Campaign Calendars - Development Notes]].

A failed macro may already have created folders, notes or changed plugin data. Test this possibility rather than assuming an error is transactional. Inspect partial output before retrying. Design new operations to validate early and make their failure state clear. Do not report a successful operation when only some of its outputs exist.

## 10. Updating existing notes safely

A template update and an existing-note migration are separate deliverables. Changing the template establishes the new default. Migrating existing notes applies that change to selected data created under an older version of the framework.

```mermaid
flowchart TD
    A[New template or query] --> B{Existing notes need change?}
    B -->|No| C[Keep existing records as they are]
    B -->|Yes| D[Identify eligible note types and layouts]
    D --> E[Preview exact proposed changes]
    E --> F{Ambiguous or unfamiliar record?}
    F -->|Yes| G[Skip and report for review]
    F -->|No| H[Apply to isolated copy]
    H --> I[Compare content and verify rendering]
    I --> J[Review before applying to working vault]
    G --> K[Decide separately how to handle exception]
```

For a handful of notes, editing them in Obsidian may be simplest. For a large set of similar records, a narrowly scoped script or a reviewed patch can be appropriate. Do not replace complete campaign or world notes with empty copies of a newer template.

### Migration requirements

- Work from the latest target files, not an older snapshot if newer edits exist.
- Limit the search to intended note types and folders, using schema and layout recognition rather than names alone.
- Establish a backup, a dry-run preview and a distinct apply step. Do not write on a dry run.
- Preserve all unrelated properties, links, prose, attachments, history entries and manually customized content.
- Reject or skip ambiguous layouts and report their paths. A skipped note is an exception to review, not permission to overwrite it.
- Validate the resulting YAML of changed records; preserve meaningful ordering and list positions. Check affected links and relevant reciprocal relationships where the migration touches them.
- Run the preview again. For a deterministic conversion of a fixed set of files, it should propose no additional changes to already converted records. Exceptions may remain listed.

Prefer a minimal change to the relevant portion of an existing note. Some tools reserialize an entire YAML block, altering comments, quoting or formatting; test and review their output even when the parsed data remains equivalent. Preserve encoding and avoid unrelated line-ending churn where practical.

### Delivery and verification

Keep the framework update separate from the data migration. A person with a fresh vault may need only the first; someone with historical notes may need both. Report the number and paths of changed, added, removed and skipped files. Provide explicit destination paths and indicate any required manual actions. For a ZIP update, extraction does not delete renamed or obsolete files; supply explicit reviewed removal or relocation instructions if needed.

If a patch targets a specific baseline, warn the user about any intervening edits. Avoid overwriting a more recent file with a complete replacement derived from stale content. Verify on the actual imported files, not just the patch that was prepared.

## 11. Worked example — class and subclass standardization

This example describes the actual v2 consistency update, not an additional feature proposal. Some existing notes had combined class and subclass information in one property, while other notes had begun using separate properties. The desired outcome was independent editing with the existing combined display preserved.

**Scope:** the Party Member and Campaign source templates, relevant existing Party Member notes, and supported existing Campaign dashboard queries. Character histories, other metadata, unrelated campaign files and plugin state were not meant to change.

| Before | After |
| --- | --- |
| Some characters stored a combined class string | Separate `class` and `subclass` properties |
| Other characters already had separate fields | Existing fields retained |
| Some display code was customized locally | Reusable formatter in the intended template and dashboard copies |
| Older layouts might differ | Skip unrecognized layouts for separate review |

A fictional character with two classes illustrates the storage contract:

```yaml
class:
  - "[[Cleric]]"
  - "[[Druid]]"
subclass:
  - "[[Life Domain]]"
  - "[[Circle of Stars]]"
```

The combined display is `Cleric (Life Domain); Druid (Circle of Stars)`. The formatter uses positional pairing for matching lists and omits `Unknown` subclass placeholders. Unequal list lengths are displayed without guessing pairings. This behavior is documented in the Metadata Reference. Preserve the old combined value if it cannot be reliably separated; do not invent a subclass to make the display look complete.

The source change touched `z_Templates/1. Story World Templates/Creatures/Party Member.md` and `z_Templates/1. Story World Templates/Notes/Campaign.md`. The existing-note updater was a separate operation; the source templates were not substituted for existing character notes.

| Acceptance case | Expected display or action |
| --- | --- |
| Single class and known subclass | One Class line, with subclass in parentheses |
| Class without subclass | Class alone |
| Empty class and subclass | Dash |
| Multiple classes with aligned subclasses | Corresponding pairs separated by semicolons |
| Missing first subclass with explicit `Unknown` placeholder | First class alone; second paired correctly |
| Unequal list lengths | Known values visible, without claiming a pairing |
| Straightforward legacy combined entry | Convert only when separation is unambiguous |
| Unrecognized campaign dashboard | Leave unchanged and report for manual review |

The historical migration run reported 35 notes updated and four older dashboards skipped; a subsequent dry run reported zero further updates and the same four exceptions. That establishes the scope and repeatability of that run, not a universal expected count for other vaults. Static comparison supported preservation of unrelated content. Live display and current installation state must be checked in the actual target vault.

This example demonstrates why a seemingly small visual change can need a metadata contract, two template edits, compatibility handling, a separate migration, verification and a documentation correction.

## 12. Testing and regression checks

Static checks and live checks serve different purposes. Neither substitutes for the other.

| Check | What it can establish | What it cannot establish |
| --- | --- | --- |
| Compare files against baseline | Exact content changes and scope | Correct plugin behavior |
| Parse generated YAML | Syntactic validity and expected structure | Whether a value is historically correct |
| JavaScript syntax check | Standalone syntax validity | Availability of Obsidian runtime APIs |
| Mocked logic test | Behavior for specified inputs | Actual plugin integration |
| Inspect queries and links | Intended filters and known link targets | Complete runtime indexing behavior |
| Live disposable campaign | Actual creation and display in that environment | Compatibility with every legacy layout |
| Live existing-record test | Compatibility with representative real data | Correctness of every other unrelated feature |

Choose tests based on the Change Impact Matrix. For a broad framework release, use a wider smoke test. Suggested disposable fixtures include a new world and campaign, a second campaign in the same world, a handful of Party Members with varied class/status values, NPCs associated with only one campaign, two linked Places, an Organization with affiliations, Quests of equal and differing priorities, Mysteries with different recency, and a map with both note-based and manual pins.

### Regression checklist

- [ ] New campaign creation completes, including the expected starter files and matching editable calendar. Existing calendars are unchanged.
- [ ] A regular journal captures its in-game date, numbering and previous-session link. Existing journal history is intact.
- [ ] Party display handles ordinary, empty, multiclass and relevant legacy values. Status controls and sorting work.
- [ ] Campaign previews and full viewers preserve their intended filters and limits. Cross-campaign shared records appear only where appropriate.
- [ ] Quest priority, Setup Quest behavior and Mystery recency remain correct.
- [ ] Linked world records, geographic hierarchies and incoming relationships render as intended.
- [ ] Map settings, scale, coordinates and manually placed pins are preserved.
- [ ] The changed presentation works in relevant view modes and pane widths. Nested callout structure is correct.
- [ ] Creation cancellation, invalid context and foreseeable name conflicts do not produce misleading success or overwrite records.
- [ ] Documentation accurately describes changed behavior and supported limitations.

Not every item is needed for a narrow CSS edit. Select the affected cases and adjacent dependencies, and record the cases not tested. For example, a new calendar test is insufficient if the session template can no longer read the resulting date. The second operation is the relevant integration test.

### A compact test record

| Test | Expected | Observed | Result / limitations |
| --- | --- | --- | --- |
| New record | Describe expected output | Record what actually happened | Pass / Fail / Not run |
| Empty or legacy value | Describe fallback | Record actual display | Pass / Fail / Not run |
| Existing data preservation | Identify protected files/state | Record comparison | Pass / Fail / Not run |

Use `Not run` or `Needs live verification` where appropriate. Never mark a test as passed just because the code appears correct. When requesting help, include exact errors, source excerpts, versions and reproducible steps without exposing unrelated private data.

## 13. Distribution, installation and recovery

Prepare a release package containing only the approved changes. Document the starting baseline, files included, destination paths, prerequisites, whether existing records need separate conversion, known limitations, and tests performed. A release can be a handful of Markdown and JavaScript files; it does not require a complete replacement vault.

Before installing a change into a working campaign, preserve a current backup and compare the target against the tested baseline. Check specifically for changed versions of affected plugins, locally customized templates and embedded queries. Review differences in plugin settings rather than assuming configuration can be copied wholesale.

If installing a ZIP, extract relative paths into the vault root and review replacements. Do not copy test campaign records, scratch data, temporary calendars, workspace state or unrelated plugin data into a working vault. A test-created calendar belongs to the test data, not to a framework release. The reusable default calendar JSON and the script that creates a calendar are different from Calendarium's stored calendar data.

After installation, run a targeted smoke test and check existing records. If a disposable campaign is created in the working vault for this purpose, carefully remove only its temporary records, world if unused, and associated calendar or other state; check that existing shared-world records have not been removed. Prefer testing on the copy where possible.

### Recover from a failed change

1. Stop the operation. Preserve exact errors and the current affected files, including any newer edits made after the backup.
2. Determine which files and plugin-owned state changed. If a command partially succeeded, identify its outputs before retrying.
3. Restore the relevant framework files or reverse the precise migration. Restore plugin state only when needed, from a suitable backup; do not undo unrelated campaign progress.
4. Reopen the vault, check the relevant feature and verify protected records and state. Reconcile any newer edits separately.
5. Record the failed case, repair the test copy and repeat verification before another release attempt.

An older full-vault backup is a last-resort recovery option, not the default for a single failed template change. If necessary, recover it as a separate vault first and merge only the required information after comparison.

## 14. Documentation and sustainable maintenance

The Handbook is part of the framework's release process, not a retrospective task to be postponed indefinitely. When a change alters a user-facing feature or maintenance procedure, update the relevant material in the same development cycle.

| Change | Documentation to consider |
| --- | --- |
| New field, status or value format | Metadata Reference and relevant user chapter |
| New or revised creation action | Feature Catalog, Campaign Dashboard chapter, Architecture and relevant workflow |
| New plugin dependency or settings requirement | Plugin Reference, Architecture and setup instructions |
| Changed query or display | Relevant chapter, Metadata Reference dependency matrix, Troubleshooting Reference |
| Changed layout or CSS | Feature chapter, Architecture and troubleshooting examples |
| New compatibility issue | Troubleshooting Reference and architecture limitations |
| Revised recommended working convention | Recordkeeping chapter and relevant workflow/AI instructions, if affected |

Keep framework requirements separate from recommended practices and personal preferences. A newly negotiated campaign-specific convention may belong in its optional Shared Processing Standards note, not the universal Handbook. See [[z_Documentation/17 - The AI Collaboration Guide|The AI Collaboration Guide]]. An untested future workflow belongs in planning rather than instructions that claim it works.

For a completed change, record a short entry with the affected features, relevant notes, verification level and outstanding work. The Workshop's [[z_Documentation/99 - Maintainers Workshop/Inventory and Roadmap|Inventory and Roadmap]] is the current planning reference. Use a consistent change log when maintaining subsequent releases.

Keep example code and diagrams synchronized with actual behavior. If a repair involves a single character of Markdown, show the exact working structure rather than an approximate reconstruction. Check the Handbook's links and headings after renaming a note. A small documentation inconsistency can be as frustrating as a small implementation inconsistency.

## 15. Before calling a change complete

- [ ] The desired behavior and scope are clear.
- [ ] The actual implementation and affected consumers have been inspected.
- [ ] The baseline is recoverable; protected campaign and plugin data are identified.
- [ ] The smallest coherent framework change has been tested.
- [ ] New notes and relevant existing notes behave as intended, or remaining compatibility limits are stated.
- [ ] Any existing-note conversion is separately reviewable, tested and scoped.
- [ ] The release contains no unrelated test data or unnecessary settings replacements.
- [ ] Documentation and known limitations are current.
- [ ] Verification distinguishes source review, simulated checks and live results.
- [ ] The working vault is verified after installation, or that verification is explicitly pending.

A useful maintenance process can be carried out with ordinary backups and a reviewed patch. The particular version control and branch procedures of the original project are documented separately so another maintainer can choose their own arrangement.

**Return:** [[z_Documentation/99 - Maintainers Workshop|Maintainers Workshop]] · [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]

[[#Development and Customization|Back to top]]
