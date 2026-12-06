# Batch 1 - Place Metadata Audit

**Scope:** All 20 Ithredell Place notes in the Stage 4 baseline overlaid with the delivered journal, worldbuilding and supplemental correction packages. This is not a fresh post-import vault audit. The place schema is unchanged.

## Decisions

- Status and attitude reflect the latest supported state in the batch, or a separately identified current player-confirmed business snapshot. Inferences are distinguished below. A natural hazard is not automatically a hostile attitude.
- Shop is the existing v2 commercial-establishment category (taverns, casino, bank); no new schema options. Settlement size is left Unknown when not established by source. Map marker categories identify intended pin types, not coordinates.
- The `map` property identifies the containing map. Local maps remain in Additional Details. Regional map links are assigned where the uploaded Gulch Overmap actually labels the place. No map positions or Leaflet marker configuration are changed.
- Preserve Abernathy Manor and Zaropia as later-batch placeholders; no early status inferred from later evidence. Ownership remains in prose because the Place template has no ownership field.

## Reviewed and updated

### Baker's Field

`status`: Unknown → Active; `statusAsOf`: — → [[Campaigns/Bullets and Broncos/Session Journal/Session 21 - Blythe’s Betrayal|Blythe’s Betrayal]]; `map`: — → [[Worlds/Ithredell/Maps/Baker's Gulch Map|Baker's Gulch Map]]; `mapmarker`: — → Capital; removed incorrect local map link

Regional capital in effect (Lily S8); city visit S21. Capital marker is functional, not a claim of official political designation.

### Baker's Gulch

`status`: Unknown → Active; `statusAsOf`: — → [[Campaigns/Bullets and Broncos/Session Journal/Session 19 - Raggedy Anne’s Reconciliation|Raggedy Anne’s Reconciliation]]; `attitude`: Unknown → Mixed; `parentLocation`: Ithredell → [[Worlds/Ithredell/Places/Ithredell|Ithredell]]; `mapmarker`: — → Region/Nature

Inhabited region; helpful settlements and hostile gangs coexist (setting notes and S19). Mixed is a regional interpretation.

### Brass Tax

`status`: Unknown → Active; `statusAsOf`: — → [[Campaigns/Bullets and Broncos/Session Journal/Session 8 - Baker’s Field and the Vanishing Wreck|Baker’s Field and the Vanishing Wreck]]; `locationType`: Other → Shop; `mapmarker`: — → Landmark; removed incorrect local map link

Casino listed in S8; Shop is the existing commercial-place category, not a literal retail store. Operating status inferred from contemporary listing.

### Cliffspring

`status`: Unknown → Active; `parentLocation`: Ithredell → [[Worlds/Ithredell/Places/Baker's Gulch|Baker's Gulch]]; `map`: — → [[Worlds/Ithredell/Maps/Baker's Gulch Map|Baker's Gulch Map]]; `mapmarker`: — → Settlement

Regional map labels Cliffspring within the Gulch; Austin records funds wired from it. Operating settlement inferred; size and session unknown.

### Dragonsclaw Lake

`mapmarker`: — → Region/Nature; removed incorrect local map link

Natural feature; no social attitude or operational status inferred. Regional map does not explicitly label the lake.

### Dragonsclaw

`status`: Unknown → Active; `statusAsOf`: — → [[Campaigns/Bullets and Broncos/Session Journal/Session 18 - Akiko’s Arrival|Akiko’s Arrival]]; `map`: — → [[Worlds/Ithredell/Maps/Baker's Gulch Map|Baker's Gulch Map]]; `mapmarker`: — → Settlement

Contemporary newspaper reports gang activity there; regional map labels the settlement. Size and collective attitude unknown.

### Dragonsmouth Cave

`status`: Unknown → Active; `statusAsOf`: — → [[Campaigns/Bullets and Broncos/Session Journal/Session 13 - Somnus and the Missing Memories|Somnus and the Missing Memories]]; `mapmarker`: — → Danger; removed incorrect local map link

Active supernatural effects documented in S12–13; danger is not an assertion of hostile intent. Existing lake parent retained as provisional navigation.

### Flairzthen

`parentLocation`: Ithredell → [[Worlds/Ithredell/Places/Ithredell|Ithredell]]; `mapmarker`: — → Settlement; removed incorrect local map link

Backstory explicitly says medium-sized town in Ithredell. Exact dropdown size class and current status unresolved.

### Guano Creek

