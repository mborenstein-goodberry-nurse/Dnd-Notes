---
type: Map
date: 12-04-2026
world: Ithredell
campaign: Bullets and Broncos
map_height_y: 886
map_width_x: 423
scale_pixels: 1
scale_pixels_range: 1
mapCalc1: 1
mapUnit: pixels
mapDisplayHeight: 500
mapMinZoom: -3
mapMaxZoom: 2
mapDefaultZoom: -2
mapZoomDelta: 0.25
mapMarkerMode: manual
mapImage: z_Assets/Bullets and Broncos/Top of Zaropia.png
description: Map labeled Top of Zaropia; other floor plans linked below
---

# Zaropia Map

```leaflet
id: ithredell-zaropia-map
image: [[z_Assets/Bullets and Broncos/Top of Zaropia.png]]
bounds: [[0,0], [886,423]]
height: 500px
width: 95%
lat: 443.0
long: 211.5
minZoom: -3
maxZoom: 2
defaultZoom: -2
zoomDelta: 0.25
unit: pixels
scale: 1
recenter: false
darkMode: false
# linksTo: [[Zaropia Map]]
# markerFolder: Worlds/Ithredell/Places
```

> [!note]- ✧ Map Setup
> **Map Dimensions**
>
> Width (px): `INPUT[number:map_width_x]`
>
> Height (px): `INPUT[number:map_height_y]`
>
> Center Latitude: `VIEW[{map_height_y} / 2][math]`
>
> Center Longitude: `VIEW[{map_width_x} / 2][math]`
>
> **Distance Scale**
>
> Pixels in Scale: `INPUT[number:scale_pixels]`
>
> Map Units: `INPUT[inlineSelect(option(pixels), option(feet), option(miles), option(km), option(meters)):mapUnit]`
>
> Units in Scale: `INPUT[number:scale_pixels_range]`
>
> Units per Pixel: `VIEW[{scale_pixels_range} / {scale_pixels}][math:mapCalc1]`
>
> **Display**
>
> Map Image: `INPUT[imageSuggester(optionQuery("z_Assets")):mapImage]`
>
> Map Height (px): `INPUT[number:mapDisplayHeight]`
>
> Minimum Zoom: `INPUT[number:mapMinZoom]`
>
> Maximum Zoom: `INPUT[number:mapMaxZoom]`
>
> Default Zoom: `INPUT[number:mapDefaultZoom]`
>
> Zoom Increment: `INPUT[number:mapZoomDelta]`
> ### Markers
>
> Marker Discovery: `INPUT[inlineSelect(option(assigned, Assigned Places), option(all, All World Places), option(manual, Manual Only)):mapMarkerMode]`
>
> ```button
> name Apply Map Settings
> type command
> action QuickAdd: Macro - Apply Map Settings
> ```

## Map Notes

Map labeled Top of Zaropia; other floor plans linked below. Associated place: [[Worlds/Ithredell/Places/Zaropia|Zaropia]].

> [!warning] Uncalibrated map
> Measurements are image pixels only, not in-world distances. No new markers have been placed. Confirm scale and marker configuration in Obsidian before using physical measurements.


### Other floor plans

- [[z_Assets/Bullets and Broncos/Zaropia Floor 1.png|Floor 1]]
- [[z_Assets/Bullets and Broncos/Zaropia Floor 2.png|Floor 2]]
- [[z_Assets/Bullets and Broncos/Zaropia Floor 3.png|Floor 3]]
- [[z_Assets/Bullets and Broncos/Zaropia Floor 4.png|Floor 4]]
