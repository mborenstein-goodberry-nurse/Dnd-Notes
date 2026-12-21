# Stage 9 — Pass 0: Canonical Transcript Renumbering

**Prepared:** December 21, 2026. **Status:** Prepared; owner local preflight, application, Live Review and Git checkpoint pending.

> [!important] Restricted reconstruction archive
> Preserve original evidence identifiers, transcripts and knowledge boundaries. This is a source-location checkpoint, not new substantive review.

## Scope and rationale

- Approved Phase 2 evidence crosswalk maps legacy S91–94 to canonical S87–90. The later Session 91 folder also holds genuine December 18 live main and supplemental recordings, so only the six exact historical recording pairs are moved.
- Rename only the session number in each filename and relocate the historical pairs to the adjacent `Sessions 87-90` folder. Keep original source title spelling (including Crack a Lackin), parts, transcription timestamps, file extensions and bytes.
- No changes to Batch A/B/C recording filenames, actual live S91, original archived journal sources, other campaigns, primary campaign records, configuration or Git history.
- Earlier references explicitly using legacy numbering remain valid historical citations through this crosswalk. The Stage 1 Campaign Inventory is immutable; its original path/CRC rows are retained with a cross-reference. Exact current source references in Batch 26/27 are corrected; older legacy shorthand and evidence line ranges retain their original meaning.

## Verified source mapping

Old folder: `Reconstruction/Sands of Desolation/Sources/Session Transcripts/Session 91 Onwards`
New folder: `Reconstruction/Sands of Desolation/Sources/Session Transcripts/Sessions 87-90`

| Canonical | Legacy | Original filename (paired .txt/.srt) | Current filename (paired .txt/.srt) |
| --- | --- | --- | --- |
| S87 | S91 | `Session 91 Part 1 (transcribed on 21-Nov-2026 00-02-59)` | `Session 87 Part 1 (transcribed on 21-Nov-2026 00-02-59)` |
| S87 | S91 | `Session 91 Part 2 (transcribed on 21-Nov-2026 00-04-08)` | `Session 87 Part 2 (transcribed on 21-Nov-2026 00-04-08)` |
| S87 | S91 | `Session 91 Part 3 (transcribed on 21-Nov-2026 00-53-34)` | `Session 87 Part 3 (transcribed on 21-Nov-2026 00-53-34)` |
| S88 | S92 | `Session 92 (transcribed on 21-Nov-2026 01-45-20)` | `Session 88 (transcribed on 21-Nov-2026 01-45-20)` |
| S89 | S93 | `SOD Session 93 Crack a Lackin (transcribed on 04-Dec-2026 23-47-12)` | `SOD Session 89 Crack a Lackin (transcribed on 04-Dec-2026 23-47-12)` |
| S90 | S94 | `SOD Session 94 Experimental Gloryholes (transcribed on 12-Dec-2026 00-04-19)` | `SOD Session 90 Experimental Gloryholes (transcribed on 12-Dec-2026 00-04-19)` |

## Exact file integrity manifest

