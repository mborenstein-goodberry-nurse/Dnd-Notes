# Troubleshooting Reference

**Category:** Technical reference  
**Audience:** All archivists and maintainers  
**Scope:** The v2 Obsidian D&D vault  
**Verification:** Source-reviewed against the supplied framework and handbook; live reproduction of individual faults is not implied.

> [!info] Start with the symptom
> This reference is for a feature that is not behaving as expected. It is not a list of changes every archivist needs to make. Work through the relevant checks in order, stopping when the problem is resolved. Protect existing records and plugin data before attempting repairs.

*The Archivist recommends checking whether the door is locked before attempting to remove the wall. This principle applies to a surprising number of enchanted mechanisms.*

> [!abstract]- Table of Contents
> - [[#1. First response and symptom index]]
> - [[#2. Vault startup and navigation]]
> - [[#3. Buttons, commands and note creation]]
> - [[#4. Campaign setup and Calendarium]]
> - [[#5. Dataview and interactive properties]]
> - [[#6. Campaign Index and Party displays]]
> - [[#7. People, places, organizations and relationships]]
> - [[#8. Quests and mysteries]]
> - [[#9. Session Journals and Character References]]
>   - [[#Session Overview escapes the infobox or cards merge]]
> - [[#10. Maps and markers]]
> - [[#11. Images, banners and formatting]]
> - [[#12. DM Screen and gameplay references]]
> - [[#13. File moves, backups and plugin data]]
> - [[#14. Optional assisted workflows]]
> - [[#15. Escalating a problem and confirming a repair]]
> - [[#16. Known limitations and source scope]]

**Return:** [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]  
**Companion references:** [[z_Documentation/90 - Reference/Metadata Reference|Metadata Reference]] · [[z_Documentation/90 - Reference/Plugin Reference|Plugin Reference]]

## 1. First response and symptom index

Before changing anything, establish what actually failed. Did a control fail to appear, did its command fail to run, did the command create the wrong file, or did the expected file exist but not appear in a table? These are different problems, even if all four look like “the button doesn't work.”

### The least-disruptive repair order

1. Identify the affected note and the feature. Record the exact error, if one appeared. Note whether it affects a single record, an entire campaign, or the whole vault.
2. **For stale or missing Dataview results, reload or reopen the affected note first.** The supplied `QuickAdd: Reload Page` command rebuilds the active view; the bundled Windows hotkey is `Ctrl+R`. The current local binding can be checked under Settings → Hotkeys.
3. If the display remains stale, fully close and reopen Obsidian. Avoid rerunning a creation command as a refresh technique.
4. Check the appropriate view mode, plugin availability, and whether the intended files and properties exist. Compare with a working record of the same type, preferably from the same framework version.
5. Check the specific dependency, filter, command or configuration identified in the sections below. Correct the smallest supported cause.
6. If a script, template, settings file, or many records need to change, make a recoverable backup and test in a separate copy first. Do not modify several systems at once merely to see what happens.

A creation error deserves an additional precaution **before retrying**: inspect the intended destination. QuickAdd may have created a file before a later template step failed. A second run can create a duplicate, an incorrect number, or another incomplete record. Preserve any real notes or manual entries before removing a confirmed disposable fragment.

### Find the relevant section

| Symptom | Start here |
| --- | --- |
| Vault opens to an unexpected page, no dashboard, missing sidebar | [[#2. Vault startup and navigation|Startup and navigation]] |
| Button is raw text, command missing, note created in wrong folder | [[#3. Buttons, commands and note creation|Creation commands]] |
| New campaign incomplete, New Session reports calendar error | [[#4. Campaign setup and Calendarium|Campaigns and calendars]] |
| Query error, stale results, control not saving | [[#5. Dataview and interactive properties|Dataview and Meta Bind]] |
| Campaign count, party roster, class/subclass incorrect | [[#6. Campaign Index and Party displays|Campaign and Party displays]] |
| Missing NPC, wrong affiliations, missing related Place | [[#7. People, places, organizations and relationships|World records]] |
| Main Quest incorrect, Mystery missing or incorrectly sorted | [[#8. Quests and mysteries|Objectives and discoveries]] |
| Session Overview breaks apart, Conditions or Detailed scene overview appears outside the infobox | [[#Session Overview escapes the infobox or cards merge|Session Journal quote separators]] |
| Wrong session number, date, Previous Session or summary | [[#9. Session Journals and Character References|Journals and references]] |
| Map placeholder, incorrect distance, missing pin | [[#10. Maps and markers|Maps]] |
| Broken portrait, banner or dashboard card layout | [[#11. Images, banners and formatting|Presentation]] |
| Rules link, statblock, shortcut or spell list problem | [[#12. DM Screen and gameplay references|Gameplay references]] |
| Missing data after copying or updating a vault | [[#13. File moves, backups and plugin data|File and settings preservation]] |
| Incorrect assisted output or incomplete import | [[#14. Optional assisted workflows|Advanced workflow recovery]] |

## 2. Vault startup and navigation

### The Campaign Index does not open on startup

Open `Campaigns/Campaign Index.md` directly in the file explorer or through the Quick Switcher. The Handbook can be found at `z_Documentation/The Archivist's Handbook.md`. If both are present, the missing startup page does not by itself indicate data loss.

Check that you opened the intended vault root, rather than its parent folder or only a subfolder. The vault root contains `Campaigns`, `Worlds`, `z_Templates`, `z_Scripts`, and the hidden `.obsidian` configuration directory. On a copied vault, verify that the configuration was copied as well. Review the Homepage plugin and its configured target if the Index does not open automatically.

If community plugins were not loaded, review the trust and Restricted mode settings before enabling them. Only enable plugins and executable vault content you trust. A disabled plugin is not a reason to download random replacements or enable external command execution.

### Links, tabs and navigation

| Symptom | Checks |
| --- | --- |
| A link opens a blank or new-note target | Verify that the intended file actually exists; check spelling, renamed files and full paths. Cancel accidental note creation. |
| A link opens another note of the same name | Use the full vault-relative path and a display alias. For duplicate rules articles, verify category and edition. |
| A heading link does not jump | Check that the destination heading still exists and matches the heading link. |
| A folder note does not open on clicking the folder | Open its actual Markdown file; check the Folder Notes plugin and the configured naming behavior. |
| A printed shortcut does nothing | Check Settings → Hotkeys for the actual command and binding. Use the Command Palette or ordinary tab navigation if the shortcut is absent. |
| A viewer is missing from an older campaign | Inspect its campaign folder for the expected Markdown file before assuming the entire campaign needs recreation. A missing viewer can be restored separately after reviewing the relevant template and context. |

See [[z_Documentation/01 - Getting Started|Getting Started]] and the navigation and hotkey sections in the [[z_Documentation/90 - Reference/Plugin Reference|Plugin Reference]].

## 3. Buttons, commands and note creation

The typical creation chain is **Buttons → registered QuickAdd command → macro and scripts → Templater → generated note → Dataview display**. Diagnose the first stage that failed rather than replacing the whole chain.

| Symptom | Likely stage | First check |
| --- | --- | --- |
| A `button` block is displayed literally | Rendering | Reading view, Buttons enabled, intact fenced block |
| Button appears but command is unavailable | QuickAdd registration | Find the exact named command in the Command Palette |
| Command opens a prompt but rejects the name | Input or context | Required name, invalid filename characters, existing file, correct active note |
| File created with `<% ... %>` still visible | Templater processing | Template/script paths, plugin enabled, exact error, partial output |
| File saved in the wrong folder or world | Context or macro | Active Campaign Dashboard, world and campaign values, actual generated destination |
| File exists but no automatic row appears | Metadata or display | Follow [[#5. Dataview and interactive properties|Dataview checks]], then the affected record section |

### A command is missing or a macro stops midway

Check QuickAdd, Templater and Buttons in Community plugins. Compare the configured choice and command name with the actual button block. For example, `QuickAdd: Macro - New Campaign` is the command used by the supplied creation control. Verify QuickAdd's template folder (`z_Templates`) and Templater's template and user-script folders (`z_Templates` and `z_Scripts`). The supplied configuration triggers Templater on new-file creation. System command execution is disabled and not required for the vault's JavaScript helpers.

A choice's name alone does not recreate its macro. Nested choices, identifiers, variable names, and script paths are meaningful. Do not delete and recreate the command casually or add another template trigger to a folder as a workaround. The bundled configuration contains a legacy folder-template mapping; do not rely on that obsolete path for current sessions.

### A note has been partly created

Inspect the note before retrying. If it contains useful entries, copy those to a safe location. Identify which stage failed (file creation, frontmatter generation, renaming, or display). Check other starter files if the interrupted operation was New Campaign. Correct the cause. Only remove a partial file once you have confirmed it contains no data that needs preservation, is not already referenced as a valid record, and is not another real session or note with a similar name. If it is recoverable, finish that note instead of creating a competing one.

### Wrong active note or duplicate name

For ordinary creation, start from the campaign's main dashboard, not a world note, another campaign, or the Campaign Index. Check whether the same record already exists in the world. A world NPC may simply need an additional campaign association; creating a duplicate is not the solution. Avoid reserved filename characters (including `?` and `:` on Windows); put the actual question in a Mystery's `summary` rather than its filename.

See [[z_Documentation/02 - Creating Your First Campaign|Creating Your First Campaign]], [[z_Documentation/04 - The Campaign Dashboard|The Campaign Dashboard]], and the QuickAdd section of the [[z_Documentation/90 - Reference/Plugin Reference|Plugin Reference]].

## 4. Campaign setup and Calendarium

### New Campaign is incomplete

A successful creation normally makes the campaign note, Character Reference, Setup Quest, Quest Board, Mystery Viewer, Journal Viewer, People Viewer and Session 0, as well as preparing campaign/world context. The starter calendar is an additional operation. Its failure need not mean the entire campaign failed.

Inspect the campaign folder and world folder before retrying. Check whether a same-named campaign or world already existed. Do not overwrite a populated world or existing campaign to recover a missing starter note. If a single viewer or starter file is missing, restore only that file using the correct campaign context and current template. Check that the campaign dashboard and Index recognize the actual campaign note.

### New Session warns that the calendar date is unavailable

The current Session Journal template warns if its named Calendarium calendar or current date cannot be resolved. It creates a numbered journal with `gameDate: "Not set"` and no `fc-date`, just like the undated Session 0 and Quest behavior. New campaigns normally receive a basic calendar (January 1, Year 1), but using a calendar is optional.

1. Confirm the journal has valid properties, a number, and the usual overview. If an older template left a partial `New Session` note, preserve any manual writing before recovering it. Do not repeatedly create sessions.
2. If you use in-game dates, confirm Calendarium is enabled. Open Settings → Calendarium and locate the calendar whose name **exactly matches the campaign name**. Do not confuse the world's name with the campaign's name.
3. If a matching calendar exists, preserve it and verify its current date. If the intended calendar was renamed, review other notes that reference it before correcting the name. If no matching calendar exists, create one in Calendarium with the exact campaign name.
4. Set a valid current year, month and day, using the campaign's actual calendar and story date. The starter date is only a placeholder.
5. Verify the generated journal, and update its in-game date only when the actual session date is known. Future journals capture the configured date; do not duplicate an existing journal.

For campaigns that do not track in-game dates, leaving `Not set` is intentional. Never write placeholder zeroes or assume the starter calendar date is correct.

### The starter calendar is not generated

The supplied `prepareNewCampaign.js` uses an internal Calendarium 2.1.0 settings-store method to add a calendar from `z_System/Default Campaign Calendar.json`. It checks for an existing calendar of the same name and leaves it alone. The macro warns and continues if calendar creation is unavailable or unsuccessful. Do not manually replace `.obsidian/plugins/calendarium/data.json` to make a starter calendar appear: that file may contain the actual dates and events for other campaigns.

Check the plugin, the default calendar JSON file, the exact warning and the installed version. Use the manual setup procedure above as a supported recovery. For maintainers, the implementation and compatibility considerations are in [[z_Documentation/99 - Maintainers Workshop/Automatic Campaign Calendars - Development Notes|Automatic Campaign Calendars — Development Notes]]. The automatic calendar and normal session creation were live-tested during development and migration; future plugin versions may behave differently.

### The date is wrong but the journal exists

The journal stores a creation-time date, not a live reference to today's game date. Check the matching calendar, the journal's `fc-calendar`, `fc-date`, `gameDate` and real-world `date` against the actual session. Correct a historical value only when evidence supports a correction. Do not update all previous journals merely because the calendar advanced, and do not insert an invented date for an unknown historical event.

See [[z_Documentation/03 - Your First Session|Your First Session]] and [[z_Documentation/07 - Session Journals and Character References|Session Journals and Character References]].

## 5. Dataview and interactive properties

### Stale, missing or erroneous displays

**Reload the affected note first, then fully restart Obsidian if the problem persists.** This frequently resolves stale rendering or indexing symptoms without changing any records. The supplied `reloadView.js` rebuilds the active leaf. Automatic refresh is a configurable Dataview preference, not a prerequisite that every vault must set identically.

If the display remains incorrect:

1. Check whether Dataview is enabled and whether the query uses ordinary Dataview, `dataviewjs`, or an inline expression. Confirm the relevant JavaScript/inline setting is enabled for trusted framework notes. Compare Reading view and Live Preview if appropriate.
2. Open the source note that should appear. Check its actual path, valid frontmatter, `type`, `subtype`, campaign/world associations, and the feature-specific fields. A body heading or sentence does not substitute for a property.
3. Check link targets. A link to a missing note or the wrong same-named file may be readable text but cannot supply the metadata the query expects.
4. Compare storage shape: single link versus list, numeric value versus text label, exact field name versus an informal synonym. Use the [[z_Documentation/90 - Reference/Metadata Reference|Metadata Reference]] to identify the supported shape and query dependencies.
5. Check whether filtering explains the result. A preview can intentionally exclude resolved, inactive or older records. Open the full viewer before assuming a record is lost.
6. If the source data is correct, inspect the query only then. Keep the error text and a copy of the original query. A valid empty result differs from an exception. If code is involved, reproduce in a copy of the vault before changing shared templates.

### Property controls do not render or save

The `INPUT[...]` and `VIEW[...]` controls use Meta Bind; they are not Dataview queries. If their syntax appears literally, check Meta Bind and the view mode. If the control appears but the value is invalid, inspect the bound property, supported options, and actual stored data type. A property change may not immediately refresh an independent Dataview table. Follow the reload order above before changing the value again. Meta Bind's JavaScript option is separate from DataviewJS and is not needed for the supplied ordinary inputs and math views.

If an edited value reverts, confirm the file was saved and is not being overwritten by a sync conflict or another editor. Record the original value before testing. Never change a character's established status merely to force it into a table.

## 6. Campaign Index and Party displays

| Symptom | Diagnosis and recovery |
| --- | --- |
| Campaign missing from Index | Reload, restart if necessary, then check `Campaigns/<Campaign>/<Campaign>.md` and `type: Campaign`. Verify the intended campaign rather than recreating it. |
| Index count differs from Journal Viewer | The Index reports highest whole session number; the full viewer counts matching journal entries. Session 0, fractional interludes, gaps and duplicates can explain a difference. Review actual numbers before treating this as an error. |
| Party Member missing | Check `Campaigns/<Campaign>/The Party/`, `type: Creature`, `subtype: PC`, and the exact single `campaign` association. |
| Party sorted unexpectedly | Check the exact supported `status` values and the version of the dashboard query. Older existing notes may still use an older status ordering. Status sorting is not based on last appearance. |
| Class line missing a subclass | Check separate `class` and `subclass` properties, wikilinks, and the renderer version. A pre-standardization note or dashboard may not consume `subclass` yet. |
| Multiclass pairings appear wrong | Check the positional alignment of the two lists, including `Unknown` placeholders for missing subclasses. Do not guess a class/subclass association to make a display look tidy. |
| A legacy class value appears twice | Check whether the old combined class text and separate subclass coexist. Preserve established information and convert only when the correct association is known. |
| Party thumbnail visible, portrait absent in individual note | Current template uses `image` for the dashboard thumbnail; an individual portrait can be added as a normal body embed. This is not automatically a broken image. |

A Party Member's ongoing membership status is separate from their participation in an individual session. Review the meaning of the status before changing it. A historical death, return or absence may warrant a dated history entry without requiring an arbitrary current-status change.

See [[z_Documentation/05 - People, Places, and Organizations|People, Places, and Organizations]] and [[z_Documentation/90 - Reference/Metadata Reference|Metadata Reference]].

## 7. People, places, organizations and relationships

After the standard Dataview reload and restart sequence, inspect the source record that actually supplies the relationship. A reverse table often reads another note's property, not the note you are currently viewing.

| Symptom | What to inspect |
| --- | --- |
| NPC absent from dashboard preview | Only ten recent NPCs appear. Open the full People Viewer before editing the record. |
| NPC missing from full viewer | Correct world People folder, `type: Creature`, `subtype: NPC`, and matching `campaigns` association. Confirm the viewer itself is the current campaign's `People.md`. |
| NPC appears lower than expected | The appearance sort resolves `statusAsOf` to a Session Journal's `sessionNum`. Check the link and the journal's number; note modification date is not a substitute. |
| Place or Organization missing from campaign | Check correct world folder, note type, and campaign association. Shared world records may be visible through another relationship without appearing in the current campaign's dashboard. |
| Child Place missing from hierarchy | Verify `parentLocation` points to the intended parent; for campaign dashboard grouping, check the parent's association as well. Avoid a circular parent chain. |
| Person missing from residents | Check the world NPC's `home` link. The last-known-location list instead uses the NPC's `location`. These Place lists do not automatically include Party Members. |
| Organization member missing | Inspect the person's `affiliations` list and the nested `organization` link. A name in prose or a `leader` field is not a membership entry. For PCs, check that the organization's campaign list includes the PC's campaign. |
| Headquarters or organization hierarchy absent | Verify the actual `headquarters` or `parentOrganization` link, rather than an unlinked description. Headquarters lists may include organizations in child Places. |
| Relationship shows only one way | Inspect `relations` on the originating note and the reverse query scope. A missing inverse entry is not always an error; use the roles, direction and certainty appropriate to the established relationship. |
| Relationship opens a similarly named person | Resolve exact note identity using a full-path wikilink and alias. Do not merge records merely because names match. |

Use the documented nested object format for `affiliations` and `relations`. Adding a plain-text name to a list will not necessarily supply the nested fields a query reads. Review both ends of changed relationships when appropriate, but do not create unsupported reciprocal claims just to make a table symmetric. Check whether the intended inverse display already reads the originating entry.

If a correction changes an established location, status or relationship, preserve the history and its relevant checkpoint. The current-state properties and Campaign History & Knowledge serve different purposes.

See [[z_Documentation/05 - People, Places, and Organizations|People, Places, and Organizations]], [[z_Documentation/12 - Maintaining Your World|Maintaining Your World]], and the relationship sections of the [[z_Documentation/90 - Reference/Metadata Reference|Metadata Reference]].

## 8. Quests and mysteries

### Quest Board and Main Quest

| Symptom | Checks |
| --- | --- |
| New Quest creates a note in an unexpected location | Start from the campaign root dashboard. The nested Quest Board button is a known context-sensitive path to verify separately. Inspect the created file before retrying. |
| Quest absent from active display | Check folder, `type: Quest`, exact `campaign`, and `status: Active`. Completed quests are displayed on the full board; other statuses are not necessarily listed. |
| Setup Quest appears as Main Quest | Expected while it is active: priority 0 and quest number 0 are intentional. Finish or change its status when appropriate; do not alter the selector to exclude it. |
| A different Quest is shown as Main Quest | Among eligible active quests, lower numeric `priority` wins, then lower numeric `questNum`. Check stored numbers, not merely labels or note titles. |
| Progress boxes checked but quest remains Active | The checklist does not automatically complete the quest. Use the status control or property when the objective is actually completed. |
| Quest headline empty | Check `summary`. The narrative body does not automatically provide the headline. |
| Quest number is duplicated or surprising | Verify existing numeric `questNum` values directly inside the campaign's Quest Board folder. The numbering helper uses the maximum plus one, relying on metadata. Correct a specific numbering error without renumbering unrelated records. |
| Quest giver missing from reverse table | Check that `questGiver` is a single resolvable link, not a list or plain name; verify target and world scope. |

Undiscovered or inactive records are not a privacy mechanism. A note excluded from a dashboard may still be discoverable through search, links, or other views.

### Mystery Viewer

| Symptom | Checks |
| --- | --- |
| Mystery missing from dashboard | Open the full viewer; resolved mysteries and open mysteries beyond the ten-entry preview are intentionally omitted there. If missing from the full viewer, check the note type, campaign, folder and status. |
| Recency appears wrong | Verify `lastSeen` or fallback `firstSeen` links to the correct Session Journal with a valid `sessionNum`. Editing the mystery today does not make it the most recent discovery. |
| Related Session Journal missing | Check whether the journal actually links the mystery or is referenced as its first or last discovery, and that the journal is in the relevant campaign scope. |
| Related NPC, Place or Quest absent | Check the appropriate structured association and actual target. An ordinary prose reference is not always the input to the reverse table. |
| Expected reverse Mystery list absent on Organization | The current Organization template does not provide that reverse table. Maintain the supported association on the Mystery and add a meaningful link where useful. |

A completed Quest does not automatically resolve an associated Mystery. Update the respective records only when their own objectives or questions are answered. See [[z_Documentation/06 - Quests and Mysteries|Quests and Mysteries]] for the full lifecycle and the Briarford example.

## 9. Session Journals and Character References

For creation-time calendar errors, use [[#4. Campaign setup and Calendarium|Campaign setup and Calendarium]] first.

| Symptom | Checks |
| --- | --- |
| Wrong or duplicate session number | Check the directly contained Session Journal notes, their numeric `sessionNum` and `type`. The helper computes floor(highest valid sessionNum) + 1, or 0 when none are found; it ignores blanks/invalid values and does not fill gaps. |
| Fractional session should be followed by a whole number | Normal creation uses the next whole number above the maximum. If it does not, check the active template/helper versions, then review the generated number, filename and navigation. |
| Previous Session missing or wrong | Check gaps, duplicate or fractional numbers and the actual intended predecessor. The footer was generated once; update the link when correcting historical numbering. |
| New journal missing from dashboard | Check the ten-entry preview, exact campaign association, note type, folder and number. The full Journal Viewer has a different scope/filter. |
| Dates differ across displays | Check `displayDate`. It overrides the Campaign Dashboard preview; the full Journal Viewer and standard overview use `date`. |
| Summary empty but Log contains text | Populate the `summary` property. The template does not extract a summary from prose. |
| Party, People, Locations, Gains or Conditions empty | These dashboard cards are maintained Markdown content. Adding frontmatter or creating a linked NPC does not automatically populate them. |
| Scene or detail sections look merged or escape the infobox | Check the exact quote separators in [[#Session Overview escapes the infobox or cards merge]]. |
| Character Reference shows outdated class, abilities or spells | This is a manually maintained quick-reference note, not a live character sheet or automatic projection of Party Member metadata. Update the relevant reference content deliberately. |
| Dashboard opens generic reference instead of a named PC's | It normally links to `Character Reference.md`. Use the generic note to navigate to named references or adjust the link intentionally. |

### Session Overview escapes the infobox or cards merge

**Symptom:** Conditions appears in the overview, but the collapsible Detailed scene overview appears outside it, loses its expected layout, or seems to belong to the wrong callout. Alternatively, two cards within the Party / Locations / People / Gains grid may merge. This can happen after editing a journal's Markdown even when all of its data is correct.

**Cause:** A missing blockquote marker (`>`, sometimes affectionately called the carrot) changes the nesting boundary. A completely empty line is not equivalent to a quoted blank line. The Session Overview is a parent callout containing nested callouts, and each separator must retain the appropriate enclosing quote depth.

**Repair the Conditions-to-scenes boundary:**

1. Open the affected journal in Source mode so the literal Markdown is visible. Locate the end of the Conditions card and the beginning of Detailed scene overview.
2. Restore a standalone `>` line between them. Keep the existing content and callout attributes. The current regular Session Journal template uses this structure:

```markdown
> > > [!todo|red no-title no-icon]
> > > ### Conditions
> > > - *None recorded.*
>
> > [!tip|session-scenes]- Detailed scene overview (expand)
> > -
```

Conditions is a standalone card at quote depth three, outside the two-column grids. The line containing only `>` is intentional: it closes the deeper card nesting while keeping both sections inside the outer Session Overview. Do not replace it with an unquoted blank line. The example's Conditions text is illustrative; retain the actual session's entries. Session 0 may omit Detailed scene overview altogether; do not add it merely to match this example.

**If adjacent cards merge inside the grid:** the separator between cards uses three quote markers, not one. For example:

```markdown
> > > > [!todo|cyan no-title no-icon]
> > > > ### Party
> > > > -
> > >
> > > > [!todo|brown no-title no-icon]
> > > > ### Locations
> > > > -
```

Do not use a horizontal rule (`---`) as a substitute for the nested separator. Preserve the current template's actual nesting when repairing other card boundaries.

**Verify:** Return to Reading view (and check Live Preview if used). Confirm the cards are distinct, Conditions remains in Session details, and Detailed scene overview is inside the outer overview but separate from Session details and collapsed by default. Reload the affected note if its display has not refreshed. If the repair works, no plugin, CSS, metadata or script changes are necessary. If the fault occurs in every newly created journal, compare the regular Session Journal template with a known-good copy before changing it; do not replace historical journals wholesale.

When recovering historical notes, never renumber an entire campaign simply to make a display counter match an expected number. Establish chronology using evidence first, then review any affected links and properties. See [[z_Documentation/07 - Session Journals and Character References|Session Journals and Character References]].

## 10. Maps and markers

### A map is blank, incorrect or not updating

A map requires the image asset, a valid `leaflet` block, the correct saved configuration and the Leaflet plugin. Map Setup fields edit properties through Meta Bind. **Apply Map Settings** uses QuickAdd and `applyMapSettings.js` to write the resulting configuration into the map block. Editing a property alone does not guarantee that the rendered map changes.

| Symptom | Checks |
| --- | --- |
| Raw `leaflet` block | Check plugin activation, fences and view mode. |
| Placeholder image persists | Choose a valid image in `mapImage`, let the property save, then run Apply Map Settings with the actual Map active. Inspect the resulting block's image setting. |
| Apply Map Settings fails | Confirm the note has a `leaflet` block. Check the exact error, numeric dimensions and scale, viewport height, zoom increment and min/default/max zoom consistency. |
| Map stretched or incorrectly centered | Use the original image's pixel dimensions, not the displayed size. Check generated bounds and center, then viewport and zoom. |
| Distance measurements wrong | Verify the known real distance, measured pixel length on the actual image, units, and whether the file was resized. The configured units-per-pixel ratio is distance divided by pixels. Reapply settings after correction. |
| Map missing from dashboard | Reload, restart if necessary, check type, world folder and supported campaign association. |

### Missing, duplicated or misplaced markers

First identify the source of the pin: note-based discovery, marker declared in the map block, or manually placed Leaflet marker. Do not delete a pin until its source is understood.

- **No pin for a linked Place:** The geographic parent and map association are not coordinates. Supply valid numeric coordinates on the Place and use the appropriate discovery mode, or place a manual linked marker. Inspect category filters and zoom.
- **Pins from unrelated regions:** Assigned Places discovery uses incoming links, not exclusively the `map` property. All World Places can discover positions intended for other map images. Check discovery mode and coordinate scope.
- **Two pins for the same Place:** A note-based marker and a manual marker may coexist. Identify and remove only the unwanted representation from its originating data.
- **Pin cannot be dragged:** It may be controlled by note metadata or the block rather than Leaflet's manual marker editor. Update the appropriate source.
- **Manual pins disappear after an update or copy:** Check Leaflet's saved plugin data and the map's ID. Do not generate a fresh ID as a first fix; the ID associates stored state with the map.
- **Pin opens the wrong record:** Verify the marker target and disambiguate duplicate filenames using a full path.

Older maps may lack Map Setup. Preserve their working blocks, scale, coordinates, and IDs rather than replacing them wholesale with a template. See [[z_Documentation/08 - Maps, Images, and Assets|Maps, Images, and Assets]] for the marker and calibration walkthrough.

## 11. Images, banners and formatting

| Symptom | Checks |
| --- | --- |
| Broken image or portrait | Verify that the actual asset exists and the path and extension match. Check the property appropriate to the record type (`portrait`, `image`, `mapImage`, or `banner`). A template placeholder is not an actual asset. |
| Embed opens the wrong image | Use a full vault-relative path when filenames collide. |
| Image too large or sizing flag ineffective | Test Reading view and ordinary numeric embed width. The custom flags depend on the `S - Images Adjustments` CSS snippet. |
| New journal, quest or mystery has no custom banner | Check the campaign's actual `banner` path and whether it is the exact default image (intentionally not inherited). Check that the note type uses the inheritance helper. |
| Older journals retain an earlier banner | Expected: inheritance occurs at creation, not as a live update of all previous notes. |
| Hero frame or banner looks different in Live Preview | Compare Reading view first, then theme and the relevant hero/banner snippets and settings. An editor-specific layout issue need not indicate missing assets. |
| Tables have an extra column | Escape the pipe in an aliased wikilink within a Markdown table (e.g. `[[Some Note\|Display Name]]`). |
| Callout cards merge, or a collapsible section swallows the next section | Check blockquote prefixes, nested blank lines, and indentation. Compare with the current Session Journal template. Do not insert a horizontal rule inside a nested card grid as an improvised separator. |
| Layout different after moving computers | Check selected theme, Style Settings, enabled snippets, width and view mode. Basic Markdown content should remain accessible. |

For nested dashboard callouts, see [[#Session Overview escapes the infobox or cards merge|the exact Session Journal separator repair]]. Compare the original source rather than copying the rendered text. A separator between nested todo cards must maintain the enclosing quote depth (`> > >` in the current journal grid). Do not replace all callouts or modify the underlying metadata merely to repair layout. A single visual defect is not a reason to turn off all presentation plugins.

The supplied appearance configuration lists `session-hero` as enabled although its CSS file is absent from the Development snapshot. This is a source observation, not proof of a current rendering fault. Check whether a specific missing style actually depends on that file before restoring or creating anything. See [[z_Documentation/08 - Maps, Images, and Assets|Maps, Images, and Assets]] and [[z_Documentation/90 - Reference/Plugin Reference|Plugin Reference]].

## 12. DM Screen and gameplay references

The DM Screen and spell list tables are static Markdown. They are not automatically regenerated from all reference notes. A new spell may need both its article and a manual list entry. The Screen's older Session Reference wording refers to an earlier design; the current personal quick-reference workflow uses Character References.

| Symptom | Checks |
| --- | --- |
| Rules article cannot be found | Search names, aliases, categories and editions. Check whether a reusable article exists before adding a duplicate. |
| A new spell is absent from a list | Update the relevant static table after verifying the article and edition. |
| Spell formatting template produces unexpected fields | Check the clipboard source and generated output. The current parser accepts numbered level lines and school-first cantrip lines (e.g. `Evocation cantrip` → Level 0); verify all generated properties, especially if the source uses a different format. |
| Raw statblock code or no rendered block | Check Fantasy Statblocks activation, view mode and the opening/closing fences. |
| Lookup creature is not found | Confirm the creature name and registration in the plugin's creature library; check Bestiary folder parsing settings. A Markdown article's existence alone does not guarantee a registered definition. |
| Inline statblock reports an error | Compare syntax and fields with a known working inline example. Check indentation, numeric values, quotes and incomplete placeholders. Verify statistics against the intended source. |
| A creature variant unexpectedly changes other references | Determine whether a shared named definition was edited. Use a distinct, clearly identified variant when the underlying creature differs. |
| Initiative or dice do not update from the DM Screen | The Screen itself is a static reference; check the relevant optional gameplay plugin separately. |

Do not replace an undisclosed homebrew ability with a standard rule merely because the names match. Preserve confirmed campaign mechanics separately from reusable reference material. See [[z_Documentation/09 - DM Screen and the Wanderer's Guide|DM Screen and the Wanderer's Guide]].

## 13. File moves, backups and plugin data

A vault is more than its Markdown files. A complete recovery may also require assets, configuration, templates and plugin-specific state. Copying only the campaign folder is not a complete vault backup.

Before a large edit, move, migration or plugin update, make a recoverable copy of the relevant data. Close Obsidian before file-level replacement where practical; let any sync finish and avoid editing the same vault from multiple devices while repairing it. Check the destination after copying. If the vault opens but a feature is missing, verify whether the relevant configuration and asset directories were copied. Do not treat resetting the entire `.obsidian` directory as a harmless first step.

| Data | Why it matters |
| --- | --- |
| Campaign and World Markdown | Historical records, metadata, links and manual changes |
| `z_Assets` and other linked images | Portraits, maps, banners, attachments |
| Calendarium plugin data | Campaign calendars, dates and events |
| Leaflet plugin data and map IDs | Manually placed markers and their association with maps |
| Fantasy Statblocks plugin data | Custom creature definitions and layouts |
| Initiative Tracker plugin data | Party or encounter state where used |
| QuickAdd and Templater configuration | Macros, command identifiers, template and script paths |
| Theme, CSS, and Style Settings | Visual presentation; can differ across installations |

When restoring from a backup, recover the smallest affected set of files and compare with the current copy. Preserve work added after the backup was taken. If duplicate or conflicting versions exist, inspect them side by side; a newer modification timestamp does not prove the content is correct. Avoid wholesale replacement of another campaign's plugin data or copying test calendars into an active vault. The [[z_Documentation/90 - Reference/Plugin Reference|Plugin Reference]] identifies important configuration dependencies.

## 14. Optional assisted workflows

This section applies only to the optional workflows in Chapters 14–17. The core vault does not require these methods.

| Symptom | Recovery |
| --- | --- |
| Assistant cannot read an archive or transcript | Confirm which exact files it could access. Supply the missing material or smaller relevant excerpts. Do not accept a claimed source review without actual access. |
| Speaker or name misidentified in a transcript | Use supplementary notes, time references and player/DM clarification. Do not turn an uncertain speaker label into a fact. |
| Historical recording assigned to the wrong session | Stop the affected reconstruction, correct the evidence crosswalk and review downstream chronology and records before continuing. |
| Proposed journal omits important events or invents details | Return to the original sources and revise the journal before approving it. Agree on depth and conventions with the assistant. |
| Unapproved worldbuilding included in a patch | Do not import it blindly. Separate proposed from approved changes; request a targeted replacement and file manifest. |
| New record exists but the journal still has provisional text | Perform journal reconciliation after worldbuilding. Replace approved provisional names with valid links and reconcile cards and NEW markers without silently rewriting the approved narrative. |
| Import would overwrite newer manual edits | Compare the patch against the current vault. Supply the fresh baseline and reconcile changes before applying replacements. |
| Assistant claims the entire vault is verified | Ask for the actual checked scope, methods, results and limitations. A static audit cannot establish live Obsidian rendering. |

If an imported patch is wrong, preserve the current state and use the pre-import backup or a targeted comparison to undo only the incorrect changes. Review the resulting notes, not just the proposed output. See [[z_Documentation/14 - Working with AI|Working with AI]], [[z_Documentation/15 - From Recording to Chronicle - Ongoing Session Processing|Ongoing Session Processing]], [[z_Documentation/16 - Historical Reconstruction|Historical Reconstruction]], and [[z_Documentation/17 - The AI Collaboration Guide|The AI Collaboration Guide]].

## 15. Escalating a problem and confirming a repair

If the symptom persists, a small, precise reproduction is more useful than a wholesale copy of the vault. Record the affected note type and path, active campaign, actual and expected behavior, exact error message, and what you already attempted. For a plugin-related issue, identify the installed version and relevant settings (without sharing private information). If necessary, inspect Obsidian's developer console and copy the relevant error rather than a large collection of unrelated logs. Do not execute commands supplied by unknown sources in the console.

> [!example]- Problem report template
> **Feature:**  
> **Affected note / campaign:**  
> **Expected behavior:**  
> **Observed behavior and exact error:**  
> **Can it be reproduced in another note or campaign?**  
> **Checks already performed:**  
> **Recent changes / plugin versions:**  
> **Relevant source excerpt or screenshot:**  
> **Data that must be preserved:**

When sharing files for help, include only the necessary relevant context and remove sensitive information. An example from a practice campaign may be enough to reproduce a framework issue without exposing actual campaign content.

### Worked diagnosis: a missing guild member

Suppose Mira Vale is present in Briarford's full People Viewer but absent from the Lantern Guild's membership table. Reload the Guild note; if still absent, restart Obsidian. Confirm that other members render and that the NPC's note belongs to the correct world. The issue is unlikely to be that Mira's file is missing, since the People Viewer can find it. Inspect her `affiliations` entry and its `organization` link. If it is plain prose, a dangling link or the wrong similarly named Guild, correct the supported structured entry using the actual established membership. Reload the Guild and verify the row. There is no reason to replace the campaign macro or turn every person into a guild member to solve this one problem.

### Confirm a repair

- [ ] The original symptom is resolved in the intended note and view.
- [ ] The underlying record still contains the correct historical facts and metadata.
- [ ] Related tables, links or records that depend on the changed field still work.
- [ ] No duplicate or partial note remains from an earlier failed attempt.
- [ ] Existing calendars, markers, assets and unrelated records remain intact where relevant.
- [ ] Any temporary test notes or calendars are removed only after confirming they are disposable.

If a framework change is necessary, test an existing record and a newly created practice record. Templates affect future creation; existing notes retain their saved content unless deliberately updated. Report what was actually tested rather than assuming success from a single display.

## 16. Known limitations and source scope

Some apparently faulty behavior is a documented limitation of v2. The following are not instructions to introduce new features during troubleshooting.

| Observation | Current supported approach |
| --- | --- |
| Quest Board creation button depends on campaign-root context | Create from the Campaign Dashboard until the nested control is separately verified or corrected. |
| Existing notes may predate dashboard, People Viewer, class/subclass or status improvements | Compare with the current template; update specific existing notes intentionally, preserving content. |
| Automatic calendar creation uses a version-sensitive internal plugin method | Keep manual Calendarium setup available as recovery. |
| Place template does not initialize marker coordinates | Add coordinates only where needed and known, or use manual markers. |
| Character Reference, journal cards and static reference tables are manually maintained | Update their content; do not expect automatic propagation. |
| Legacy mapping or missing enabled CSS file appears in supplied configuration | Investigate only when relevant to the symptom. Do not change unrelated settings just to normalize snapshots. |

**Source basis:** `Development 12.zip`, selected configuration comparisons from `Production Batch 12.zip` and `Migration Batch 12.zip`, the subsequent Party Class/Subclass Framework update, the Stage 4 documentation snapshot with its milestone update, and the Metadata and Plugin Reference releases. Selected source helpers inspected include `prepareNewCampaign.js`, `getThisGameNum.js`, `getThisQuestNum.js`, `reloadView.js`, and the normal Session Journal template. The guide consolidates the documented troubleshooting procedures; it does not assert that each listed failure was reproduced live. Current local configuration may differ, and plugin updates can change behavior. Live testing and comprehensive validation remain part of the handbook's final review.

**Related:** [[z_Documentation/90 - Reference/Metadata Reference|Metadata Reference]] · [[z_Documentation/90 - Reference/Plugin Reference|Plugin Reference]] · [[z_Documentation/90 - Reference/Feature Catalog|Feature Catalog]]  
**Return:** [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]

[[#Troubleshooting Reference|Back to top]]

### Legacy map and ambiguous artwork safeguards

If Apply Map Settings reports missing configuration, leave the existing Leaflet geometry, ID and marker data alone until explicit settings have been verified. For same-name attachments, qualify the exact intended path rather than choosing an unrelated image. Do not infer missing artwork or recreate it from a filename.
