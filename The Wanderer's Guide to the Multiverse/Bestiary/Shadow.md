---
type: Creature
subtype: Creature
statblock: inline
aliases:
- shadow
source: Monster Manual (2014)
---

# Shadow

Undead shade that drains physical strength and hides in dim light.

```statblock
dice: false
name: Shadow
size: Medium
type: Undead
alignment: Chaotic Evil
ac: 12
hp: 16
hit_dice: 3d8 + 3
speed: 40 ft.
stats:
- 6
- 14
- 13
- 6
- 10
- 8
skillsaves:
- stealth: 4
senses: darkvision 60 ft., passive Perception 10
languages: '-'
cr: 1/2
damage_vulnerabilities: radiant
damage_resistances: acid, cold, fire, lightning, thunder; bludgeoning, piercing, and slashing from nonmagical attacks
damage_immunities: necrotic, poison
condition_immunities: exhaustion, frightened, grappled, paralyzed, petrified, poisoned, prone, restrained
traits:
- name: Amorphous
  desc: Passes through spaces 1 inch wide without squeezing.
- name: Shadow Stealth
  desc: Bonus-action Hide in dim light or darkness; Stealth +6.
- name: Sunlight Weakness
  desc: Disadvantage on attacks, ability checks and saves in sunlight.
actions:
- name: Strength Drain
  desc: Melee +4, reach 5 ft.; 9 (2d6 + 2) necrotic and Strength reduced by 1d4 until short or long rest. Death at Strength
    0. A non-evil humanoid killed by this attack produces a shadow in 1d4 hours.
source: Monster Manual (2014)
```

> *Rules source: Monster Manual (2014) (2014-era D&D 5e). Mechanics summarized in inline format; [reference](https://5ecompendium.github.io/bestiary/creature/shadow).*
