---
type: Creature
subtype: Creature
statblock: inline
aliases:
- ice spider queen
source: Storm King's Thunder
---

# Ice Spider Queen

An ice spider queen is a large spider adapted to cold environments. Its cold aura, climbing ability, venomous bite, and icy webbing make it dangerous to nearby creatures.

```statblock
dice: false
image: Ice Spider Queen.png
name: Ice Spider Queen
size: Large
type: Beast
alignment: unaligned
ac: 14
ac_class: natural armor
hp: 44
hit_dice: 7d10+7
speed: 30 ft., climb 30 ft.
stats: [14, 16, 12, 2, 11, 4]
skillsaves:
  - stealth: +7
damage_resistances: cold
senses: blindsight 10 ft., darkvision 60 ft., Passive Perception 10
languages: '-'
cr: 2
traits:
  - name: "Spider Climb."
    desc: "The ice spider queen can climb difficult surfaces, including upside down on ceilings, without needing to make an ability check."
  - name: "Web Sense."
    desc: "While in contact with a web, the ice spider queen knows the exact location of any other creature in contact with the same web."
  - name: "Web Walker."
    desc: "The ice spider queen ignores movement restrictions caused by webbing."
  - name: "Cold Aura."
    desc: "Any creature that starts its turn within 5 feet of the queen takes 5 (2d4) cold damage."
actions:
  - name: "Bite."
    desc: "Melee Weapon Attack: +5 to hit, reach 5 ft., one creature. Hit: 7 (1d8 + 3) piercing damage, and the target must make a DC 11 Constitution saving throw, taking 9 (2d8) poison damage on a failed save, or half as much damage on a successful one. If the poison damage reduces the target to 0 hit points, the target is stable but poisoned for 1 hour, even after regaining hit points, and is paralyzed while poisoned in this way."
  - name: "Web (Recharge 5-6)."
    desc: "Ranged Weapon Attack: +5 to hit, range 30/60 ft., one creature. Hit: The target is restrained by webbing. As an action, the restrained target can make a DC 12 Strength check, bursting the webbing on a success. While restrained in the ice spider queen's web, a creature takes 2 (1d4) cold damage at the start of each of its turns. The webbing can also be attacked and destroyed (AC 10; hp 5; vulnerability to fire damage; immunity to poison and psychic damage)."
source: Storm King's Thunder
```

> *Rules source: Storm King's Thunder.*
