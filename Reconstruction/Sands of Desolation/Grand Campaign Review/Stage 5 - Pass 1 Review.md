# Stage 5 — Pass 1: Mechanical Inventory & Standards

> [!warning] Restricted review workspace
> Contains audit references and potentially private player/DM evidence. Keep in the excluded Reconstruction folder; this is not a player-facing reference. Collapsed callouts alone do not enforce access control.

**Owner approval:** December 19, 2026; all eleven decisions approved without additional comments.
**Historical boundary:** canonical Session 90 / legacy Session 94 (December 11).
**Implementation:** documentation-only overlay; owner Live Review pending.

## Approved decisions

| # | Decision | Owner disposition | Implementation / later-pass obligation |
| ---: | --- | --- | --- |
| 1 | Inventory and continuity tracking | Approve | Stable MC inventory initialized; future passes disposition each row and append new discoveries. |
| 2 | Campaign-specific items versus shared rules | Approve | Separate individual histories from reusable rules; qualify ambiguous links and never use a generic item as proof of individual powers. |
| 3 | Standardized item infobox | Approve | Type, rarity, attunement, aliases, summary, features/abilities and history; existing campaign Item template alignment during a later pass, no current template change. |
| 4 | Classification, rarity and unknown properties | Approve | Keep unverified properties unset; review questionable categories and metadata conflicts individually. |
| 5 | Attunement and property certainty | Approve | Required, not required and unknown; distinguish requirement from character's actual attunement. |
| 6 | Inventory, custody and shared resources | Approve | Separate acquisition, custody, expenditure, destruction and inferred quantities; no new automation. |
| 7 | Evolving items and new records | Approve | Retain historical forms and chain of custody; meaningful independent notes only. |
| 8 | Character build documentation | Approve | Confirmed/inferred/historical builds, temporary/permanent/cosmetic effects and personal references. |
| 9 | Companions and vehicles | Approve | Evidence-supported companion/construct/mount and vehicle mechanics only; no invented statblocks. |
| 10 | House rules and mechanical exceptions | Approve | Distinguish campaign-wide and character-specific/encounter allowances; preserve spoiler boundaries. |
| 11 | Evidence boundaries and Pass 1 implementation | Approve | S90 freeze, later Production reconciliation, documentation-only patch; no unrelated system changes. |

## Implementation and baseline findings

- [[Mechanical Continuity Register]] includes 91 core and 12 targeted supplemental existing records (103 stable IDs). All are Queued, not mechanically validated by inventory alone.
- 48 Items, 31 individual PCs (13 Active and 18 other status values), Shared Body, Aceso Aid, seven custom mechanical notes and three personal character reference notes compose the core. Other contextual and shared dependencies are noted separately. Twelve supplemental standalone companion/construct/sidekick records receive limited mechanical review during Pass 5. Additional items or companions may be discovered later.
- The Pass 2/3 item split is a provisional planning assignment; later movement between passes retains the same ID. No new primary mechanical notes created in this pass.
- Item metadata snapshot: nine unspecified subtypes, 43 unspecified rarities, 22 explicit null attunement values and 18 absent attunement keys, eight Boolean attunement values (two true/six false), three aliases fields and zero inlineList aliases controls, nine type/rarity controls. These observations do not establish the actual properties. Some item classification and rarity conflicts (including Havoc's Sword) await review.
- The approved [[Review Standards and Scope]] has been extended, and [[Master Review Register]] records owner approval and handoff. No current gameplay content or template changes.
- Preserve approved Stage 3 character and Stage 4 worldbuilding outcomes; unresolved mechanical matters move to the relevant Stage 5 pass. Preserve [[Live Session Integration - Roadmap Addendum]] unchanged.

## Pass 1 Live Review checklist

After importing the ZIP into the local SOD-Migration vault:

1. Open [[Mechanical Continuity Register]] and verify the 91-core / 12-supplemental scope, stable MC IDs, and queued pass assignments.
2. Check that path-qualified item and character links resolve to their campaign notes (especially genuine Deck of Many Things / Bag of Beans, and the individual shared-body profiles). Shared rules remain distinct.
3. Confirm [[Review Standards and Scope]] includes the approved mechanical standards: item template/infobox plan, uncertainty, attunement, custody, forms, builds, companions and house-rule exceptions.
4. Confirm existing items, templates, character sheets/profiles, companions, vehicles and shared rules are unchanged; no item properties or statuses have been prematurely edited.
5. Open [[Master Review Register]], this review record, and [[Stage 5 - Pass 1 Import Manifest]]; verify all eleven approvals, cutoff, later Production reconciliation, and Pass 2 handoff.
6. Confirm the local import and Git checkpoint on SOD-Migration; report any comments/corrections before proceeding.

Static QA checks the overlay paths, exact append preservation of existing review documents, inventory counts and path-qualified target paths against the supplied snapshot. It does not verify the owner's actual Obsidian rendering or Git state. No local branch merge or commit has been performed.

## Next pass

Pass 2 — Items, Equipment & Consumables. Investigate assigned campaign records and meaningful candidate discoveries, present evidence-supported item decisions for separate approval, and implement the approved standardized infobox without filling unknown properties by assumption.