| Original path (relative to old folder) | Current path (relative to new folder) | SHA-256 in intake (exact bytes) |
| --- | --- | --- |
| `Session 91 Part 1 (transcribed on 21-Nov-2026 00-02-59).txt` | `Session 87 Part 1 (transcribed on 21-Nov-2026 00-02-59).txt` | `7a1e8381652b8218d934fb140be009933adace1fc0ddaa239aac540f52191b3c` |
| `Session 91 Part 1 (transcribed on 21-Nov-2026 00-02-59).srt` | `Session 87 Part 1 (transcribed on 21-Nov-2026 00-02-59).srt` | `dc82354d38a1cb26df0951ecb6653a7f4bb4681d08809de9ae4b18d57dc95fac` |
| `Session 91 Part 2 (transcribed on 21-Nov-2026 00-04-08).txt` | `Session 87 Part 2 (transcribed on 21-Nov-2026 00-04-08).txt` | `75dc04f17a8874e0c6bf69f10abf04f779b8c6acf0eaa63e493131bdd207d61e` |
| `Session 91 Part 2 (transcribed on 21-Nov-2026 00-04-08).srt` | `Session 87 Part 2 (transcribed on 21-Nov-2026 00-04-08).srt` | `e49e398d9ea419d21c8f2a018c970cab4b3bba5d4a44b3ff3c3e7c9bcc67b5e9` |
| `Session 91 Part 3 (transcribed on 21-Nov-2026 00-53-34).txt` | `Session 87 Part 3 (transcribed on 21-Nov-2026 00-53-34).txt` | `a943e98c31d8010eb9331363fb1688558546ae7a5e10b7637a576b67320fd7ea` |
| `Session 91 Part 3 (transcribed on 21-Nov-2026 00-53-34).srt` | `Session 87 Part 3 (transcribed on 21-Nov-2026 00-53-34).srt` | `90f23838a14da4e44614d4401a40bc7069a6975327edbc72d1385bdcea801927` |
| `Session 92 (transcribed on 21-Nov-2026 01-45-20).txt` | `Session 88 (transcribed on 21-Nov-2026 01-45-20).txt` | `0f8160dee76b1ef5476b2da0da3418b6d11eccb8fcda1f2a9baa90478bb2cdf8` |
| `Session 92 (transcribed on 21-Nov-2026 01-45-20).srt` | `Session 88 (transcribed on 21-Nov-2026 01-45-20).srt` | `4a156cf6ffde6047c566bdd37ce09edb7dd20e35ec2cabfc234ad888b4bb6ca0` |
| `SOD Session 93 Crack a Lackin (transcribed on 04-Dec-2026 23-47-12).txt` | `SOD Session 89 Crack a Lackin (transcribed on 04-Dec-2026 23-47-12).txt` | `f4764b105a149b11f05725555bc599d4be771454a77ea7f553cd1bcebc9befa8` |
| `SOD Session 93 Crack a Lackin (transcribed on 04-Dec-2026 23-47-12).srt` | `SOD Session 89 Crack a Lackin (transcribed on 04-Dec-2026 23-47-12).srt` | `3d1a3e375b2abae3fa87e7e3a5bc706c2d0499e9affd330f67f4d0f9abca8092` |
| `SOD Session 94 Experimental Gloryholes (transcribed on 12-Dec-2026 00-04-19).txt` | `SOD Session 90 Experimental Gloryholes (transcribed on 12-Dec-2026 00-04-19).txt` | `d0b72490ff162b598fc6d0ced64bc9e1670e374d75b36390a887b1d6b7f793c6` |
| `SOD Session 94 Experimental Gloryholes (transcribed on 12-Dec-2026 00-04-19).srt` | `SOD Session 90 Experimental Gloryholes (transcribed on 12-Dec-2026 00-04-19).srt` | `c9f4573ac613ecbff1a80c680442cc7fa6c0bffb0ab733ee07581828a6cd9290` |

## Live Review checklist

1. Preflight on a clean SOD-Migration branch; only the explicit 12 historical sources are selected and all destinations are absent.
2. After application, the six TXT/SRT pairs appear under Sessions 87-90; all prior locations are absent; byte hashes match their actual pre-move local files.
3. Actual Session 91 main and supplemental pairs remain in Session 91 Onwards and their hashes are unchanged.
4. Batch 26/27 references, historical inventory and evidence crosswalk resolve the new locations while keeping original provenance.
5. Review the exact change list; no unrelated files, original archives, campaign narrative, quest/mystery statuses or configuration changes.
6. Commit on SOD-Migration only; then begin formal technical audit Pass 1. Production remains untouched.

## Static validation and limitations

The 2,889-file supplied archive contained the twelve historical source paths and the four protected live transcript files. All destination paths are new and unique case-insensitively. Every historical TXT/SRT pair has identical content to its original in the simulated patch. Documentation payload is restricted to the listed reference/roadmap files. Earlier source references in the immutable inventory and legacy evidence ledger are intentionally preserved. The local Windows script must still be run and verified by the owner; no access to the actual Windows worktree or Obsidian rendering. The script accepts exact or LF-normalized baseline hashes for text, but verifies moved local source bytes against the exact pre-move hash.

See [[SOD_Phase_2_Master_Session_Evidence_Crosswalk]], [[Campaign Inventory]], [[Live Session Integration - Pass 4 Validation Record]].

## Owner local validation — December 21, 2026

Owner screenshots confirm green preflight and application PASS, twelve historical transcript files moved byte-exact, four live S91 recordings unchanged, nine documentation files verified, and staged Git status showing eight modifications, one new review note and twelve renames (21 expected changes). Owner accepted and proceeded to Pass 1. Exact committed HEAD was not supplied; Pass 1 requires a clean worktree and matching Pass 0 document baseline before applying.
