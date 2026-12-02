---
type: Creature
subtype: Creature
statblock: inline
aliases:
- dracohydra
source: Fizban's Treasury of Dragons (2021), p. 176
---

# Dracohydra

A dracohydra is a many-headed draconic monstrosity whose severed heads can regrow unless radiant damage prevents it. Its combined breath weapon can inflict several different damage types.

```statblock
dice: false
name: Dracohydra
size: Huge
type: Monstrosity
alignment: Typically Chaotic Evil
ac: 17
ac_class: natural armor
hp: 218
hit_dice: 19d12 + 95
speed: 30 ft., swim 30 ft., fly 30 ft.
stats: [20, 12, 20, 6, 12, 12]
skillsaves:
  - Perception: 9
senses: Darkvision 60 ft., passive Perception 19
languages: Understands Draconic; unable to speak
cr: 11
traits:
  - name: Multiple Heads
    desc: >-
      Starts with five heads. Having at least two heads grants advantage on saves against blindness, charm, deafness, fear, stunning, and unconsciousness. Taking at least 30 damage during one turn kills one head; losing every head kills the creature. At its turn's end, each head lost since its preceding turn is replaced by two, restoring 10 HP per new head. Radiant damage taken since its preceding turn prevents this regrowth.
  - name: Reactive Heads
    desc: >-
      Each head after the first grants one additional reaction, restricted to opportunity attacks.
  - name: Wakeful
    desc: >-
      Even during sleep, one or more heads remain alert.
actions:
  - name: Multiattack
    desc: >-
      Makes one Bite attack per living head.
  - name: Bite
    desc: >-
      Melee weapon attack, +9 to hit; 10 ft. reach; one target. Damage: 10 (1d10 + 5). Choose acid, cold, fire, lightning, or poison for the damage type.
  - name: Prismatic Breath (Recharge 4-6)
    desc: >-
      All heads combine their breath into one 60-foot cone. Creatures in the cone make a DC 17 Dexterity save, taking 33 (6d10) damage on failure or half on success. The dracohydra chooses acid, cold, fire, lightning, or poison damage.
source: Fizban's Treasury of Dragons (2021), p. 176
```

> *Rules source: Fizban's Treasury of Dragons (2021), p. 176.*
>
> *References: [5e.tools](https://5e.tools/bestiary/dracohydra-ftd.html), [AideDD](https://www.aidedd.org/dnd/monstres.php?vo=dracohydra), [Onyx](https://onyx5e.com/en/bestiary/dracohydra/).*
