# Documentation Change Log

**Category:** Maintainer's Workshop  
**Audience:** Maintainers of the framework and Handbook  
**Scope:** A lightweight record of documentation changes, outstanding synchronization work and verification  
**Baseline:** v2 documentation, December 2, 2026; Stage 5 writing complete when this note is imported. Final validation and release remain pending.

> [!info] Maintain the instructions alongside the machinery
> Use this note to record changes that affect how the vault is used, understood or maintained. It is not a campaign journal, a substitute for the [[z_Documentation/99 - Maintainers Workshop/Inventory and Roadmap|Inventory and Roadmap]], or a requirement for ordinary users. The detailed instructions belong in the relevant Handbook chapter or reference, not here.

*The Archivist recommends recording changes while one still remembers why they were made. The alternative has already produced a rather large book.*

> [!abstract]- Table of Contents
> - [[#1. When to add an entry]]
> - [[#2. The maintenance routine]]
> - [[#3. Identify affected documentation]]
> - [[#4. Entry format and status]]
> - [[#5. Initial v2 entries]]
> - [[#6. Deferred design considerations]]
> - [[#7. Release and review checklist]]

**Return:** [[z_Documentation/99 - Maintainers Workshop|Maintainers Workshop]] · [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]

**Companion references:** [[z_Documentation/99 - Maintainers Workshop/Development and Customization|Development and Customization]] · [[z_Documentation/99 - Maintainers Workshop/Framework Architecture|Framework Architecture]] · [[z_Documentation/99 - Maintainers Workshop/Our Git Workflow|Our Git Workflow]]

## 1. When to add an entry

Record a change when it alters a documented feature, a property or accepted value, a dependency, a recommended procedure, a known limitation or an instruction that someone relies upon. A documentation correction that changes meaning or repairs an important example also deserves an entry.

A small spelling correction ordinarily does not. Nor does every updated NPC, session or quest. Those changes belong in campaign records. A campaign-specific preference negotiated between an archivist and assistant belongs in their optional Shared Processing Standards note (see [[z_Documentation/17 - The AI Collaboration Guide|The AI Collaboration Guide]]), unless the change also alters a general Handbook recommendation. Do not record campaign spoilers, private player information or credentials here.

Distinguish a proposed feature from an implemented one. Record an idea on the roadmap or in the deferred considerations below; do not rewrite the user instructions as though the idea already works. A future workflow that has not been practiced is not an established procedure.

## 2. The maintenance routine

For a framework change, use the following short routine alongside the development process. For a change in recordkeeping practice, begin at the same identification step but review the convention rather than modifying software.

1. Record the proposed or implemented change and why it matters.
2. Identify affected instructions, property definitions, examples, diagrams and troubleshooting steps. Inspect the actual implementation or agreed practice rather than relying on recollection.
3. Update only the relevant notes, preserving local edits. Distinguish functional requirements from recommendations and optional workflows.
4. Verify the updated examples, navigation and underlying behavior. Record what has actually been checked, including any pending live tests.
5. Close the entry when the affected documentation is synchronized with the intended baseline. Record remaining validation separately. Where changes are distributed to other vaults, confirm the target has the relevant framework before treating the revised instructions as applicable there.

For the original project, keep documentation with its related framework change when practical. Separate existing-note migrations and campaign data where appropriate. A change can involve more than one commit; use a commit or release reference if it helps trace the work. See [[z_Documentation/99 - Maintainers Workshop/Our Git Workflow|Our Git Workflow]] for the project's particular arrangement. No version-control tool is required to maintain this log.

## 3. Identify affected documentation

Use this table as a starting point, not a requirement to edit every listed note. The Architecture reference's change impact matrix helps trace the actual consumers.

| Change | Start with | Also check when relevant |
| --- | --- | --- |
| Creation button, macro or template | [[z_Documentation/04 - The Campaign Dashboard|Campaign Dashboard]]; [[z_Documentation/90 - Reference/Feature Catalog|Feature Catalog]] | Relevant feature chapter, Architecture, setup, failure recovery |
| Property, status or value format | [[z_Documentation/90 - Reference/Metadata Reference|Metadata Reference]] | Selectors, displays, queries, relevant feature chapters, existing-note compatibility |
| Query, sorting or filtering | Metadata Reference | Feature chapter, Architecture, Troubleshooting, existing embedded queries |
| Plugin or setting | [[z_Documentation/90 - Reference/Plugin Reference|Plugin Reference]] | Getting Started, Architecture, protected plugin-owned data, Troubleshooting |
| Layout, banner, callout or map | Relevant feature chapter | Architecture, Metadata Reference, Troubleshooting, examples and diagrams |
| General writing convention | [[z_Documentation/13 - Recordkeeping Conventions|Recordkeeping Conventions]] | Everyday workflow chapters, affected advanced guides and Chapter 17 prompts |
| Optional processing procedure | [[z_Documentation/90 - Reference/Workflow Catalog|Workflow Catalog]] | Chapters 14–17, review gates, prompts and examples |
| Error or recovery procedure | [[z_Documentation/90 - Reference/Troubleshooting Reference|Troubleshooting Reference]] | Feature chapter, Plugin Reference, Architecture |
| Chapter rename or navigation change | [[z_Documentation/The Archivist's Handbook|Handbook]] | Previous/Next links, full-path links, section indexes, references outside documentation |

For a significant change, search for the old term or behavior across the documentation, including code fences and example notes. Inspect matches individually rather than blindly replacing text: older terminology may be intentionally retained in a historical example.

## 4. Entry format and status

Keep entries short. For a simple documentation fix, one row in the running table is enough. For a complex change, use the expanded format below. Keep new entries below older entries in each release or milestone section; group subsequent work by the next actual version or milestone when useful.

Track implementation and documentation separately from verification:

| Field | Suggested values |
| --- | --- |
| Change state | Proposed; implemented; retired; not applicable (documentation-only) |
| Documentation state | Pending; updated; deferred (with reason) |
| Verification | Not checked; source-reviewed; static-tested; live-tested (specify scope); owner-reported live test |

These are ordinary text labels, not new vault properties or required metadata. A static link check is not a live plugin test. A successful smoke test does not establish every edge case. Record failures and pending checks explicitly. A deferred idea is not a release defect unless it is an agreed release requirement.

> [!example]- Expanded change entry (copy when needed)
> **Date / milestone:**  
> **Change and reason:**  
> **Scope:** Framework / general convention / documentation-only / other  
> **Implementation state:**  
> **Affected framework files or procedures:**  
> **Affected documentation:**  
> **Documentation state:**  
> **Verification performed and result:**  
> **Pending checks or limitations:**  
> **Release or commit reference (optional):**

## 5. Initial v2 entries

The following are selected changes from the v2 documentation effort. They are a starting record, not an exhaustive history of the vault or a claim that every branch currently contains the same changes. Dates identify the known development or review milestone. Consult the actual installed vault and release history for present state.

| Date / milestone | Change and reason | Documentation affected | State and verification |
| --- | --- | --- | --- |
| Nov 13, 2026 | Automatic starter calendar on campaign creation; Setup Quest wording generalized; missing-calendar recovery retained | Chapters 2–4, Metadata Reference, Plugin Reference, Troubleshooting, [[z_Documentation/99 - Maintainers Workshop/Automatic Campaign Calendars - Development Notes|Automatic Campaign Calendars - Development Notes]] | Implemented and documented. Owner reported successful campaign and standard session creation in Developments and SOD-Migration. |
| Nov 2026 | Full-width Session Journal overview and compact detail cards; collapsed detailed scenes; lasting Gains and Conditions | Chapters 3, 4, 7, 11 and 13; Metadata Reference; Architecture | Implemented in supplied framework; documented. Full live regression walkthrough pending. |
| Nov 2026 | Campaign-specific People Viewer and ten-NPC preview | Chapters 2, 4 and 5; Metadata and Plugin references where applicable; Troubleshooting; Architecture | Implemented; owner-reported smoke test. Older campaign and cross-campaign filter tests remain pending. |
| Nov 30–Dec 1, 2026 | Status convention updates and separate class/subclass storage with combined display | Chapters 4, 5 and 13; Metadata Reference; Architecture; Development and Customization | Documented; class/subclass formatter and existing-note updater statically checked; Migration conversion audit passed. Confirm target template installation and live rendering before release. |
| Dec 1, 2026 | Chapter filenames aligned with chapter numbers; Reference and Maintainer folders separated | Handbook navigation, chapter cross-references, roadmap | Reorganization statically checked; owner reported no display or linking issues on review. |
| Dec 2, 2026 | Explicit journal reconciliation after worldbuilding, question classification, narrative depth, rules reference handling and optional Shared Processing Standards | Chapters 14–17 (as applicable); Workflow Catalog | Documentation updated; independent AI handoff test pending. Campaign-specific interpretations remain negotiable. |
| Dec 2, 2026 | Correct exact quote depths in broken Session Overview troubleshooting example | Troubleshooting Reference; Architecture and Development and Customization examples | Documentation corrected against the template. Standalone Conditions card uses three quote markers; the separator before Detailed scene overview uses one. Live repair walkthrough pending. |
| Dec 2, 2026 | Stage 5 reference writing completed | Metadata, Plugin, Troubleshooting, Architecture, Development and Customization, Our Git Workflow, this log | Written; static checks performed during individual releases. Final combined audit and release pending. |
| Dec 2, 2026 | Stage 6 editorial synchronization and section indexes | Chapters 1–17, reference and maintainer indexes, Handbook and roadmap | Static document review; current-framework verification, live walkthrough and independent AI handoff pending. |

| Dec 2, 2026 | Post-editorial framework comparison; prominent Back to top footers | Chapters 1–17, Metadata Reference, Plugin Reference, Troubleshooting Reference, Framework Architecture, roadmap and Handbook | Static source and link checks; current plugin configuration not supplied; live walkthrough and AI handoff pending. |

Keep these entries as the historical baseline rather than silently rewriting their original verification claims. Append a dated update when a pending check is completed or the baseline changes.

## 6. Deferred design considerations

These are planning items, not supported new framework features. Once accepted for development, record them in the design roadmap and use the usual maintenance lifecycle. Do not introduce them into ordinary user instructions until the behavior is defined and verified.

| Consideration | Scope and reason | Next decision |
| --- | --- | --- |
| Native Mermaid diagrams in v3 | Consider theme-compatible diagrams for selected note types: relationships, organizational hierarchies, historical cause-and-effect and other genuinely helpful connections. The existing Workshop flowcharts demonstrate native rendering in the owner's vault. Explore clickable note links where useful. | During the v3 visual and architecture review, evaluate placement, readability, maintainability, navigation and whether a diagram adds value beyond existing tables. Do not require diagrams in all notes or replace structured metadata with a diagram. |

For later theory notes, diagrams may also help distinguish competing explanations and supporting or conflicting clues. Label inferred connections explicitly; a connecting arrow does not establish a fact. The broader theory workflow and long-term follow-up procedures are deliberately deferred until there is practical experience to document. This is not a new v2 requirement or a prescription for that future workflow.

## 7. Release and review checklist

Use this checklist at a documentation milestone or a framework release. For a small update, apply the relevant checks only.

- [ ] The intended framework baseline and affected features are identified.
- [ ] Every affected instruction, reference, example and prompt has been reviewed for the change.
- [ ] Universal requirements, recommendations, optional methods and maintainer-specific practices remain distinct.
- [ ] The handbook navigation, internal links and section indexes resolve.
- [ ] Code examples and diagrams match the intended implementation or are clearly labeled as illustrative.
- [ ] Actual static and live test results are recorded; unresolved limitations are not represented as verified behavior.
- [ ] Outstanding documentation changes are resolved or explicitly deferred with a reason.
- [ ] The release or distribution package contains only approved reusable changes, without test or private campaign data.
- [ ] The Handbook landing page and Inventory and Roadmap describe the actual milestone and validation status.

At the v2 closeout, record the final review and approved release baseline here. For future v3 work, retain the v2 record and start a new milestone section for v3 changes; don't erase the previous baseline simply because a new feature is being developed.

**Return:** [[z_Documentation/99 - Maintainers Workshop|Maintainers Workshop]] · [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]

[[#Documentation Change Log|Back to top]]
