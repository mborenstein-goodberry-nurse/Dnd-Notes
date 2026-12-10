---
type: Creature
subtype: Creature
statblock: inline
aliases:
- nightwalker
source: Mordenkainen’s Tome of Foes (2018), p. 216
---

# Nightwalker

A massive undead manifestation of negative energy, capable of draining life and spreading supernatural terror.

```statblock
dice: false
name: Nightwalker
size: Huge
type: Undead
alignment: Chaotic Evil
ac: 14
hp: 297
hit_dice: 22d12 + 154
speed: 40 ft., fly 40 ft.
stats: [22, 19, 24, 6, 9, 8]
senses: darkvision 120 ft., passive Perception 9
languages: '-'
cr: 20
saves:
- constitution: 13
damage_resistances: acid, cold, fire, lightning, thunder; bludgeoning, piercing, and slashing from nonmagical attacks
damage_immunities: necrotic, poison
condition_immunities: exhaustion, frightened, grappled, paralyzed, petrified, poisoned, prone, restrained
traits:
- name: Annihilating Aura
  desc: 'Non-undead creatures beginning a turn within 30 ft. make a DC 21 Constitution save. Failure: 14 (4d6) necrotic damage
    and the nightwalker has advantage against the creature until that creature’s next turn starts.'
- name: Life Eater
  desc: Damage from the nightwalker that drops a creature to 0 HP kills it; only Wish can revive it.
actions:
- name: Multiattack
  desc: Two Enervating Focus attacks, or one Enervating Focus and one Finger of Doom if available.
- name: Enervating Focus
  desc: 'Melee weapon attack, +12 to hit; 15 ft. reach; one target. Damage: 28 (5d8 + 6) necrotic. Failed DC 21 Constitution
    save reduces maximum HP by the necrotic damage suffered, until a long rest.'
- name: Finger of Doom (Recharge 6)
  desc: Choose a visible creature within 300 ft. DC 21 Wisdom save; failure deals 26 (4d12) necrotic damage and causes frightened
    and paralyzed until the nightwalker’s next turn ends. A successful save grants immunity to this ability for 24 hours.
source: Mordenkainen’s Tome of Foes (2018), p. 216
```

> *Rules source: Mordenkainen’s Tome of Foes (2018), p. 216 (2014-era D&D 5e). Mechanics summarized in inline format; [reference](https://5ecompendium.github.io/bestiary/creature/nightwalker).*