`status`: Unknown → Active; `statusAsOf`: — → [[Campaigns/Bullets and Broncos/Session Journal/Session 8 - Baker’s Field and the Vanishing Wreck|Baker’s Field and the Vanishing Wreck]]; `map`: — → [[Worlds/Ithredell/Maps/Baker's Gulch Map|Baker's Gulch Map]]; `mapmarker`: — → Settlement; removed incorrect local map link

Delivery in S3 and train incident near settlement S8; active inferred from contemporary accounts. Later petrification outcome and exact size unresolved.

### Ithredell

`mapmarker`: — → Region/Nature; added verified local map

Continent; add its verified local continent map, not a containing map. No continent-wide attitude assigned.

### Morgan's Hole

`map`: — → [[Worlds/Ithredell/Maps/Baker's Gulch Map|Baker's Gulch Map]]; `mapmarker`: — → Landmark; removed incorrect local map link

Labeled on regional map; S20 ingredient source, user confirms site near Dragonsclaw. No verified occupation or attitude.

### North Star Bank

`status`: Unknown → Active; `statusAsOf`: — → [[Campaigns/Bullets and Broncos/Session Journal/Session 8 - Baker’s Field and the Vanishing Wreck|Baker’s Field and the Vanishing Wreck]]; `locationType`: Other → Shop; `mapmarker`: — → Landmark; removed incorrect local map link

Commercial establishment in S8; active inferred from contemporary listing. Suspicion is not proof of hostile attitude.

### Prickle Patch

`map`: — → [[Worlds/Ithredell/Maps/Baker's Gulch Map|Baker's Gulch Map]]; `mapmarker`: — → Danger; removed incorrect local map link

Regional map label and reports of magic-wielding goblins, animated cacti; wilderness type Other retained. No social attitude inferred.

### Splinterwood Lake

`parentLocation`: [[Worlds/Ithredell/Places/Splinterwood|Splinterwood]] → [[Worlds/Ithredell/Places/Baker's Gulch|Baker's Gulch]]; `mapmarker`: — → Region/Nature; removed incorrect local map link

Lake near rather than within settlement; use region parent, retain proximity in description. Treasure guardian does not establish collective attitude.

### Splinterwood

`status`: Unknown → Active; `statusAsOf`: — → [[Campaigns/Bullets and Broncos/Session Journal/Session 19 - Raggedy Anne’s Reconciliation|Raggedy Anne’s Reconciliation]]; `attitude`: Unknown → Friendly; `locationType`: Unknown → Small Town; `mapmarker`: — → Settlement

Small frontier town inferred from Austin description and local map; party base and supportive residents. S19 confirms continuing settlement.

### The Dusty Flagon

`status`: Unknown → Active; `statusAsOf`: — → [[Campaigns/Bullets and Broncos/Session Journal/Session 21 - Blythe’s Betrayal|Blythe’s Betrayal]]; `locationType`: Other → Shop; `mapmarker`: — → Landmark; removed incorrect local map link

Tavern meeting destination S15 and reference point S21; operating status inferred, not confirmed visit. Blythe's conduct does not determine tavern attitude.

### The Rusty Spigot

`attitude`: Unknown → Helpful; `locationType`: Other → Shop; `mapmarker`: — → Landmark

Current operating tavern and party-owned resource; latest state confirmed by player, no numbered status date forced.

### The Seven Stars

`locationType`: Other → Shop; `mapmarker`: — → Landmark; removed incorrect local map link

Historic tavern employment, current operation and precise location unknown.

## Reviewed but unchanged

- Abernathy Manor: later-batch placeholder; Manor/Castle and dedicated local map already present.
- Zaropia: later-batch placeholder; classification and status deferred to its historical reconstruction. Dedicated local map already present.

## Outstanding

- Settlement sizes for Cliffspring, Dragonsclaw, Guano Creek and Flairzthen (medium-sized town in prose; no medium town option).
- Exact parent placement of Dragonsmouth Cave remains provisional. Seven Stars location unknown. Baker’s Field formal capital status not confirmed.
- Unassigned train/petrification incident, subsequent changes, live Obsidian map rendering and the post-import audit remain outstanding.

## Sources

- Stage 4 Initial vault: Place template, pre-existing Astodan Place classifications, Ithredell map notes and original `Gulch Overmap.png` / `Splinterwood Map.png`.
- Austin the Kid, Notes and Backstory.md: setting, journal and tavern records.
- Valerie First 25 Sessions export: S8, S12–13, S15–16, S18–21 and backstory.
- Player clarifications from Batch 1 and imported reconstruction packages.
