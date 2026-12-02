# Chapter 9 — DM Screen and the Wanderer's Guide

**Category:** Core functionality, with recommended recordkeeping practices  
**Audience:** Players, game masters and archivists using the shared gameplay reference library  
**Verification:** Prior authoring review against the v2 framework; final live walkthrough and current-framework confirmation remain pending.

> [!abstract] In this chapter
> Find rules quickly during play, navigate the shared reference library, link spells and character abilities, use the Bestiary and its statblocks, and extend the library without confusing general game mechanics with the history of your world.
>
> **Before beginning:** [[z_Documentation/05 - People, Places, and Organizations|People, Places, and Organizations]] and [[z_Documentation/07 - Session Journals and Character References|Session Journals and Character References]].

The adventurer who has forgotten how grappling works need not consult every chronicle ever written about grappling. Fortunately, the archivists have arranged the rules in a separate wing.

> [!abstract]- Table of Contents
> - [[#1. Choose the right reference]]
> - [[#2. Using the DM Screen]]
> - [[#3. The Wanderer's Guide to the Multiverse]]
> - [[#4. Spells and spellcasting]]
> - [[#5. Character options and other rules]]
> - [[#6. The Bestiary]]
> - [[#7. Extend the reference library]]
> - [[#8. Practical walkthrough — a reference at the table in Briarford]]
> - [[#9. Maintaining and troubleshooting references]]
> - [[#A short practice checklist]]

## 1. Choose the right reference

The vault includes two shared resources: the **DM Screen**, a concise quick-reference sheet, and **The Wanderer's Guide to the Multiverse**, a library of individual rules and mechanics notes. Both are independent of your campaign. Despite its name, the DM Screen is designed to be useful to players as well as the Dungeon Master.

| Record | Purpose | Example question |
|---|---|---|
| [[DM Screen/DM Screen|DM Screen]] | Quick reminders of frequently used rules | What can I do on my turn? |
| The Wanderer's Guide to the Multiverse | Detailed descriptions of rules, abilities, spells, creatures, and equipment | What does this particular spell do? |
| Character Reference | Selected abilities, reminders, and personal concerns for your character | Which reaction should I remember? |
| Character sheet | Your actual abilities, current statistics, preparation, and resources | Do I have a spell slot remaining? |
| Party Member or NPC note | Identity, relationships, and established campaign history | Who is this person, and what do we know about them? |
| Session Journal | The record of what occurred during a session | When did the creature attack, and what happened? |
| Quest or Mystery | Objectives and unanswered questions | Why did the creature attack the town? |

A link between these records is often more useful than copying an entire rules description into each of them. The rules note describes the mechanic; the campaign note explains its relevance to this particular adventure.

> [!important] Rules and rulings
> The supplied DM Screen follows the 2014 D&D 5e conventions used by the Guide. The library is not a complete or automatically updated rules database. Check the edition, source, errata, and your table's rulings before relying on an entry. Your DM's interpretation takes precedence for your campaign. A campaign using different rules can still use the vault's organizational features; its gameplay references may need adaptation.

↑ [[#Chapter 9 — DM Screen and the Wanderer's Guide|Back to top]]

## 2. Using the DM Screen

### Open and keep it nearby

1. Open the Quick Switcher with `Ctrl + O` (on macOS, normally `Cmd + O`), search for **DM Screen**, and select the note in the `DM Screen` folder. You can also open it from your Character Reference's Universal DM Screen link.
2. Switch to Reading view for an uncluttered reference, or use Live Preview if preferred.
3. Open your campaign or Character Reference in another tab. The pin command (`Ctrl + Shift + P` in the supplied Windows-oriented configuration) can keep a reference tab from being replaced by ordinary navigation.
4. Select the appropriate section in the Quick Access table. Use the **Back to Quick Access** links to return to the top of the screen.
5. Follow the linked rule if the quick reminder is not sufficient. Return to the screen with Obsidian's back navigation or select its tab again.

The supplied configuration explicitly binds `Ctrl + Tab` and `Ctrl + Shift + Tab` to the next and previous tab. The screen also advertises `Alt + 1 / 2 / 3` for tab switching, but these are not explicitly assigned in the supplied custom hotkey file. Check **Settings → Hotkeys** for the actual shortcuts on your installation rather than assuming that every printed shortcut is available. The command palette and tab bar provide alternatives.

A useful arrangement during play is to keep your campaign or current journal, your personal Character Reference, and the DM Screen open in separate tabs. Choose whichever layout suits your available screen space. There is only one universal DM Screen; campaign creation does not need to generate another copy.

### Quick Access sections

| Section | What you will find | When to use it |
|---|---|---|
| Combat | Turn structure, movement, actions, bonus actions, reactions, opportunity attacks, surprise, and links to specific combat rules | Planning a turn or checking an action |
| Core Rules | Difficulty classes, ability checks, advantage/disadvantage, passive checks, cover, and positioning | Resolving a check or adjudicating an attack |
| Exploration | Movement through difficult terrain, climbing, swimming, crawling, jumping, falling, travel pace, and visibility | Navigating the environment |
| Spellcasting | Concentration, bonus-action spells, components, saves, attacks, ritual casting, and spell slots | Checking the general rules before using a spell |
| Recovery | Death saves, stabilization, rests, and temporary hit points | Resolving injury and recovery |
| Conditions · Abilities · Skills | Direct links to the condition, ability, and skill reference notes | Looking up the effect of a condition or what a skill represents |
| Reference Library | A reminder to use the Quick Switcher to find specific entries | Looking for a spell, class, creature, or other individual note |
| Campaign Index | Return to the vault landing page | Switching campaigns or returning to the main workspace |

The Quick Access links jump to headings within the same note. The links in the tables generally open separate notes or headings in the Guide. Hover previews, where enabled, can be helpful for a brief lookup without leaving the current note. A full rule may include qualifications or exceptions that the screen's short reminder omits.

### The screen is a static reference

The tables and links are ordinary Markdown, not Dataview queries. Adding a new rules note does not add it to the screen automatically. Nor does the screen track initiative, current hit points, spell slots, conditions on individual characters, or campaign-specific rulings.

For example, the Conditions table provides a link to the general [[The Wanderer's Guide to the Multiverse/Gameplay/Conditions/Restrained|Restrained]] rule. It does not mean any particular party member is currently restrained. Your character sheet or encounter tracker is where current combat state belongs; a lasting condition relevant to the adventure can be recorded in the Session Journal's Conditions card as described in Chapter 7.

### Customize only when useful

You may add a row to a reference table or a link to an additional rule you use frequently. Keep the screen concise, and maintain detailed explanations in the individual reference notes. A custom rule specific to one campaign is better linked from that campaign's own notes than silently substituted into the universal screen.

To add a row, switch to an editing view and follow the existing table's Markdown format. When a link uses a display alias inside a Markdown table, escape the pipe so that it does not create an extra column:

```markdown
| [[The Wanderer's Guide to the Multiverse/Dictionary/Reaction\|Reaction]] | Short reminder here |
```

Check Reading view afterward. The **Quick Access** and **Back to Quick Access** links depend on the existing headings; if you rename a heading, check its navigation links too.

↑ [[#Chapter 9 — DM Screen and the Wanderer's Guide|Back to top]]

## 3. The Wanderer's Guide to the Multiverse

The Guide is a vault folder containing reusable D&D references. It is not an account of the party's adventures, and it is not created anew for every world. Most references are Markdown notes which can be opened, linked, or searched like any other note in Obsidian.

### What is in the library?

| Folder | Contents and useful entry points |
|---|---|
| `Gameplay` | Combat, adventuring, advantage/disadvantage, initiative, and subfolders for conditions, abilities, and skills. Start with [[The Wanderer's Guide to the Multiverse/Gameplay/Combat|Combat]] for more detailed combat rules. |
| `Dictionary` | Short explanations of common mechanical terms such as actions, reactions, concentration, movement, and rests. |
| `Characterizations` | Character development topics including backgrounds, multiclassing, hit points, hit dice, and proficiency bonus. |
| `Backgrounds` | Individual character backgrounds. |
| `Races` | Individual ancestry/race descriptions and related options. The folder and properties use the existing vault terminology. |
| `Classes` | Class and subclass notes, organized in class folders. Start with [[The Wanderer's Guide to the Multiverse/Classes/Classes|Classes]]. |
| `Feats` | Individual feats, their descriptions, and any listed prerequisites. |
| `Spells` | Individual spell descriptions and the `Lists` subfolder for spell indexes and spellcasting rules. |
| `Equipment` | Armor, tools, weapons, gear, coinage, and related equipment references. |
| `Items` | Reference notes for equipment packs, weapon categories, ammunition, and trinkets. |
| `Treasure` | Individual magic item descriptions and other treasure references. |
| `Bestiary` | Creature references and statblock notes; includes a Custom Creatures subfolder. |
| `Languages` | Individual language references. |
| `Planes` | General D&D cosmology and planes. |
| `Gamemastering` | Reference material for traps, poisons, diseases, objects, madness, pantheons, and planes. |

Not every creature, subclass, feat, spell, or optional rule has its own note. Some entries are much more detailed than others. A missing article does not prevent you from using the rest of the vault.

### Three ways to find information

**Find a known note.** Use the Quick Switcher when you know the name of a spell, class, or rule. It searches note names and aliases. Select the result from the appropriate Guide folder.

**Browse a category.** Use the file explorer to open a particular library folder, or start from an index such as the class list or spell lists. This is useful when comparing options rather than looking for a single known term.

**Search within notes.** Use Obsidian's global search when you know a phrase but not the note's name. A path filter can keep the results in the reference library:

```text
path:"The Wanderer's Guide to the Multiverse" concentration
```

The search can also be restricted to a particular subfolder. Use the search pane's results to open the original articles.

### Duplicate names and link aliases

Some ordinary game terms have multiple meanings and notes. The supplied Guide contains, for example, a spell and a dictionary entry both named **Light**, and separate references named **Initiative**. There are also similarly named references for races and creatures.

In those situations, link to the full vault-relative path and give the link a short display name:

```markdown
[[The Wanderer's Guide to the Multiverse/Spells/Light|Light]]
[[The Wanderer's Guide to the Multiverse/Dictionary/Light|light weapon property]]
[[The Wanderer's Guide to the Multiverse/Bestiary/Kobold|kobold creature]]
```

The text before the pipe identifies the note; the text after it controls what the reader sees. Obsidian's link suggestions help select the intended path. Do not add `.md` to these examples. Follow the link after creating it to confirm that it opens the intended reference rather than another similarly named note.

A reference note may also define `aliases` in Properties. An alias provides another searchable name for the same note; it does not create a separate reference. Avoid creating duplicates just because the term you searched for uses different capitalization or an alternative name.

↑ [[#Chapter 9 — DM Screen and the Wanderer's Guide|Back to top]]

## 4. Spells and spellcasting

### General rules versus an individual spell

The DM Screen's Spellcasting section is a starting point for broad questions. For a fuller explanation, open [[The Wanderer's Guide to the Multiverse/Spells/Lists/Spellcasting|Spellcasting]]. When the question concerns a particular spell, open that spell's own article.

A typical individual spell note contains its name, source when provided, level and school, casting time, range, components, duration, effect, any higher-level effects, and links to spell lists. Some notes also link important terms in their descriptions back to the library.

For a brief example, open [[The Wanderer's Guide to the Multiverse/Spells/Detect Magic|Detect Magic]]. It identifies a first-level divination spell, includes ritual and concentration information in the body, and lists the spell's requirements and effects. Compare that with the general concentration reminder in the DM Screen: the two notes answer different questions.

### Spell lists

The `Spells/Lists` folder includes:

- [[The Wanderer's Guide to the Multiverse/Spells/Lists/All Spells|All Spells]], a broad index organized by spell level.
- Class lists, such as [[The Wanderer's Guide to the Multiverse/Spells/Lists/Cleric Spells|Cleric Spells]], [[The Wanderer's Guide to the Multiverse/Spells/Lists/Paladin Spells|Paladin Spells]], and [[The Wanderer's Guide to the Multiverse/Spells/Lists/Wizard Spells|Wizard Spells]].
- Additional lists for Arcane Trickster and Eldritch Knight, and separate school lists such as [[The Wanderer's Guide to the Multiverse/Spells/Lists/Evocation|Evocation]].

These tables let you compare spells by level, school where applicable, casting time, range, duration, and components. Rituals may be marked with an `R` in the casting-time column. Select the spell link for its full description. The spell list is not a list of what your particular character has prepared, nor a guarantee that every option in the table is available under your campaign's rules.

> [!important] Spell indexes are manually maintained
> The supplied All Spells, class, subclass, and school lists are Markdown tables, not automatic queries. Creating a new Spell note or changing its `Class` property does not insert or update a row in those tables. If you extend the library, update the relevant lists yourself where appropriate.

### Spell properties

The reference notes use capitalized property names for spell classification. They are distinct from the lower-case `class` and `subclass` properties used by Party Member notes.

| Property | Meaning and expected format |
|---|---|
| `type` | The record category, `Spell`. |
| `Level` | Numeric spell level; `0` for a cantrip. Not the character level. |
| `School` | Name of the school, such as `Divination`. |
| `Class` | List of class names associated with the spell. Existing entries generally use plain text. |
| `Subclass` | List of additional subclass associations, when known; existing entries can include labels such as `Cleric (Life)`. |
| `Ritual` | Boolean true or false indicating whether the spell can be cast as a ritual. |
| `Concentration` | Boolean true or false indicating whether the spell requires concentration. |
| `aliases` | Optional alternate names. Use a list when supplying more than one. |

These fields classify a general rules note; they are not a character's spell preparation data and do not track whether a spell was cast in a session. Casting time, range, components, and duration are typically written in the article body, not as separate required YAML properties. Both Boolean properties should be present in every spell note. Verify the spell description before setting either value.

For example, the following is an illustrative normalized set of properties for the existing Detect Magic reference. Both Boolean fields are populated in the current reference library. It is not a replacement for the actual article or its complete class lists.

```yaml
---
type: Spell
Level: 1
School: Divination
Class:
  - Cleric
  - Wizard
Subclass: []
Ritual: true
Concentration: true
aliases: []
---
```

Only two example class entries are shown to demonstrate the list format. Preserve the full verified class and subclass associations when editing an existing article.

### Use spell links during play

In a Character Reference, link to the spells that are useful to your character. Add a short reminder of range, action type, concentration, or an important limitation. The full description stays in the library. Your character sheet remains authoritative about what you can actually cast and the resources you have left.

In a Session Journal, link a spell where it matters to an event, such as identifying a magical effect or overcoming a hazard. Record the observed result rather than copying the complete spell description. Do not assign an exact spell name merely because an effect resembles it; if the spell was not identified, record the observed effect and retain that uncertainty.

↑ [[#Chapter 9 — DM Screen and the Wanderer's Guide|Back to top]]

## 5. Character options and other rules

### Classes, subclasses, races, and feats

Open a class from the Classes index or search for the class or subclass directly. The class folders contain the main class article and individual subclass articles. Use them together: a subclass note is not a complete replacement for its parent class.

The rules library can be connected to your Party Member note through the separate properties explained in Chapter 5. For example:

```yaml
class: "[[The Wanderer's Guide to the Multiverse/Classes/Cleric/Cleric|Cleric]]"
subclass: "[[The Wanderer's Guide to the Multiverse/Classes/Cleric/Life Domain|Life Domain]]"
```

The updated Party Member and Campaign templates can present these two values together as **Cleric (Life Domain)** while allowing them to be edited separately. Older notes need the updated display implementation to use this convention. For multiclass characters, keep the class and subclass lists aligned and use the unknown-value conventions in Chapter 5 rather than guessing a subclass.

A Character Reference may link directly to an individual feature using a note's heading. For example, open the relevant class article, inspect its headings or Outline, then use Obsidian's heading-link suggestions to select a feature. If there is no standalone feature note, a heading link is often sufficient. A link to a class does not mean a character has every feature in its article; check level, subclass, and the actual sheet.

For race or ancestry options, use the appropriate note from `Races`, rather than a creature statblock with the same name. For feats and backgrounds, use their individual articles when available. These references explain available mechanics; the campaign record explains the character who actually has them.

Individual feat notes use `type: Feat` and `subtype: Normal` or `subtype: Racial`. Use `Racial` for ancestry-based feat options (including the racial feat collection), and `Normal` for other feats. Record the publication source and any prerequisites in the body, linking the appropriate race or rules reference when useful. The [[z_Templates/2. Mechanics Guide/Abilities/Feat|Feat template]] provides the standard structure; change the subtype when creating a racial feat.

### Equipment, treasure, and individual items

The Guide contains both ordinary equipment and magic item references. For example, [[The Wanderer's Guide to the Multiverse/Treasure/Potion of Healing|Potion of Healing]] describes the general item and its variants. A particular potion the party purchases or receives belongs in the campaign's records or inventory, with a link to that reusable description if helpful.

| Information | Recommended home |
|---|---|
| General properties of a magic item | Treasure reference |
| General equipment cost, category, or use | Equipment or Items reference |
| A unique named artifact and its history | Campaign-specific note (or world record if shared) |
| Acquisition, expenditure, or transfer during play | Session Journal and relevant inventory |
| Current quantity, attunement, or charges | Character sheet or inventory maintained by the players |

For a unique item, the supplied story-world `Item.md` template can be applied to a new note in an appropriate campaign context using Templater. It includes `type: Item`, `date`, `campaign`, `world`, and `tags`. Its body contains two Meta Bind selectors which write `subtype` and `rarity`, followed by Features/Abilities and Notes. The `subtype` choices are Armor, Potion, Ring, Rod, Scroll, Staff, Wand, Weapon, and Wondrous Item. The rarity choices are Common, Uncommon, Rare, Very Rare, Legendary, and Artifact. A separate campaign item macro is not exposed in the current eight-button Campaign Dashboard; a normal note can also hold this information.

If an item's true abilities or rarity have not been established, leave the uncertain information blank or record what the party actually knows. Do not overwrite the standard Guide article to make it match a unique campaign artifact. The general item and the campaign version can coexist, using full-path links if their names overlap.

### Magic item reference properties

Individual Treasure notes use four properties, independent of any campaign inventory:

| Property | Meaning |
|---|---|
| `type` | `Magic Item` |
| `subtype` | Armor, Potion, Ring, Rod, Scroll, Staff, Wand, Weapon, or Wondrous Item |
| `rarity` | List of all applicable rarity values, even when only one applies (Common, Uncommon, Rare, Very Rare, Legendary, Artifact, or other source-defined values) |
| `attunement` | Boolean true or false indicating whether the item requires attunement; not whether someone is currently attuned |

For example, the Bag of Holding has these properties:

```yaml
---
type: Magic Item
subtype: Wondrous Item
rarity:
  - Uncommon
attunement: false
---
```

Use the [[z_Templates/2. Mechanics Guide/Equipment/Magic Item|Magic Item template]] for a new reusable Treasure entry. Complete the four properties from the verified rules source, then write the italicized item classification and attunement requirements, the description and mechanics, and an italicized source label at the bottom. Bold important mechanical values and link meaningful references to spells, conditions, creatures, and other rules, without duplicating the item’s wording. Preserve variant-specific requirements in the body. Source attribution belongs in the note body, not a fifth metadata property. General Treasure articles are not individual items and do not need this schema.

### Rules that vary by campaign

A reference to a plane or deity in the Guide does not establish that it exists in your setting. The same applies to a creature's typical behavior, a class's flavor, and an item description. Worldbuilding records should reflect your DM's world. When a rule is modified at your table, document the confirmed modification with its scope and link the general rule for comparison. For rules that differ between editions, label the version clearly. Do not treat a discrepancy between your game and a reference as proof that the campaign notes are wrong.

↑ [[#Chapter 9 — DM Screen and the Wanderer's Guide|Back to top]]

## 6. The Bestiary

The Bestiary holds reusable creature descriptions and statblocks. A creature reference can describe a species, an opponent archetype, or a particular published creature variant without recording every appearance of that creature in your adventures.

For example, the Bestiary's [[The Wanderer's Guide to the Multiverse/Bestiary/Bandit|Bandit]] note describes a general opponent archetype. A particular named bandit with an allegiance, home, and history belongs in an NPC note. The Session Journal records the encounter. Campaign records may link to the shared reference without duplicating statistics. Keep campaign-specific links and encounter histories out of the shared creature note.

### Scope and layout

The core vault includes creature notes that support existing Guide references, such as spells, class features, magic items, and rules examples. It is not intended to duplicate the entire Fantasy Statblocks library. Individual campaign vaults may add reusable creature references as needed, while keeping encounter histories in campaign records.

Use the creature title and optional artwork, followed by concise prose on appearance, behavior, and notable abilities, then the statblock and an italic source/context blockquote. Add relevant rules links where useful.

### How statblocks work

The supplied vault uses **Fantasy Statblocks** (`obsidian-5e-statblocks`) to render creature statistics from fenced `statblock` code blocks. This is different from an ordinary Markdown table. The Development snapshot uses Fantasy Statblocks 4.10.3, has its built-in SRD creature data enabled, and has automatic parsing enabled for `The Wanderer's Guide to the Multiverse/Bestiary`.

There are two main patterns in the existing Bestiary:

| Pattern | How it works | When to use |
|---|---|---|
| Creature lookup | A short block refers to a creature by its registered name. | A suitable entry already exists in the plugin's creature library. |
| Inline statblock | The note contains the actual structured statistics, actions, and traits. | A missing creature, a custom variant, or a record that needs its own explicit statistics. |

Some notes also use `extends` to build on a registered creature. This is useful only when the base creature exists and is the intended version. The simple two patterns are enough for most additions.

### A lookup statblock

The existing Air Elemental and Bandit notes use this approach. The following is a minimal example based on the Bandit reference:

````markdown
```statblock
creature: Bandit
dice: false
```
````

In Reading view, Fantasy Statblocks attempts to resolve the name `Bandit` from its available creature data and render the corresponding statblock. `dice: false` is the per-block setting used in the existing examples. It is not a creature attribute. The note may also contain ordinary Markdown description or an image before the block.

The note's filename and the lookup name do not have to be identical, but matching them is convenient for ordinary references. A Bestiary note named after a creature does not automatically prove that the plugin knows the creature. Verify the rendered statistics and the appropriate rules version.

### An inline statblock

An inline statblock keeps the statistics in the note rather than relying only on a named lookup. The Bestiary includes examples such as Incubus and Succubus. The following fictional creature illustrates the structure; its numbers and feature are invented only to demonstrate formatting, not official rules.

````markdown
---
type: Creature
subtype: Creature
statblock: inline
tags: []
source: "Homebrew example"
---

# Lantern Wisp

A small elemental light that can extinguish its own glow.

```statblock
dice: false
name: Lantern Wisp
size: Tiny
type: Elemental
alignment: Unaligned
ac: 12
hp: 7
hit_dice: 2d4 + 2
speed: 5 ft., fly 30 ft.
stats: [4, 14, 12, 6, 10, 8]
senses: darkvision 30 ft., passive Perception 10
languages: '-'
cr: 1/4
traits:
  - name: Lantern Glow
    desc: "The wisp gives off dim light."
actions:
  - name: Flicker
    desc: "The wisp extinguishes its own glow until the end of its next turn."
source: Homebrew example
```

> *Rules source: Homebrew example (fictional formatting example only).*
````

The outer Properties and inner code block are different scopes. The note's `type: Creature` identifies the vault record, while the statblock's `type: Elemental` describes the creature's game-mechanical category. Do not change one to match the other.

| Field inside the block | Purpose |
|---|---|
| `name` | Displayed creature name; use a distinct name for a variant to avoid confusing lookups. |
| `size`, `type`, `subtype`, `alignment` | The creature's classification; fill in only where applicable. |
| `ac`, `hp`, `hit_dice`, `speed` | Defense, health, dice expression, and movement. Use the verified values and units. |
| `stats` | Six ability scores in Strength, Dexterity, Constitution, Intelligence, Wisdom, Charisma order. |
| `saves`, `skillsaves` | Optional saving throw and skill entries, represented as lists of mappings in the supplied templates. |
| `damage_vulnerabilities`, `damage_resistances`, `damage_immunities`, `condition_immunities` | Applicable defenses or weaknesses. |
| `senses`, `languages`, `cr` | Senses, languages, and challenge rating. |
| `traits`, `actions`, `bonus_actions`, `reactions`, `legendary_actions` | Lists of named features with their descriptions. Include only the categories the creature actually uses. |
| `image` | Optional portrait path or name resolving to an image in the vault. |
| `source` | Where the creature's rules came from. Label homebrew clearly. |

Indentation is significant. Keep list items nested under their corresponding field and quote descriptions that contain punctuation which could be interpreted as YAML. Remove unused placeholder fields rather than leaving words such as `Number` in a numeric field. Check the actual plugin rendering rather than treating valid YAML alone as proof of a complete statblock.

### Create a missing Bestiary entry

1. Search the Bestiary by creature name and aliases. Check that a similar note isn't already available under a different name.
2. Verify the creature's statistics from the edition and source your table uses, or obtain the confirmed homebrew information from your DM. Do not infer undisclosed statistics from an encounter.
3. Create a new Markdown note in `The Wanderer's Guide to the Multiverse/Bestiary` (or `Bestiary/Custom Creatures` for an appropriate custom entry). The current Campaign Dashboard does not provide a dedicated Bestiary-creation button.
4. Use the lookup format if the desired creature is already available in Fantasy Statblocks. Otherwise, write an inline statblock, using an existing working entry or the template as a starting point.
5. Add suitable note Properties and a source. Add an image only if you have one you are entitled to use. `z_Assets/Bestiary` is an existing shared image folder.
6. Open Reading view and verify the name, ability scores, traits, actions, and other relevant statistics against the intended source. If the note is meant to be reusable by name, check that the configured parsing recognizes it.
7. Link the reference from any relevant NPC, journal, or Character Reference. Keep encounter-specific facts in those campaign records.

Use the dedicated Mechanics Guide templates [[z_Templates/2. Mechanics Guide/Dangers/Creature|Creature]] (lookup) and [[z_Templates/2. Mechanics Guide/Dangers/Creature (Inline)|Creature (Inline)]] (inline). Both use campaign-independent Properties, a source field, a concise general description, the statblock, and an italic source/context blockquote below it. Avoid separate description, abilities, or adventurer's notes headings and duplicated statistics. Fill the source and verified statistics, remove unused placeholders, and check Reading view. The inline scaffold intentionally starts incomplete and does not assume an image exists. See the [[The Wanderer's Guide to the Multiverse/Bestiary/Custom Creatures/Custom Creature Guide|Custom Creature Guide]] for examples and optional fields. The story-world `Creatures/Creature.md` template remains appropriate for campaign-specific creature records, because it populates campaign/world context; it is not a general Bestiary template. Other older scaffolds, including `Mondster.md`, are not the recommended Bestiary workflow.

> [!note] A creature is not always an NPC
> A generic wolf encounter may need only the shared Wolf reference and a short journal entry. A recurring named wolf companion may deserve a separate world record with its own relationships and history. Both can use the same general rules reference. A unique homebrew variant can have its own explicitly labeled statblock without changing the generic Wolf reference.

### Encounter tools

Fantasy Statblocks is configured alongside Initiative Tracker and Dice Roller in this vault. Those plugins are available as additional table tools, but the DM Screen itself does not create an encounter, update initiative, roll dice, or synchronize a creature's current hit points. You may use the reference statblocks without using the encounter tools at all. Plugin-specific setup and customization belong in the technical reference; verify the actual plugin controls in your installation before relying on any automation during a game.

↑ [[#Chapter 9 — DM Screen and the Wanderer's Guide|Back to top]]

## 7. Extend the reference library

The Guide is intended to be useful as supplied, but it can grow with the campaign. Add a reference when you repeatedly need something not already available, rather than creating a duplicate for every mention in a journal.

### Make a new ordinary reference

1. Search for the note name, aliases, and relevant category to avoid duplicates.
2. Create a note in the appropriate Guide folder. Use a clear title and label a different edition or homebrew variant when needed.
3. Record the source and a useful summary or the rules text you are authorized to include. Add the properties appropriate to that note type; the library does not use one uniform schema across all categories.
4. Link relevant terms and related articles. Keep the general explanation independent of campaign outcomes.
5. Update any static indexes or DM Screen shortcuts that should list the new entry.
6. Test the note and links in Reading view. For a statblock, verify the plugin output as well.

The folder `z_Templates/2. Mechanics Guide` contains article templates for feats, spells, creatures, diseases, hazards, poisons, traps, equipment, weapons, armor, magic items, and vehicles. Some are plain placeholder scaffolds, while the spell templates perform clipboard processing. You need not use a template for every ordinary reference. A concise, correct article with clear source information is more useful than a complete-looking template full of invented values.

### Optional: use the spell formatting template

The existing `Spell.md` and `Spell (Paste Template).md` under `z_Templates/2. Mechanics Guide/Abilities` are identical in the supplied snapshot. They are Templater scripts designed to transform copied spell text into a reference note. They do not download spell descriptions, look up missing spells, or independently verify the source.

Use the template on a new, empty note named for the spell:

1. Copy the spell text you are authorized to include from the appropriate rules source. The parser expects ordinary text with lines such as `1st-level Divination` (or `Evocation cantrip`), `Casting Time:`, `Range:`, `Components:`, `Duration:`, and `Spell Lists. Cleric, Wizard`. Those are example input labels, not a complete spell.
2. Create the blank note in the Guide's Spells folder, and make it the active note.
3. Open the command palette and select Templater's insert-template command, then choose the intended spell template. Do not confuse it with Obsidian's built-in Templates command. The supplied vault has Templater enabled and `z_Templates` configured as its template directory; the built-in Templates plugin is disabled.
4. Inspect the generated Properties, article body, and links. Confirm the spell's source, level, school, class list, subclass associations, ritual status, and concentration status against the actual source text.
5. Correct the formatting and add the spell to the appropriate static indexes manually.

The parser recognizes a numbered `-level` line or a school-first cantrip line (for example, `Evocation cantrip`, yielding Level 0 and School Evocation). It detects ritual status from the level line and concentration from the duration line. Class information comes from a specifically formatted `Spell Lists.` line; subclass information is not inferred. Different input formatting can therefore produce blank or inaccurate values. The automation adds links and emphasis to recognized terms, but those links can be ambiguous or unresolved. Review all output, including any new links to damage types or abilities. Never insert the template into a populated note unless you intentionally want its entire output added there.

The F3 hotkey in the snapshot refers to the built-in insert-template command, not explicitly to Templater. Since the built-in plugin is disabled, use the command palette or configure an appropriate Templater hotkey yourself. This avoids silently relying on an inactive binding.

↑ [[#Chapter 9 — DM Screen and the Wanderer's Guide|Back to top]]

## 8. Practical walkthrough — a reference at the table in Briarford

Continue the fictional campaign from Chapters 5–8. The party has recovered the missing shipment and is investigating the midnight ward. In a later scene, an adventurer casts Detect Magic and notices an aura around a lantern. A second adventurer is briefly restrained during an encounter with a wolf. Afterward, Mira Vale supplies a standard Potion of Healing as a reward. These events are an illustrative continuation, not facts about any existing campaign.

### Before play: arrange the references

- Open the current Session Journal and your Character Reference in separate tabs.
- Open the DM Screen and pin it if you want it to stay nearby.
- From the Quick Switcher, find Detect Magic, Restrained, Wolf, and Potion of Healing. Select the Guide notes, not campaign records with similar names.
- If your character actually has Detect Magic, add its link and a short reminder to the Character Reference's Spells & Resources table.

Example row (within the Character Reference's existing table):

```markdown
| [[The Wanderer's Guide to the Multiverse/Spells/Detect Magic\|Detect Magic]] | Check range, ritual casting, and concentration in the full description. |
```

Do not assume another character has the spell, or mark it as prepared merely because it appears in a class spell list.

### During play: consult and record separately

When the spell is cast, use the individual article to check its effect and the DM Screen's Spellcasting section for general rules. The DM determines what the character actually learns. The appearance of the aura may be evidence for the Midnight Lanterns mystery, but the general spell description does not prove what the ward is or why it exists.

When the restrained character needs to act, follow the Conditions section of the DM Screen to Restrained. The character sheet or encounter state records the active condition; the chronicle records how it arose and how it ended. The Wolf reference is useful for a general creature lookup, but it is not evidence of the exact statistics of the wolf used by the DM.

### After play: add links without duplicating mechanics

An example of a journal passage:

```markdown
The party examined the lantern at the edge of Briarford. A casting of
[[The Wanderer's Guide to the Multiverse/Spells/Detect Magic|Detect Magic]]
revealed a magical aura around its base. The nature and purpose of the
magic remained uncertain.

During the return journey, the party encountered a
[[The Wanderer's Guide to the Multiverse/Bestiary/Wolf|wolf]]. One adventurer
was briefly [[The Wanderer's Guide to the Multiverse/Gameplay/Conditions/Restrained|restrained]],
but was freed before returning to town.

Mira Vale presented the party with a
[[The Wanderer's Guide to the Multiverse/Treasure/Potion of Healing|Potion of Healing]].
```

In an actual journal, link the participating character, Mira, and Briarford to their verified campaign/world notes as described in Chapters 5 and 7. The reference paths in this example are existing Guide notes. The fictional people and places are not additional supplied files.

For the dashboard, the potion can appear in Gains if it was a meaningful acquisition. Since the restraint ended before the session concluded, keep it in the scene narrative rather than recording an ongoing condition. Update the Midnight Lanterns mystery with the aura discovery only to the extent it contributes new evidence. Do not change its status simply because the rules reference has been consulted.

The result is a connected record: the journal says what happened, the mystery records what remains uncertain, the item reference describes the potion, and the rules library explains the mechanics. Each can be read without changing the others.

↑ [[#Chapter 9 — DM Screen and the Wanderer's Guide|Back to top]]

## 9. Maintaining and troubleshooting references

### What changes when you edit a reference?

Editing a shared rules note changes the article that every link to it opens. It does not alter the text already written in a journal, set a character's actual abilities, or automatically change the campaign's recorded history. The static list tables and DM Screen summaries may require separate edits. Changing a registered creature definition can also change the statblock produced by a name-based lookup elsewhere, so check shared uses before replacing it.

When adding a homebrew rule or a different edition, prefer a distinct article or a clearly labeled campaign ruling. Keep the reference that was used for historical play if it is still needed to understand earlier records. Avoid replacing a shared statblock just to match a single modified encounter.

### Common issues

| Symptom | What to check |
|---|---|
| Cannot find the DM Screen | Search its name with the Quick Switcher or open `DM Screen/DM Screen.md` from the file explorer. |
| Quick Access link does not jump to the right section | Confirm the target heading still exists and matches the link. |
| Shortcut printed on the screen does nothing | Check Settings → Hotkeys. Use the command palette or tab bar. Some advertised tab shortcuts are not explicitly configured in the snapshot. |
| A table has an unexpected additional column | Check for an unescaped pipe inside an aliased wiki link in that table. |
| A link opens the wrong spell, race, creature, or term | Use the full path with an alias to distinguish duplicate names. |
| An article does not exist | Check other names, aliases, categories, and the intended edition. Add an appropriate new reference only if needed. |
| New spell is not listed in All Spells or its class list | The lists are static Markdown tables; add a row manually. |
| Spell template produced blank or inaccurate properties | Check input formatting and verify the result manually, especially cantrips, class/subclass associations, ritual, and concentration. |
| Template command is unavailable or code is left unprocessed | Check Templater is enabled and its template directory is `z_Templates`. Use its insert-template command, not the disabled core Templates command. |
| Statblock appears as a plain code block | Use Reading view, check Fantasy Statblocks is enabled, and confirm the fence is labeled `statblock`. |
| Creature lookup reports an unknown creature | Check the registered name, built-in SRD setting, custom definitions, Bestiary parsing folder, and whether a usable inline definition exists. A Markdown note alone is not a registered creature. |
| Inline statblock has an error or missing values | Inspect indentation, field names, numeric values, quotes, and placeholders. Compare with an existing working inline block. Reload the affected note and restart if necessary. |
| Creature portrait is missing | Check the image name/path and the actual asset. An assumed filename from a template is not an existing image. |
| A reference differs from the rules used at the table | Check source and edition, then consult the confirmed campaign ruling. Do not silently rewrite campaign history or infer the DM's intent. |
| Class/subclass links are correct but the combined Party display is stale | Reload the affected note first, restart Obsidian if needed, then check properties, list alignment, and the display implementation. This is a Dataview issue, not a missing rules article. |

> [!note] Existing terminology
> The footer of the supplied DM Screen refers to each campaign's “Session Reference.” This is older terminology for the current Character Reference approach described in Chapter 7. Use the actual Character Reference link in your campaign. The universal DM Screen remains a separate reference.

↑ [[#Chapter 9 — DM Screen and the Wanderer's Guide|Back to top]]

## A short practice checklist

- [ ] Open the DM Screen and use its Quick Access and return links.
- [ ] Open a full rule from a quick reminder and return to the screen.
- [ ] Find a class and its subclass, and distinguish a race note from a creature note with the same name.
- [ ] Open a spell from a class list and inspect its source, level, casting requirements, and effect.
- [ ] Add a full-path spell or feature link to your Character Reference using a real character ability.
- [ ] Open a Bestiary note with a name-based statblock and another with inline statistics; identify where the displayed data comes from.
- [ ] Link a creature, item, or spell from a journal without copying its full rules description.
- [ ] If you add a new reference, confirm its links and any relevant static indexes.
- [ ] Keep actual campaign events, uncertain observations, and table-specific rulings separate from reusable general descriptions.

> [!note] A final word from the archive
> The Guide contains many excellent descriptions of dragons. None should be interpreted as a guarantee that the dragon presently approaching you has read its own entry.

**Previous:** [[z_Documentation/08 - Maps, Images, and Assets|Maps, Images, and Assets]]  
**Next:** [[z_Documentation/10 - Preparing for a Session|Preparing for a Session]]  
**Return:** [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]

**↑ [[#Chapter 9 — DM Screen and the Wanderer's Guide|Back to top]]**
