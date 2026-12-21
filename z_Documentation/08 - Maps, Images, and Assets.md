# Chapter 8 — Maps, Images, and Assets

**Category:** Core functionality, with recommended recordkeeping practices  
**Audience:** Anyone creating maps or adding visual assets to campaign records  
**Verification:** Prior authoring review against the v2 framework; final live walkthrough and current-framework confirmation remain pending.

> [!abstract] In this chapter
> Turn a map image into an interactive map, connect locations to its markers, calibrate distance measurements, and add portraits, illustrations, and banners to your records. Learn which information belongs in the note, which belongs in an image file, and which is maintained by the map itself.
>
> **Before beginning:** [[z_Documentation/04 - The Campaign Dashboard|The Campaign Dashboard]] and [[z_Documentation/05 - People, Places, and Organizations|People, Places, and Organizations]].

A map is a useful answer to the question of where something is. A Place note is a useful answer to the considerably more complicated question of what happened there. The two work especially well together.

> [!abstract]- Table of Contents
> - [[#1. Choose the right kind of visual record]]
> - [[#2. Organizing the files]]
> - [[#3. Creating a Map note]]
> - [[#4. Understanding Map Setup]]
> - [[#5. Connecting Places and map markers]]
> - [[#6. Practical walkthrough — Mapping Briarford]]
> - [[#7. Portraits, illustrations, and other embedded images]]
> - [[#8. Campaign banners and inheritance]]
> - [[#9. Maintaining assets and maps as the campaign grows]]
> - [[#10. Troubleshooting]]
> - [[#A short practice checklist]]

## 1. Choose the right kind of visual record

The vault supports both ordinary illustrations and interactive maps. They serve different purposes, and there is no need to turn every image into a separate note.

| Record or asset | What it is for |
|---|---|
| Map note | An interactive, zoomable map with a background image, scale, and markers. |
| Place note | The identity, geography, history, and relationships of a location. |
| Map image | The actual artwork or diagram used as the background of a Map note. |
| Portrait or illustration | An image of a character, place, organization, item, or scene. |
| Banner | Decorative artwork across the top of a note. |
| System asset | Shared artwork, frames, fonts, and other resources used by the vault's templates and presentation. |

For example, a drawing of Briarford can be stored as an image, used by a **Briarford Map** note, and referenced by several Place notes. Those Place notes still hold the actual information about the town and its buildings. You do not need a separate copy of the drawing for every note that uses it.

All of these visuals are optional additions to your campaign's records. A perfectly useful Place note can have neither an image nor a map marker.

↑ [[#Chapter 8 — Maps, Images, and Assets|Back to top]]

## 2. Organizing the files

The interactive Map note is stored with the world, while its image is stored with the vault's assets. The current vault is configured to place newly attached files in `z_Assets`, and its Image Converter configuration also selects that folder as the destination for new images.

A recommended organization, using fictional names from the preceding chapters:

```text
Worlds/
  <World>/
    Maps/
      Northmarch Map.md
      Briarford Map.md
    Places/
      Northmarch.md
      Briarford.md
      Lantern Hall.md
z_Assets/
  <Campaign>/
    Northmarch Map.png
    Briarford Town Map.png
    Mira Vale Portrait.png
    Lantern Guild Emblem.png
    Campaign Banner.jpg
  System/
    Template Map.jpg
    RPG Group.jpg
    Medieval-Banner.png
    ...
```

The campaign subfolder under `z_Assets` is a recommended organization, not an automatically generated requirement. The campaign-creation script creates the world Maps directory, not a matching artwork directory. Create an asset subfolder yourself if helpful. Existing campaigns may organize their assets differently, and a shared world image can be kept in a sensibly named common folder instead.

### Bringing artwork into the vault

1. Copy an existing image into `z_Assets` (or the appropriate subfolder) using your file manager, or drag/paste it into a note through Obsidian.
2. Check where the actual attachment was saved. Moving it into a suitable subfolder afterward is fine.
3. Give the file a meaningful, distinct name. `Briarford Town Map.png` is easier to identify than `image1.png`.
4. Open the image from Obsidian to confirm that it is readable.
5. Link or select that image in the appropriate note, as described below.

For ambiguous attachment names, use the exact vault-relative path rather than guessing the artwork. Preserve original artwork and legacy filenames when multiple notes or plugin data may refer to them.

The default attachment and Image Converter settings are preferences, not a guarantee of the destination if you change those settings. The current Image Converter presets preserve the original filename and use no conversion or resize by default. Avoid changing those presets inadvertently when importing a carefully calibrated map.

**Recommended:** Use Obsidian to move or rename linked assets where practical. Automatic internal link updating is enabled in the supplied configuration, but it is still worth checking custom properties, HTML image paths, and plugin-managed marker data after a move. A file referenced by multiple notes should not be deleted just because one note no longer needs it.

↑ [[#Chapter 8 — Maps, Images, and Assets|Back to top]]

## 3. Creating a Map note

The interactive maps are powered by the Obsidian Leaflet community plugin. The vault provides a Map template and a small settings panel, so you normally do not need to write Leaflet configuration yourself.

### Create your first map

1. Open the main Campaign Dashboard for the campaign you are working on.
2. Click **New Map** in Controls or beneath the **Maps** heading.
3. Enter a descriptive, unique name, such as `Northmarch Map`.
4. Wait for the new note to open. It belongs in `Worlds/<World>/Maps/`.
5. Open the collapsed **Map Setup** callout beneath the map.
6. Import or select your map image, enter its dimensions and scale, adjust display settings if needed, and click **Apply Map Settings**.
7. Return to the Campaign Dashboard to confirm the map appears in the Maps table.

The initial map uses the shared `z_Assets/System/Template Map.jpg` image and example settings. It is a starting point, not a map of your world. Replacing the image alone is not sufficient: its dimensions and measurement scale should match the new artwork.

New Map notes initialize their selected image and assigned-place discovery to the actual note path. Places created from a Map link to that exact path. The creation script rejects duplicate Map note filenames within the same world and invalid filename characters. Use the original Map note when you intend to update an existing map. Two campaigns sharing one world can refer to the same map.

> [!tip] Where to start creation
> Open the Campaign Dashboard before using **New Map**. The creation script reads the active note's `world` property and takes the campaign name from its parent folder. Using it from an arbitrary nested note may produce the wrong campaign association, even if a Map note is successfully created.

### Map identity and campaign association

| Property | Format | Purpose |
|---|---|---|
| `type` | `Map` | Identifies the note to the map-settings command and dashboard query. |
| `date` | Date in the template's `MM-DD-YYYY` format | The note's creation date. |
| `world` | Exact world name | Determines the world Maps folder and the Places folder used for broad marker discovery. |
| `campaign` | Exact campaign name | The campaign association created by the New Map macro. |
| `campaigns` | Optional list of campaign names | Also recognized by the dashboard; useful for existing or shared world maps. |
| `summary` | Optional short text | The first description field used in the dashboard's Maps table. |
| `description` | Optional short text | The dashboard uses this if `summary` is absent or null. |

The last three optional fields are not all generated by the current Map template. Add them if appropriate; do not remove the generated `world` or `type`. If sharing a map, a `campaigns` list can supplement the original singular `campaign` field. Retain the singular campaign if you intend to create Places directly from this map, because the Place-creation macro reads that field when its active note is a Map.

For example, the following association fields allow two fictional campaigns in the same world to list the same map:

```yaml
campaign: "The Lantern Road"
campaigns:
  - "The Lantern Road"
  - "Adventures in Northmarch"
description: "Regional map of Northmarch and its settlements."
```

Use your own exact campaign names. The dashboard only scans the current world's Maps folder and requires either the singular campaign or an entry in the list to match. It sorts the resulting maps alphabetically by filename. A prose link to the map in a journal does not, on its own, add the map to this table.

↑ [[#Chapter 8 — Maps, Images, and Assets|Back to top]]

## 4. Understanding Map Setup

**Map Setup** uses editable controls to update note properties. The map above it is rendered from a separate `leaflet` code block in the note. **Apply Map Settings** is the bridge between those two things.

Changing a field does not by itself rewrite the map block. Apply the settings after making your changes. This also explains why editing the note's raw Leaflet configuration directly can create a disagreement with the settings panel: a later application will overwrite the managed keys with the property values.

### Map Dimensions

| Control | Property | Starting value | What it means |
|---|---|---:|---|
| Width (px) | `map_width_x` | 1080 | Actual horizontal size of the background image in pixels. |
| Height (px) | `map_height_y` | 748 | Actual vertical size of the background image in pixels. |
| Center Latitude | Calculated from height | 374 | Half the image height, used as the vertical center. |
| Center Longitude | Calculated from width | 540 | Half the image width, used as the horizontal center. |

Find the image's actual width and height through your operating system's image properties or an image editor. Use the dimensions of the file you intend to display, not the dimensions of a screenshot of Obsidian or a resized image preview.

For image-based maps, Leaflet's latitude and longitude are map-space coordinates rather than geographic degrees. The generated bounds are `[[0,0], [height,width]]`, and the center is half the height and width respectively. In the current setup, coordinates are ordered vertically, then horizontally (`[y, x]`). Do not reverse the two numbers merely because ordinary image dimensions are normally described width first.

### Distance Scale

| Control | Property | Starting value | What it means |
|---|---|---:|---|
| Pixels in Scale | `scale_pixels` | 48 | Length of a known distance on the original image, measured in pixels. |
| Map Units | `mapUnit` | miles | Unit used by Leaflet for distance measurement. Choices: pixels, feet, miles, km, meters. |
| Units in Scale | `scale_pixels_range` | 50 | The actual in-world distance represented by those pixels. |
| Units per Pixel | `mapCalc1` | approximately 1.04167 | Calculated ratio of Units in Scale divided by Pixels in Scale. |

A scale is a conversion between image distance and game-world distance. It is not the map's zoom level or the size of its display on screen.

For example, if a scale bar 200 pixels long represents 10 miles:

- Pixels in Scale: `200`
- Map Units: `miles`
- Units in Scale: `10`
- Units per Pixel: `0.05`

A straight segment spanning 400 map pixels then represents approximately 20 miles. The settings script calculates this ratio itself when writing the Leaflet `scale` setting; the displayed `mapCalc1` calculation helps you check it. Do not type a separate, conflicting scale ratio into the map block.

The vault also includes a visual reference at [[z_Assets/System/Map Scale How To.png|Map Scale How To]].

**If your map has a scale bar:** measure the bar on the original file using an image editor's pixel ruler or selection dimensions, then enter the labeled distance and unit. If the bar says 50 miles, do not enter 50 feet.

**If your map does not have a scale bar:** use a known distance between two established landmarks, if available. If distances are unknown, keep the map for navigation and record that the scale is uncalibrated. The example defaults still produce numbers, but those numbers do not establish actual in-world distances. A road distance, travel time, or route through difficult terrain may differ from a straight-line measurement even on a correctly calibrated map.

### Display

| Control | Property | Starting value | What it controls |
|---|---|---|---|
| Map Image | `mapImage` | `z_Assets/System/Template Map.jpg` | The new map property and Leaflet block start with the same template artwork. Select an existing image to change it. |
| Map Height (px) | `mapDisplayHeight` | 500 | Height of the interactive map viewport, not the underlying image. |
| Minimum Zoom | `mapMinZoom` | -0.5 | How far the viewer may zoom out. |
| Maximum Zoom | `mapMaxZoom` | 1 | How far the viewer may zoom in. |
| Default Zoom | `mapDefaultZoom` | -0.5 | Initial zoom when the map loads. |
| Zoom Increment | `mapZoomDelta` | 0.25 | Size of each zoom step. |

You may need a lower minimum zoom for a large world map. Adjust the default to a comfortable overview and keep it within the minimum and maximum limits. Negative zoom values are normal for these image maps. Map height can be increased for comfortable reading without changing the image's pixel dimensions or distance calibration. The template's map viewport width is 95% of the available note width; it is not exposed as a Map Setup control.

### Markers

| Control | Property | Starting value |
|---|---|---|
| Marker Discovery | `mapMarkerMode` | `assigned` (Assigned Places) |

Marker discovery determines which additional note-based markers Leaflet attempts to load. It does not determine which notes exist, and it is not a substitute for placing coordinates on a map. See Section 5 for the three available modes.

### Apply Map Settings

When you click **Apply Map Settings**, the command updates the first Leaflet code block using the current properties. It recalculates bounds, center, scale, and the other managed options. If an image is selected, it resolves the linked file and writes its actual vault path. If no image is selected, the existing image setting is retained.

The script rejects non-numeric values, non-positive dimensions, scale inputs, viewport height, or zoom increment, and invalid zoom ranges. It also checks the note's type, world, selected image, and whether a Leaflet code block exists. It reports an error rather than knowingly applying an invalid configuration. Reopen the map if the rendered view does not immediately reflect the changed block.

For reference, a correctly configured 1600 × 1000 pixel map with the 200-pixel, 10-mile scale above will have settings like these (the filename is illustrative):

````markdown
```leaflet
id: example-world-northmarch-map
image: [[z_Assets/The Lantern Road/Northmarch Map.png]]
bounds: [[0,0], [1000,1600]]
height: 500px
width: 95%
lat: 500
long: 800
minZoom: -0.5
maxZoom: 1
defaultZoom: -0.5
zoomDelta: 0.25
unit: miles
scale: 0.05
recenter: false
darkMode: false
linksTo: [[Worlds/Example World/Maps/Northmarch Map]]
# markerFolder: Worlds/Example World/Places
```
````

This is an explanation of the generated configuration, not a block that you need to paste into a newly created Map note. `id` must remain unique across maps; the template generates one from the world and map title using lowercase letters, digits, and hyphens. Names that reduce to the same identifier can still collide, so take care when duplicating a map or choosing similar names. Applying settings does not regenerate its ID.

> [!warning] Preserve map identity and geometry
> Leaflet associates manually placed markers with a map ID and image layer. Renaming a Map note, changing the image path, changing the ID, or replacing the artwork with a differently sized image may leave existing markers pointing to the wrong location or layer. Keep the ID stable, preserve the original artwork where practical, and verify every affected marker after such changes. Recalibrate the distance scale if image dimensions change.

↑ [[#Chapter 8 — Maps, Images, and Assets|Back to top]]

## 5. Connecting Places and map markers

There are three separate pieces of information involved in placing a location on a map:

| Information | Where it belongs | What it does |
|---|---|---|
| Geographic parent | Place note's `parentLocation` | Establishes the location hierarchy described in Chapter 5. |
| Associated map | Place note's `map` | Links to the Map note; permits link-based discovery in Assigned Places mode. |
| Actual marker position | Place note's optional `location` coordinates, or a manually placed Leaflet marker | Determines the point at which an icon appears on the map. |

A Place can have a parent location without having a known map position. A map can have markers for places without a complete geographic hierarchy. None of these properties automatically supplies the other two.

### Assigning a Place to a map

For an existing Place, open its properties and set `map` to a link to the Map note, such as `[[Briarford Map]]`. On creation from the Campaign Dashboard, this property is normally empty.

To create a new Place while a current Map note is open, use the Obsidian command palette and choose **QuickAdd: Macro - New Place**. The script reads the map's `world` and singular `campaign` properties, creates the Place in the correct world folder, and pre-fills its `map` link with the active map. This is a supported command; the current Map template does not itself include a New Place button.

The new note will not automatically receive coordinates. Also, older maps that have only a `campaigns` list may not work with this creation shortcut until a singular `campaign` is supplied. If in doubt, create the Place from the Campaign Dashboard and set the map link manually.

### Choosing a Map Marker category

Use the **Map Marker** selector in the Place Overview to set `mapmarker`. The configured Leaflet marker types are:

| Category | Configured symbol | Suggested use |
|---|---|---|
| Capital | Crown | Capitals and major seats of government. |
| Settlement | House | Towns, villages, and other inhabited settlements. |
| Landmark | Monument | Temples, monuments, prominent structures. |
| Region/Nature | Tree | Regions, forests, and natural features. |
| Danger | Skull | Known hazards or dangerous sites. |
| Camp/Outpost | Campground | Camps and smaller outposts. |
| Unknown (unset) | Default pin if a note-based marker is generated | Locations without an established marker category. |

`locationType` describes the Place itself. `mapmarker` describes the visual symbol used for its note-based marker. A City might use the Capital marker or the Settlement marker depending on its role; the two fields do not automatically synchronize. The Map Marker selector also does not change the type of an independently created manual marker.

### The three marker discovery modes

| Mode | Leaflet configuration | Behavior |
|---|---|---|
| Assigned Places | `linksTo` the exact vault-relative Map note path | Uses Dataview's incoming links to discover notes that link to the map and have supported marker data. |
| All World Places | `markerFolder: Worlds/<World>/Places` | Searches the world's Places folder for notes with supported marker data, regardless of their map assignment. |
| Manual Only | Both discovery lines commented out | Turns off these two automatic discovery methods; manually placed markers remain. |

The label Assigned Places is a convenient description of the intended workflow. Technically, Leaflet's `linksTo` discovers *any* incoming links from eligible notes, not exclusively the `map` property and not exclusively Place notes. Linking the map in a Place's `map` property is the recommended convention. Other notes linking the map with supported coordinate data may also appear.

All World Places is useful when the map genuinely represents the same coordinate space as every relevant Place. It is less useful for a town map if the world already has coordinates measured on an unrelated continent map. The current automatic marker system does not transform coordinates between different images or filter them by `map` in this broad mode.

Select a mode and click **Apply Map Settings**. The script activates only one of these two discovery methods at a time, or neither for Manual Only. It does not delete existing manual markers or other custom marker definitions. Switching modes can hide note-based pins without deleting their Place notes.

### Method A — Place-based markers

This approach keeps the coordinate data in the Place note itself. It is useful when you want a marker to follow the linked note and its marker category.

1. Open the interactive map, make sure you are not in shape-drawing mode, and locate the desired position.
2. On desktop, Shift-click or Alt-click the map to display the coordinate pair. Leaflet also offers a **Copy Coordinates on Shift-Click** setting; it is disabled in the supplied configuration. Enable it if you want the pair copied automatically when Shift-clicking. The modifier-click may also begin measuring a distance; click normally on the map to finish that measurement.
3. Open the corresponding Place note. Set `map` to the Map note and choose its Map Marker category.
4. Add a `location` property containing the two coordinates as a numeric list. The current Place template does not generate that property, so you may need to add it in Properties or Source mode.
5. Ensure the map uses Assigned Places (or the appropriate broader discovery mode) and reload the map if necessary.

Example Place properties (the numbers are fictional positions; use the coordinates read from your own map):

```yaml
map: "[[Briarford Map]]"
mapmarker: Settlement
location: [320, 670]
```

Keep the existing Place properties and add or update only these fields. `location` is not a link to a different Place in this context. On a Place note it can be Leaflet's coordinate list; on an NPC or Party Member note, the separate `location` property instead records the character's last known location as described in Chapter 5. Do not replace a person's location link with map coordinates.

If the property editor represents the coordinates as a list, confirm the underlying YAML is a list of two numbers, rather than one quoted string such as `"[320, 670]"`. Do not use a guessed pair or set `[0, 0]` as a placeholder for a location whose position is unknown.

The note-based pin is linked to its originating note. Change the coordinates or the `mapmarker` property in the Place note to maintain this kind of pin. The pin is not an independently draggable manual marker; modifying its source is the appropriate way to move it. In the installed Leaflet version, a note may also have multiple coordinates, but using a single pair for a primary map is the simplest supported convention. A single pair should not be reused across maps with unrelated geometry.

### Method B — Manually placed Leaflet markers

A manual marker is appropriate when you want to place a point directly on a particular map or when a Place already has a pin maintained through the map interface.

1. Open the rendered map. On desktop, right-click a blank point on the map and choose the desired marker type from Leaflet's marker menu.
2. Right-click the created marker and choose **Edit Marker** (double-clicking a mutable marker also opens its editor in the installed version).
3. Select the appropriate **Marker Type**, and use **Note to Open** to choose the existing Place note. Prefer the correct full path when names are ambiguous.
4. Optionally add a short description, then save the marker in the editor.
5. Verify that activating the marker opens the intended note. Move a mutable marker by dragging it to the corrected position, or use its edit menu to change its details.

If the place is already recorded, link the marker to that record instead of creating a duplicate Place. You can also leave a marker without a linked note when it is a temporary point of interest, but a lasting discovery deserves its own Place record when appropriate.

The manually placed marker is stored in Leaflet's own saved map data (in the supplied vault, `.obsidian/plugins/obsidian-leaflet-plugin/data.json`). It is associated with the map's ID, not written automatically into the Place's `location` property. Linking it to a Place does not automatically set that Place's `map` property, either. Maintain that link separately if you want the Place Overview to identify its primary map.

> [!tip] Avoid duplicate pins
> Do not maintain a manual pin and an automatic note-based pin at the same position unless you intend to show both. Switching to Assigned Places or All World Places can expose an existing note-based pin alongside a manual marker. Inspect their sources before deleting anything. Removing an individual manual marker from the map is different from deleting the Place note.

↑ [[#Chapter 8 — Maps, Images, and Assets|Back to top]]

## 6. Practical walkthrough — Mapping Briarford

Continue the fictional example from Chapters 5 and 6. You already have Northmarch, Briarford, Lantern Hall, Mira Vale, and the Lantern Guild. Now you can give those places a visual context.

The artwork and distances below are illustrative. Substitute your own images and measured values; this chapter does not install fictional map artwork or create campaign records for you.

### Step 1 — Create the regional map

Import an image named `Northmarch Map.png` into your assets. From the Campaign Dashboard, create **Northmarch Map**. In Map Setup, choose that image, enter its actual width and height, and calibrate it if a known scale is available. Set Marker Discovery to **Assigned Places** and apply the settings.

**Expected:** A zoomable regional map appears in its note, and the dashboard's Maps table lists Northmarch Map. The placeholder image is replaced, and the zoom limits are appropriate for the artwork.

### Step 2 — Add Briarford to the regional map

Open the existing Briarford Place note. Link `map` to Northmarch Map, set its marker category to Settlement, and use a coordinate pair measured on that map for a note-based pin. Alternatively, link a manual Settlement marker to Briarford using Method B and keep its map association in the Place note.

**Expected:** The map contains a marker that opens Briarford. The Place note continues to list Northmarch as its `parentLocation`; its geographic relationship has not been replaced by the map link.

### Step 3 — Create a more detailed map of the town

Return to the Campaign Dashboard and create **Briarford Map**. Use a town image with its own dimensions, scale, and zoom settings. It may use feet instead of miles. Assign Lantern Hall to that Map note and add a Landmark marker using coordinates taken from the town map.

Keep both maps in the same world Maps folder. The regional map shows Briarford as a settlement, while the town map shows Lantern Hall as a building. The Place note's `parentLocation` remains Briarford.

**Expected:** Both maps appear on the campaign dashboard, and each presents the level of detail appropriate to its image. Assigned Places mode does not collect regional coordinates merely because their Place notes live in the same world folder. Keep ordinary links to other maps in prose where useful, but remember that backlink discovery may also collect note-based pins from those links. If a Place already has coordinates on another map, link to that Place from the second Map note instead of creating an incoming link to the second map from the Place.

### Step 4 — Add narrative context

In the town map's **Map Notes** section, add a brief explanation of the map and what it depicts. Link to Lantern Hall and other relevant notes as appropriate. On the town Map note, add a link to Briarford itself if useful. If Briarford has regional coordinates, avoid adding a reverse link from Briarford to the town Map unless you have accounted for the resulting backlink-based marker discovery.

If a party uncovers the midnight ward during a session, record that discovery in the journal and associated Mystery. Add a new Place and marker only if the ward represents a meaningful location. The map is a navigation aid, not a replacement for the chronological record of discovery.

### Step 5 — Test the connections

Open the Campaign Dashboard, the two Map notes, and the Place notes for Briarford and Lantern Hall. Check that each marker opens the correct note. If a scale is established, use Leaflet's distance measurement to compare two known points. In the installed desktop version, Alt-click can start a measurement; move to the destination to inspect the distance and click normally to finish. Shift-click also supports measurement and constrains the segment horizontally or vertically. Do not mistake the measured straight line for the actual road journey.

Confirm that Briarford still shows Lantern Hall under **Locations Within**, and that the Lantern Guild's headquarters relation remains intact. Moving a marker should not alter the underlying worldbuilding records unless you deliberately change their properties.

↑ [[#Chapter 8 — Maps, Images, and Assets|Back to top]]

## 7. Portraits, illustrations, and other embedded images

There are two common ways to use images in a note: link one through a designated image property to support an automatic display, or embed an image at a particular point in the note's body. They are independent.

### Image properties by record type

| Record | Property | Current behavior |
|---|---|---|
| NPC | `portrait` | The NPC Overview resolves and displays the portrait automatically; its renderer fits the image within a maximum height of 260px. |
| Party Member | `image` | Supplies the optional thumbnail in the Campaign Dashboard's Party table. The current Party Member template does not automatically insert this image into its own overview. |
| Place | `image` | Displays in the Place Overview and may be used as a dashboard thumbnail. |
| Organization | `image` | Displays in the Organization Overview and may be used as a dashboard thumbnail. |
| Map | `mapImage` | Used by Apply Map Settings to select the Leaflet background image. |
| Campaign | `banner` | Used for the campaign's top-of-note banner and creation-time inheritance into certain notes. |

An existing character note may already have a manually embedded portrait inside its overview. That does not mean new Party Member notes automatically inherit a portrait renderer. If you want a portrait there, add a body embed inside the infobox, and separately set `image` for the dashboard thumbnail. The two can point to the same asset. Do not rename an NPC's `portrait` property to `image` just to match the Party Member format.

For Mira Vale, for example, set this property in her NPC note (assuming the file exists):

```yaml
portrait: "[[z_Assets/The Lantern Road/Mira Vale Portrait.png]]"
```

For the Lantern Guild emblem, use the Organization note's `image` field:

```yaml
image: "[[z_Assets/The Lantern Road/Lantern Guild Emblem.png]]"
```

Use a resolvable internal link to the asset. The quoted wikilink format is useful when editing YAML directly. The illustration examples reference fictional filenames, not additional files supplied with the vault. If the image does not exist, do not fill the property with a broken placeholder.

### Embedding an image in the body of a note

A regular internal link opens the file. An embed renders the file within the text. Add `!` before the wikilink to embed it:

```markdown
[[z_Assets/The Lantern Road/Mira Vale Portrait.png]]
![[z_Assets/The Lantern Road/Mira Vale Portrait.png]]
![[z_Assets/The Lantern Road/Mira Vale Portrait.png|240]]
```

The first line is an ordinary link. The second displays the image. The third requests a width of 240 pixels without resizing the original file. In the active theme the available reading width may further constrain its appearance.

For a Party Member with an image property, this is an example of adding an embed inside the existing overview. Insert the image lines below the existing callout header, retaining all its existing fields and their rendering code:

```markdown
> [!fas-infobox] ✧ Party Member Overview
> ![[z_Assets/The Lantern Road/Hero Portrait.png|240]]
>
```

Do not replace the rest of the infobox. The `>` prefix places the embed inside the callout, and the prefixed blank line separates it from the first field. If the image is changed later, check both this embed and the `image` property if they are intended to remain in sync.

### Image appearance controls

The bundled **S - Images Adjustments** CSS snippet provides additional image presentation conventions. Basic Obsidian embeds and numeric widths are the simplest starting point. If you want more control, the following width and height flags are supported by the snippet through image embed alt text; they are theme/snippet-dependent, not a general Markdown standard.

| Width flag | Height counterpart | Nominal desktop size |
|---|---|---:|
| `wmicro` | `hmicro` | 70 px |
| `wtiny` | `htiny` | 100 px |
| `wsmall` | `hsmall` | 200 px |
| `ws-med` | `hs-med` | 300 px |
| `wm-sm` | `hm-sm` | 400 px |
| `wmed` | `hmed` | 500 px |
| `wm-tl` | `hm-tl` | 600 px |
| `wtall` | `htall` | 700 px |
| `wfull` | `hfull` | 100% |

For example:

```markdown
![[z_Assets/The Lantern Road/Mira Vale Portrait.png|wsmall]]
![[z_Assets/The Lantern Road/Briarford Town Map.png|wfull]]
```

The snippet also supports a `relative` flag combined with a size flag (for example `relative wmed`, corresponding to 60% width). Mobile and popover sizes differ from desktop reading sizes. The `cover` / `cvr` flags request cover-style fitting, which can crop an image if a fixed display area is imposed. Check the result in Reading view, and use an ordinary numeric width if a styling flag does not render as expected. These flags do not change the actual attachment file or the measurement scale of a Leaflet map.

If you only need to illustrate one scene in a Session Journal, embed the image beside the relevant Log entry rather than giving every associated note a new copy. A concise caption or surrounding prose can explain what the image represents and when it was obtained.

↑ [[#Chapter 8 — Maps, Images, and Assets|Back to top]]

## 8. Campaign banners and inheritance

The Campaign Dashboard begins with the default artwork `z_Assets/System/RPG Group.jpg`. Pixel Banner (listed under the plugin ID `pexels-banner` in the configuration) uses the `banner` property to display artwork at the top of notes. The campaign's decorative header and the journal's ornamental title frame are separate presentation elements.

### Set a campaign banner

1. Import a suitable landscape-oriented image into `z_Assets`.
2. Open the main Campaign Dashboard and reveal its note properties, or switch to Source mode if the banner fields are hidden in the default interface.
3. Replace its `banner` value with the vault-relative path to the intended image.
4. Reopen the note in Reading view to check the result.

For example:

```yaml
banner: "z_Assets/The Lantern Road/Campaign Banner.jpg"
```

The framework's existing default banner and the inheritance script use a plain vault-relative path string. Follow that format rather than adding an image embed (`![[...]]`) in the property. Do not change `world`, `campaign`, or any other properties simply to change the artwork.

When customizing the banner, remember that a wide header may crop an image differently on different displays. Artwork with its main subject toward the middle and some space near the edges tends to be easier to use. Adjust the presentation rather than permanently cropping a shared original just to suit one note.

### What inherits the campaign banner?

The framework calls the campaign banner helper in the normal Session Journal, Quest, and Mystery templates. When one of these notes is created, the helper looks up the main campaign note and reads its `banner` string.

| Campaign banner at creation time | Result in a newly generated supported note |
|---|---|
| Default RPG Group artwork | No inherited banner properties are inserted by the helper. |
| Blank or unavailable | No inherited banner properties are inserted. |
| Custom path string | The path is copied into `banner` along with `banner-height: 380` and `content-start-position: 380`. |

The helper checks whether the default path is being used and normalizes slash direction for that comparison. Use the exact default path if you want the standard suppression behavior. It does not verify that the selected banner actually resolves to an existing image, so a mistaken path can still be inherited.

**Inheritance is performed at creation time.** Changing the Campaign Dashboard banner will influence newly created supported notes, but it does not rewrite existing Session Journals, Quests, or Mysteries. If you want an older note to display the new banner, edit its own properties. Likewise, deleting a banner from the campaign does not remove copies of its path already saved in other notes.

The Session 0 template does not invoke this banner helper. It has an independent ornamental frame in the body. The Quest Board has its own default Quest Board image, and Place, NPC, and Organization image properties are not campaign banner inheritance fields.

### Optional note-level banner controls

The installed banner configuration recognizes the following property names. They can be used on a note that actually has a banner.

| Property | Purpose |
|---|---|
| `banner` | The selected image path. |
| `banner-height` | Requested banner height in pixels. |
| `banner-x`, `banner-y` | Adjust horizontal and vertical positioning of the image. The configured global defaults are 50 and 60. |
| `banner-fade` | Adjust the banner's fading effect, relative to the plugin's configured behavior. |
| `content-start` | The configured plugin field for content start position. |

The supplied global plugin settings have a height of 350, content start position of 355, and fade of -40. Adjust these only if you intend to affect the relevant notes. Prefer the plugin's visual positioning controls or a per-note adjustment when available. The inheritance helper currently writes `content-start-position`, whereas the plugin's configured custom content-start field is `content-start`. If adjusting spacing, check which field is honored by your installed version and configuration; do not assume that the generated property necessarily overrides the global position. This documentation does not change either the helper or the plugin settings.

In Session Journals, a separate HTML frame and CSS snippets style the title. Depending on the theme and view mode, that frame and an inherited banner may overlap or move when editing. Check Reading view first. You do not need to remove a valid journal's title markup just because Live Preview positions it differently.

> [!note] The archive's decorative resources
> `z_Assets/System/Medieval-Banner.png` is used for the ornamental session title frame. The default campaign image, the placeholder map, and the Quest Board image are also shared system resources. Leave them in their expected paths unless intentionally maintaining the framework. A custom campaign image belongs in your own assets rather than overwriting the shared default.

↑ [[#Chapter 8 — Maps, Images, and Assets|Back to top]]

## 9. Maintaining assets and maps as the campaign grows

A well-organized visual archive should remain usable long after the initial adventure. The following are recommended habits rather than required metadata rules.

- Store a single authoritative copy of each commonly reused image, with a meaningful filename and stable path.
- Keep map dimensions, measurement scale, and marker positions together as a coordinated setup. Preserve the original map file before destructive resizing or conversion.
- When using an updated map image, verify whether the artwork has shifted, been cropped, or been rescaled. Even unchanged dimensions do not guarantee unchanged geography.
- Prefer replacing a marker's association or moving it to its correct location over creating a duplicate Place note.
- Keep marker categories informative, not speculative. A blank position or note that says the location is uncertain is better than an invented coordinate.
- Do not treat a hidden marker, discovery mode, or decorative image as spoiler protection. Use appropriate separation of player-facing and private material when sharing your notes or maps.
- Keep a backup of the relevant image files and the associated Map notes. If relying on manual pins, include the Leaflet plugin's saved marker data as well; the Markdown notes alone may not preserve those markers.
- Use smaller copies of illustrations where file size becomes troublesome, but preserve the detail required to read labels and distinguish locations on maps. For imported artwork, keep attribution or source information when appropriate and respect the creator's sharing permissions.

The image converter's optional conversion and resizing presets can reduce storage for ordinary illustrations. The supplied default preserves the image format and dimensions. Changing an image's display width using an embed is non-destructive; converting or resizing the file itself can change the pixels that a map depends upon. Avoid applying bulk image conversion to a calibrated map collection without checking its consequences.

↑ [[#Chapter 8 — Maps, Images, and Assets|Back to top]]

## 10. Troubleshooting

For stale automatic lists, first reload or reopen the affected note. If that does not help, fully restart Obsidian, then inspect the relevant properties, links, folders, and query. Avoid rewriting working code just because a display has not refreshed.

For maps, also distinguish the note's saved properties from the currently rendered map block and the plugin's saved marker data.

| Symptom | What to check |
|---|---|
| New Map creates an unexpected note or fails | Start from the main Campaign Dashboard. Check its world property, the name entered, and whether that Map note already exists. Confirm the QuickAdd and Templater commands are available. |
| The map is missing from the Campaign Dashboard | Reload the dashboard, restart if needed, and verify `type: Map`, the world Maps folder, and the singular `campaign` or list `campaigns` association. |
| The placeholder map is still visible | Choose an existing asset in Map Image and click Apply Map Settings. Check that `mapImage` resolves and the image setting in the Leaflet block changed. |
| Apply Map Settings reports a missing or invalid value | Complete explicit Map Setup dimensions, scale values, viewport height, zoom increment, zoom limits, unit and marker mode. Use numbers rather than strings containing units. Ensure default zoom lies within minimum and maximum. Do not apply template defaults to a legacy calibrated map. |
| Applying settings appears to do nothing | Confirm the active note is a Map and has a `leaflet` block. Let the property change save, then apply again. Reopen the note; the command may report that settings are already up to date. |
| The map is stretched, clipped, or poorly centered | Check the original image dimensions and generated bounds/center. Adjust the viewport or zoom separately. Do not use the rendered size as the actual image size. |
| Distances are far too large or small | Recheck the known distance and measured pixel length, unit choice, and whether the original file was resized. Apply settings again. If no reliable scale exists, treat measurements as approximate or unknown. |
| A Place is linked to the map but has no marker | A link alone is not a position. Add a valid numeric coordinate list to the Place and enable the matching discovery mode, or create a linked manual marker. Check Leaflet's marker category filters and zoom. |
| Pins appear from the wrong region | Check discovery mode, incoming links, and whether those notes' coordinates belong to this image. All World Places may collect pins from other maps. |
| A marker does not move or cannot be edited | It may come from note properties or the code block rather than the map interface. Edit the originating coordinate data instead. |
| A marker opens the wrong note | Check its target, especially where multiple Places have the same basename. Use a full path to disambiguate. |
| Two markers appear at the same position | Check for both a manual pin and a discovered note-based pin. Preserve the intended one; do not delete the Place just to remove a duplicate display. |
| Manual markers disappear after renaming or replacing an image | Check the map ID, image/layer path, and Leaflet's saved map data. Restore the original references or deliberately transfer/reposition the affected markers. Do not wipe the plugin's data file. |
| New Place from a Map fails | The map must have a valid `world` and singular `campaign` property. Create from the campaign dashboard if an older map only has a list of campaigns. |
| An older map has no Map Setup callout | Older notes may use direct Leaflet code and saved marker data. Keep their existing IDs, geometry, and pins intact. Use the current template for new maps; do not paste it over a working older map. |
| NPC portrait or Place/Organization image is absent | Check `portrait` for NPCs and `image` for Places/Organizations. Confirm the asset path resolves, reload the note, then restart if necessary. |
| Party thumbnail exists but the character overview has no portrait | The template uses `image` for dashboard display but does not generate an image embed in the overview. Add a body embed if wanted. |
| Image embeds display their markup instead of artwork | Confirm the embed uses `![[...]]` and the asset exists. Check the current editing mode and any enclosing code block. |
| Image size flags do not work | Check Reading view and the enabled S - Images Adjustments snippet. Try a normal numeric width as a fallback. |
| A new Quest, Mystery, or Journal does not inherit a banner | Check whether the campaign used the exact default image, whether the custom `banner` is a valid path string, and whether the intended note type calls the helper. Existing notes do not update automatically. |
| Banner overlaps the journal's title or differs in edit mode | Check Reading view, the banner plugin settings, the note's own banner fields, and the note-hero/banner-overlay snippets. The ornamental frame is separate from the banner image. |
| Images or pins break after moving the vault | Verify that all required assets were copied, and that the relative paths, Map IDs, and saved Leaflet marker data are still present. |

↑ [[#Chapter 8 — Maps, Images, and Assets|Back to top]]

## A short practice checklist

- [ ] Import a map image without changing its original dimensions.
- [ ] Create a Map note from the Campaign Dashboard and verify its campaign association.
- [ ] Enter the image dimensions, select the image, and apply Map Settings.
- [ ] Calibrate a known distance and verify a measurement (or record that scale is unknown).
- [ ] Connect an existing Place to the map and create one note-based marker.
- [ ] Create and edit one manual marker, and check that it opens the correct record.
- [ ] Understand how Assigned Places, All World Places, and Manual Only differ before changing modes on a populated map.
- [ ] Add a portrait to an NPC and an illustration to a Place or Organization.
- [ ] Set a Party Member's image property and add an overview embed if desired.
- [ ] Test a custom campaign banner on a newly created supported note, then confirm an existing journal does not change automatically.
- [ ] Verify that the original Place hierarchy, linked relationships, and journal history remain intact.

> [!note] A final word from the archive
> Should you discover that a mountain has moved thirty miles overnight, first check the map's scale. Only after that should you contact the appropriate deity.

**Previous:** [[z_Documentation/07 - Session Journals and Character References|Session Journals and Character References]]  
**Next:** [[z_Documentation/09 - DM Screen and the Wanderer's Guide|DM Screen and the Wanderer's Guide]]  
**Return:** [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]

**↑ [[#Chapter 8 — Maps, Images, and Assets|Back to top]]**
