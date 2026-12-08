---
type: Map
date: 12-04-2026
world: Ithredell
campaign: Bullets and Broncos
map_height_y: 2400
map_width_x: 3000
scale_pixels: 1
scale_pixels_range: 1
mapCalc1: 1
mapUnit: pixels
mapDisplayHeight: 500
mapMinZoom: -3
mapMaxZoom: 2
mapDefaultZoom: -3
mapZoomDelta: 0.25
mapMarkerMode: manual
mapImage: z_Assets/Bullets and Broncos/Ithredell Map.jpg
description: Continent overview of Ithredell
---

# Ithredell Map

```leaflet
id: ithredell-ithredell-map
image: [[z_Assets/Bullets and Broncos/Ithredell Map.jpg]]
bounds: [[0,0], [2400,3000]]
height: 500px
width: 95%
lat: 1200.0
long: 1500.0
minZoom: -3
maxZoom: 2
defaultZoom: -3
zoomDelta: 0.25
unit: pixels
scale: 1
recenter: false
darkMode: false
# linksTo: [[Ithredell Map]]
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

Continent overview of Ithredell. Associated place: [[Worlds/Ithredell/Places/Ithredell|Ithredell]].

> [!warning] Uncalibrated map
> Measurements are image pixels only, not in-world distances. No new markers have been placed. Confirm scale and marker configuration in Obsidian before using physical measurements.
