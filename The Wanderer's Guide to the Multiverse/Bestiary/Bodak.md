---
type: Creature
subtype: Creature
statblock: inline
aliases:
- bodak
source: Volo’s Guide to Monsters (2016)
---

# Bodak

Undead creature whose gaze and aura drain vitality.

```statblock
dice: false
name: Bodak
size: Medium
type: Undead
alignment: Chaotic Evil
ac: 15
hp: 58
hit_dice: 9d8 + 18
speed: 30 ft.
stats:
- 15
- 16
- 15
- 7
- 12
- 12
skillsaves:
- perception: 4
- stealth: 6
senses: darkvision 120 ft., passive Perception 14
languages: Abyssal and languages known in life
cr: 6
damage_resistances: cold, fire, necrotic; bludgeoning, piercing, and slashing from nonmagical attacks
damage_immunities: lightning, poison
condition_immunities: charmed, frightened, poisoned
traits:
- name: Aura of Annihilation
  desc: Toggle as bonus action; non-undead, non-fiend creatures ending turns within 30 ft. take 5 necrotic.
- name: Death Gaze
  desc: 'At turn start within 30 ft., mutual sight and bodak not incapacitated: DC 13 Constitution save. Failure by 5+
    drops target to 0 HP unless immune to frightened; other failures deal 16 (3d10) psychic. Unsurprised targets may
    avert eyes until next turn, taking disadvantage to attack bodak; looking early triggers save.'
- name: Sunlight Hypersensitivity
  desc: 'Starts turn in sunlight: 5 radiant; disadvantage on attacks and ability checks in sunlight.'
actions:
- name: Fist
  desc: Melee +5, reach 5 ft.; 4 (1d4 + 2) bludgeoning plus 9 (2d8) necrotic.
- name: Withering Gaze
  desc: Visible target within 60 ft., DC 13 Constitution save; 22 (4d10) necrotic, half on success.
source: Volo’s Guide to Monsters (2016)
```

> *Rules source: Volo’s Guide to Monsters (2016) (2014-era D&D 5e). Mechanics summarized in inline format; [reference](https://5ecompendium.github.io/bestiary/creature/bodak).*
