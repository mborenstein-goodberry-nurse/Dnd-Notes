# Stage 9 — Pass 3: Maps, Images & Visual Integrity

**December 21, 2026.** All ten decisions owner-approved. Application, local Live Review, controlled plugin tests and Git checkpoint pending.

## Approved scope

1. All original artwork and duplicate image pairs preserved; no asset deletion, renaming or conversion.
2. Ten ambiguous image embeds qualified from visual evidence and journal context.
3. BNB Session 89 schematic attachment remains unverified and unchanged. Remove two missing demonstration images only from Hollow Mountain Session 1.
4. Seventeen legacy banner paths corrected to System; all appearance properties unchanged.
5. Khoros Map and Place remain distinct; qualify Place heading.
6. Use the existing Adamarte map artwork without changing coordinate extent, ID, zoom or marker configuration.
7. New Map template selected image, exact self-path and pixels option; exact new Place primary map paths; explicit map configuration required before applying so legacy notes cannot receive default geometry accidentally.
8. Preserve SOD maps, portraits and original artwork.
9. Existing S56 and standardized dashboard separators verified statically; no SOD formatting rewrite.
10. Synchronize Handbook and review registers.

## Scope manifest

| Category | Existing paths |
| --- | ---: |
| Journal images | 3 |
| Example embeds | 1 |
| Banner paths | 17 |
| Map / place | 1 |
| Adamarte map | 1 |
| Map templates and scripts | 3 |
| Documentation | 9 |

Some paths may receive more than one change. Exact byte hashes are in the external manifest.

### Context-verified journal artwork

- What is... brunch....md: `image-2.png` → `z_Assets/Adamarte and Adventurers/image-2.png`
- What is... brunch....md: `image-3.png` → `z_Assets/Adamarte and Adventurers/image-3.png`
- What is... brunch....md: `image-4.png` → `z_Assets/Adamarte and Adventurers/image-4.png`
- What is... brunch....md: `image-5.png` → `z_Assets/Adamarte and Adventurers/image-5.png`
- Session 97.md: `image.png` → `z_Assets/image.png`
- Session 97.md: `image-1.png` → `z_Assets/image-1.png`
- Session 97.md: `image-2.png` → `z_Assets/image-2.png`
- Session 97.md: `image-3.png` → `z_Assets/image-3.png`
- Session 97.md: `image-4.png` → `z_Assets/image-4.png`
- Session 98.md: `image-5.png` → `z_Assets/image-5.png`


### Live Review checklist

- Adamarte What is... brunch....: four intended portraits; BNB Sessions 97–98: rules screenshots and hand-drawn map.
- Hollow Mountain Session 1: missing sample embeds gone; substantive log retained. BNB Too Many Jars of Life Essence remains a deferred image issue.
- Check an old Adamarte journal banner and Hollow Mountain or Privy Privateers banner.
- Open Khoros Place and Map separately; confirm the heading and map artwork. Open Adamarte and Adventurers Map; confirm existing coordinate extent and marker display.
- Open the Astodan world map, a known NPC portrait and S56 journal; all preserved byte-exact (including S91 journal and Arthur quest).
- In a disposable copy using normal Obsidian configuration, create a map; check the selected template artwork, assigned discovery path and pixels option. Create a Place from the map. Try assigned, manual and all modes; ensure the map ID and custom/manual markers survive. Try applying settings to a legacy map with no Map Setup properties: reject without writing. Do not run Apply Map Settings on the real Astodan map.
- Review Handbook/Technical Vault Audit Register and Git changes. Commit manually after spot checks.

Verification: 27 mock cases passed (12 actual map inputs with nine modern settings idempotency checks and three legacy refusals, generated map and parsed YAML, three discovery modes with preserved custom marker line, nine invalid/concurrent-write rejection cases, two Place creation contexts). Full static rescan: 13 active link candidates removed, no new active link candidates (one changed fictional Handbook example); no invalid legacy banner paths; no duplicate session or quest numbers; 2,891 visible files.

Static source, decoded image structure and mock plugin tests cannot establish actual runtime rendering or existing Leaflet plugin-managed markers. The intake excludes .obsidian. Preserve local configuration; carry outstanding controlled runtime tests to Pass 4. No asset bytes, source evidence, primary story content, Production or plugin configuration are changed.

See [[Technical Vault Audit Register]], [[Stage 9 - Pass 2 Review]], [[Master Review Register]].

## Owner checkpoint — December 21, 2026

Owner provided green preflight and application (34 modified, one new, zero deletions, 15 protected records and 214 original assets unchanged), approved live spot checks and confirmed Git commit. Fresh final Migration export reconciled to the entire expected post-Pass 3 visible tree. See [[Stage 9 - Pass 4 Review]].
