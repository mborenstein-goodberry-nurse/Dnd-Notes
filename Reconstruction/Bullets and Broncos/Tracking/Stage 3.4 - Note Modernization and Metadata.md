# Stage 3.4 – Note Modernization and Metadata

Baseline: `Bnb Stage 3 Initial.zip` plus Stages 3.1–3.3 overlays. Static migration only; not a live vault. Related: [[Reconstruction Status Tracker]] · [[Reconstruction Ledger]].

## Changes

- Seven legacy historical dashboards and the blank Session 0 setup note converted to the current v2 templates. Session 97 already used v2; only its banner metadata changed. All nine original log bodies and image embeds retained verbatim (apart from added section headings and trailing separators); no historical summaries, attendance, gains or mysteries invented. Empty legacy dashboard filler removed. Prior recorded journal links retained and labeled as recorded-journal navigation where migrated, not proof of consecutive play.
- All nine journals and two substantive quests inherit the Stage 3.3 banner using existing properties. Seven zero-valued journal calendar placeholders and two zero-valued quest placeholders removed; `gameDate: Not set` explicitly records missing dates. Both recorded 1895 journal mappings preserved unchanged pending Stage 3.6. Quests' `fc-calendar` corrected to the campaign name. No actual calendar configuration changed.
- Quest Board rebuilt from v2 template. Setup Quest remains Active and reserved #0; updated checklist, homepage review checked. Learn Blacksmith's Tools stays #1; Upgrade Ankheg becomes #2. Both keep existing Active status, priority, summaries, tasks and rewards. Legacy literal `Placeholder` overview and generic task filler only retained where it was a task. Quest giver/related-entity fields left empty pending reconstruction. Raggedy Anne link intentionally unresolved until her note is created.
- Nine starter PC notes created under The Party; Austin’s identity and half-elf race linked in Character Reference. Other metadata deliberately incomplete. Valerie's original/returned identity grouped provisionally, with transformation recorded from Austin's notes; split only if later evidence warrants. Austin Active based on established current PC; all other statuses Unknown until reconciled. No unsupported reciprocal relationships created. Character Reference file name retained for now to avoid breaking the homepage link; rename in Obsidian later if desired.
- Eight verified legacy placeholder/template files copied to `Reconstruction/Bullets and Broncos/Legacy Placeholder Archive/` with `.md.txt` extension so Dataview cannot treat them as live notes. Import alone cannot delete files. Follow the removal checklist below after comparing local files with the archived baseline. The local New Session template is obsolete; shared v2 Session Journal template remains unchanged.
- No original source archives, PDFs, rule notes, maps, shared templates or scripts modified. Ambiguous images and calendar runtime checks remain deferred to Stage 3.6. Banner alternatives based on Splinterwood or the Rusty Spigot are deferred until after historical migration, not canonized.

## Manual removal checklist (after import)

Delete only these verified empty/obsolete files if unchanged since the baseline. If any local edits exist, preserve them before removal. Empty legacy folders can then be removed if actually empty; keep Maps for Stage 3.6.

- [ ] `Campaigns/Bullets and Broncos/Da Party/My Character.md`
- [ ] `Campaigns/Bullets and Broncos/Da Party/Party Member 1.md`
- [ ] `Campaigns/Bullets and Broncos/Da Party/Party Member 2.md`
- [ ] `Campaigns/Bullets and Broncos/Da Party/Party Member 3.md`
- [ ] `Campaigns/Bullets and Broncos/People/Backstory Person.md`
- [ ] `Campaigns/Bullets and Broncos/Places/Hometown.md`
- [ ] `Campaigns/Bullets and Broncos/Other/Significant Item.md`
- [ ] `Campaigns/Bullets and Broncos/Session Journal/New Session.md`

## Verification

- Valid YAML for all rendered modified/new notes; historical journal numbering and known dates preserved.
- Static check of raw journal bodies, quest task/reward text, and JavaScript syntax performed by package build.
- Historical wikilinks not globally resolved; unresolved references are expected and tracked. Live Obsidian render, banner position, actual Calendarium and macros remain pending.
