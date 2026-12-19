---
type: Place
date: 12-13-2026
world: Astodan
tags: []
status: Active
attitude: Indifferent
summary: Area around the sentient Quicky Licky mushroom near the northern spire.
campaigns:
- Sands of Desolation
locationType: Other
statusAsOf: '[[Quicky Licky Thornwicky]]'
parentLocation: '[[Shadowfell (Astodan)]]'
map: null
location: null
mapmarker: null
aliases: []
image: null
---
# Quicky Licky Grove

> [!fas-infobox] ✧ Place Overview
> ```dataviewjs
> const image = dv.current().image;
>
> if (image) {
>     const path = image.path ?? String(image).replace(/^\[\[|\]\]$/g, "");
>     const file = app.metadataCache.getFirstLinkpathDest(
>         path,
>         dv.current().file.path
>     );
>
>     if (file) {
>         const container = dv.el("div", "");
>         const img = container.createEl("img");
>         img.src = app.vault.getResourcePath(file);
>         img.style.width = "100%";
>         img.style.height = "auto";
>         img.style.borderRadius = "4px";
>     }
> }
> ```
>
> *`=this.summary`*
>
> **Location Type**
> `INPUT[inlineSelect(option(Unknown), option(Site/Monument), option(House), option(Shop), option(Manor/Castle), option(Camp/Outpost), option(Small Village), option(Large Village), option(Small Town), option(Large Town), option(City), option(Large City), option(City-State), option(Sub-Kingdom), option(Kingdom), option(Continent), option(Other)):locationType]`
>
> **Map Marker**
> `INPUT[inlineSelect(option(null, Unknown), option(Capital), option(Settlement), option(Landmark), option(Region/Nature), option(Danger), option(Camp/Outpost)):mapmarker]`
>
>
> **Status**
> `INPUT[inlineSelect(option(Unknown), option(Active), option(Abandoned), option(Destroyed), option(Ruined), option(Occupied), option(Other)):status]`
>
> **Status As Of:** `=this.statusAsOf`
>
> **Attitude**
> `INPUT[inlineSelect(option(Unknown), option(Helpful), option(Friendly), option(Indifferent), option(Mixed), option(Unhelpful), option(Hostile)):attitude]`
>
> **Parent Location:** `=this.parentLocation`
>
> **Map:** `=this.map`
>
> **Aliases:** `INPUT[inlineList:aliases]`

## Description

An enormous mushroom and myconid hive in the barren Shadowfell, near the northern spire. Working descriptive name; no formal place name established.

## Notable Locations

- [[Quicky Licky]]

## People & Organizations

- [[Quicky Licky]] and its myconids.

## Campaign History & Knowledge

- **[[A Change of Feathers]] (Session 77):** The party encounters Frell and Slick and approaches the enormous mushroom.

- **[[Quicky Licky Thornwicky]] (Session 78):** The sentient [[Quicky Licky]] grants four adventurers a temporary magical blessing before the northern spire attack. The mushroom’s origin in the Shadowfell remains unknown; the grove is a descriptive location name, not another entity.

## Additional Details

No map coordinates or current extent established.
