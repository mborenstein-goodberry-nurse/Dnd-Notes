# Custom Creature Guide

Use this guide to create reusable creature definitions for the Wanderer's Guide. Keep named individuals, encounter histories, secret lore, and campaign-only modifications in their appropriate campaign or world records. A portable homebrew creature type can belong here; a unique campaign version should not replace a general entry.

The core vault includes creatures supporting existing Guide references. Add additional creature notes in an active campaign vault when needed, without putting encounter history in the reusable reference. The built-in Fantasy Statblocks library can be used without creating a note for every creature.

## Note layout

Use the creature title and optional artwork, then a concise description covering appearance, behavior, and notable abilities. Place the statblock directly below the description, followed by a short italic source/context line in a Markdown blockquote (`>`). Avoid repeating AC, HP, CR, speed, and other statistics already displayed in the statblock. Do not add separate Description, Abilities and Behavior, or Adventurer’s Notes headings. Include useful general rules links in the description; keep detailed mechanics in the statblock.

## Choose a statblock

- Use [[z_Templates/2. Mechanics Guide/Dangers/Creature|Creature]] for an existing Fantasy Statblocks lookup.
- Use [[z_Templates/2. Mechanics Guide/Dangers/Creature (Inline)|Creature (Inline)]] when the intended creature has no suitable registered definition or needs a distinct reusable variant.
- Use a distinct filename and `name` for variants. Only use `extends` when the intended registered base exists; never extend the same name as the new definition.

Create the note in the Bestiary or its Custom Creatures folder, then use Templater's insert-template command. The templates are scaffolds, not finished creature definitions. Fill the source (edition, publication or homebrew attribution), remove unused placeholders, and keep the general description independent of any campaign.

## Lookup example

```statblock
creature: Bandit
dice: false
```

A lookup requires the registered creature name, not just a matching Markdown filename. Verify the actual version in Reading view.

## Inline example (fictional formatting example)

The following is Markdown source, not a registered creature. Its invented values illustrate syntax only.

````markdown
---
type: Creature
subtype: Creature
statblock: inline
aliases: []
source: Homebrew example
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
    desc: "The wisp extinguishes its glow until the end of its next turn."
source: Homebrew example
```

> *Rules source: Homebrew example (fictional formatting example only).*
````

## Optional fields

Add only fields supported by the source and applicable to the creature. Use `stats` in STR, DEX, CON, INT, WIS, CHA order. Use numeric AC and HP, an explicit movement unit, and quote punctuation-sensitive strings such as `'-'`. Optional fields include `subtype`, `ac_class`, `image`, `saves`, `skillsaves`, `damage_vulnerabilities`, `damage_resistances`, `damage_immunities`, `condition_immunities`, `spells`, `traits`, `actions`, `bonus_actions`, `reactions`, and `legendary_actions`. For example:

```yaml
saves:
  - wisdom: 3
skillsaves:
  - perception: 3
traits:
  - name: Example Trait
    desc: "Describe the verified trait here."
```

Use a real asset filename/path for `image` only when available. The outer Properties identify the note; the inner statblock identifies the creature's mechanical type. Do not fill in unknown statistics by guessing. If the source is incomplete, clearly label the entry and verify it before use.

## Verify before use

- [ ] Source and edition are identified (or uncertainty explicitly flagged).
- [ ] No campaign/world/status metadata or campaign encounter history in the shared note.
- [ ] YAML and indentation are valid; no blank optional keys or placeholder numbers remain.
- [ ] `dice: false`; image path, if present, resolves.
- [ ] Reading view renders the expected creature, scores, actions and traits.
- [ ] For an inline definition intended for lookup, the plugin recognizes the unique name.
- [ ] Link from the relevant campaign record to the reusable creature reference, not the other way around.

See [[z_Documentation/09 - DM Screen and the Wanderer's Guide|Chapter 9 — DM Screen and the Wanderer's Guide]] for the reference workflow and troubleshooting.
