# Stage 9 — Pass 2: Metadata, Templates & Handbook Compliance

**December 21, 2026.** All ten decisions owner-approved; local application, Live Review, controlled note-creation tests and Git checkpoint pending.

## Approved scope

1. Preserve existing valid metadata and optional/qualified exceptions.
2. Remove 79 legacy 0/0/0 calendar mappings; no invented dates.
3. Standardize Necropolis Elemental Crystal Fragment (attunement working default false, true requirement unknown); Castle Ravenbrook empty typo removed.
4. Add 48 missing editable alias controls; initialize Vehicle template transport fields and aliases.
5. Preserve raw QuickAdd prompts as safely serialized YAML, quote generated campaign/world/calendar text.
6. Validate integer calendar dates (year zero or negative permitted; month nonnegative, day positive); existing missing calendar guard retained.
7. Normal generation next whole number, capture once for filename/metadata/footer; ignore invalid numerical values. Existing numbering unchanged.
8. SOD-only optional empty party field for generated PC and normal journal; no automatic assignment or historical changes.
9. Delete the two unused generated notes, owner approved; preserve historical mechanical inventory as text.
10. Synchronize Handbook, tracking standards and audit register.

## Scope manifest

| Category | Existing paths |
| --- | ---: |
| Calendar placeholders | 79 |
| Item and typo | 2 |
| Aliases | 49 |
| Template YAML safety | 17 |
| Calendar guards | 3 |
| Numbering | 4 |
| SOD party tracking | 2 |
| Documentation | 16 |

Some paths receive multiple technical changes. Exact distinct payload paths and byte hashes are in the external package manifest.

### Approved removals

- `Campaigns/Sands of Desolation/Other/New Generic Note.md` — empty scaffold; intake SHA-256 `2e709dcfc6c3234f7a2f33f6f9381fe176284422efc3ea09643d17ec07f52483`.
- `Campaigns/Adamarte and Adventurers/Other/Significant Item.md` — empty scaffold; intake SHA-256 `fddd64b1dde3368690fe6dd7117de864eb25139871fa726eb2d0f63fbe782fb2`.

## Live Review checklist

1. Existing metadata: inspect a previously reviewed SOD character and quest; no substantive difference.
2. Calendar placeholders: compare an early SOD journal and recent S91. Early unknown gameDate stays unknown; S91 valid fc-date preserved.
3. Item and aliases: Crystal fragment toggle and unknown qualifier; Castle Ravenbrook aliases; Demon Royale; a non-SOD Place and PC; Aceso Aid aliases.
4. **Controlled tests (disposable test context):** create a Mystery with colon/hash punctuation and a PC player name containing double quotes using the existing QuickAdd macros; verify Properties and no malformed YAML. Remove test notes after checking. Do not share private lore in test records.
5. Calendar and numbering: in a disposable test campaign, check Session 0/Quest when calendar not configured; normal journal requires calendar. After a fractional test journal 2.5, normal creation should return 3 with Previous Session referring to 2 when present. No renumbering real notes. In real SOD next planned journal remains 92, quest 32.
6. SOD-specific new PC and normal journal initialize empty party (verify in isolated test copy of SOD); non-SOD notes do not get party. No assignment in templates.
7. Confirm both unused notes removed; archived evidence inventory retained.
8. Handbook, Technical Vault Audit Register and verified package changes; no unrelated paths; commit on clean SOD-Migration after removing any test notes.

Static simulations cannot prove actual QuickAdd, Templater, Calendarium or Meta Bind runtime behavior; controlled owner tests and Pass 4 are still required. No configuration or Production edits.

See [[Technical Vault Audit Register]], [[Stage 9 - Pass 1 Review]], [[Master Review Register]].

## Owner checkpoint — December 21, 2026

Owner supplied green Windows preflight/application output (165 modifications, one addition, two approved deletions; both protected records unchanged), approved Live Review spot checks and confirmed Git commit. Controlled runtime creation tests retained for Pass 4. [[Stage 9 - Pass 3 Review]].
