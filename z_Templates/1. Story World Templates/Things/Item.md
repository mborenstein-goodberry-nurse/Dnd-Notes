---
type: Item
date: <% tp.date.now("MM-DD-YYYY") %>
campaign: <% JSON.stringify(tp.user.getThisCampaign(tp)) %>
world: <% JSON.stringify(tp.user.getThisWorld(tp)) %>
subtype:
rarity:
attunement: false
aliases: []
summary:
tags: []
---

# <% tp.file.title %>

> [!fas-infobox] ✧ Item Overview
>
> *`=this.summary`*
>
> **Type:** `INPUT[inlineSelect(option(null, Unknown), option(Armor), option(Equipment), option(Consumable), option(Material), option(Potion), option(Ring), option(Rod), option(Scroll), option(Staff), option(Wand), option(Weapon), option(Wondrous Item)):subtype]`
>
> **Rarity:** `INPUT[inlineSelect(option(null, Unknown), option(Common), option(Uncommon), option(Rare), option(Very Rare), option(Legendary), option(Artifact)):rarity]`
>
> **Attunement:** `INPUT[toggle:attunement]` `VIEW[{attunement} ? "Required" : "Not required"][math]`
>
> *Initial attunement setting is a working default until confirmed; update this note when established.*
>
> **Aliases:** `INPUT[inlineList:aliases]`

## Features & Abilities


## Campaign History & Knowledge

