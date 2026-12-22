# Chapter 14 — Working with AI

**Category:** Optional advanced workflow  
**Audience:** Anyone interested in using an AI assistant to organize written campaign notes  
**Where to begin:** Your session notes, the appropriate Session Journal, and relevant existing campaign records  
**Source check:** Stage 3 handbook snapshot, especially Chapters 7 and 10–13 and the Workflow Catalog; November 30 Development Session Journal template.  
**Verification:** Source-reviewed workflow and illustrative prompts. A separate independent assistant handoff passed the file-based recorded single-session path in Chapter 17; this chapter’s written-notes-only path and live import behavior have not been independently tested.

> [!tip] On scholarly assistance
> An assistant that can produce a magnificent account of your adventure in seconds can also produce a magnificent account of an entirely different adventure in seconds. The discerning archivist learns to distinguish the two.

The previous chapters describe a complete way to maintain a campaign by hand. This chapter introduces an optional alternative for some of that work: supplying written notes and relevant context to an AI assistant, asking it to organize or draft records, and reviewing its proposed changes before incorporating them into the vault.

This chapter starts with ordinary written notes, whether typed during play or copied from a notebook afterward. You can use as much or as little assistance as suits you. The goal is not to replace the archivist's judgment, but to reduce the effort involved in organizing information while preserving the accuracy and usefulness of the archive.

The standards in [[z_Documentation/11 - Chronicling a Session|Chapter 11]], [[z_Documentation/12 - Maintaining Your World|Chapter 12]] and [[z_Documentation/13 - Recordkeeping Conventions|Chapter 13]] still apply. What changes is who performs the initial drafting and organization, not what qualifies as an established fact.

> [!abstract]- Table of Contents
> - [[#1. Choose the assistance you actually need]]
> - [[#2. Establish boundaries before sharing material]]
> - [[#3. Give the assistant enough context]]
> - [[#4. Review the source before drafting]]
> - [[#5. Draft the Session Journal]]
> - [[#6. Propose updates to the connected records]]
> - [[#7. A worked example — Briarford's third session]]
> - [[#8. Receive and import approved changes safely]]
> - [[#9. Review, troubleshoot and close out]]
> - [[#10. Carry the workflow into future sessions]]

## 1. Choose the assistance you actually need

An AI assistant can help with a small task without being entrusted with the whole campaign. Start with a narrowly defined task and expand its scope only when the results are useful.

| Task | Suitable input | Expected output |
|---|---|---|
| Organize rough notes | Written notes from one session | Chronological outline and questions about unclear material |
| Polish a journal | Existing draft and the underlying notes | Revised prose preserving the established events |
| Draft a complete journal | Notes, generated Session Journal and relevant context | Proposed finished journal, uncertainties and review checklist |
| Identify connected records | Reviewed journal and relevant campaign records | List of proposed additions and updates |
| Prepare worldbuilding updates | Approved journal, existing notes and current templates | Reviewed edits to a defined set of records |
| Review a change | Before-and-after files and relevant evidence | Findings, discrepancies and suggested corrections |

You do not need to use all of these steps for every session. If your journal is already written, you might ask only for a list of unresolved questions or a review of the related Quest and Mystery notes. If your notes are particularly disorganized, start with an outline rather than asking for a finished journal immediately.

AI is particularly useful at restructuring text, comparing supplied documents, finding inconsistencies, drafting alternative wording, and suggesting which records may need updating. It is less dependable at deciding what actually happened when the source is ambiguous, identifying an unfamiliar name without context, or knowing what a particular character witnessed. A polished answer is not evidence of accuracy.

The workflow is independent of a particular assistant. ChatGPT is one possible tool; another assistant with suitable text and file capabilities can be used in the same way. The available file formats, context limits, data-handling policies and editing capabilities vary between services. Check what your chosen assistant can actually access before assigning a task. No AI-specific plugin is required for the workflow in this chapter.

↑ [[#Chapter 14 — Working with AI|Back to top]]

## 2. Establish boundaries before sharing material

### A. Decide what the assistant may see

A campaign archive may contain private player discussions, unpublished game-master material, personal information, character secrets, private homebrew and images or rules material obtained under particular licenses. Share only what is needed and appropriate for the task. Check the service's privacy, storage and sharing settings; respect the other participants' expectations and applicable permissions.

**Personally Identifiable Information (PII)** is information that can identify a real person, either on its own or when combined with other information. Examples include full names, home addresses, personal email addresses, telephone numbers, dates of birth, government-issued identification numbers, and other identifying details. Sensitive personal information, such as medical or financial records, should also be kept private. Unlike the fictional identities of characters within a campaign, this information concerns real people and is generally unnecessary for maintaining campaign records.

As a general practice, do not share PII with any AI agent or service when processing campaign notes. Before uploading files, review their contents, filenames, screenshots, and any included metadata for identifying information. Where necessary, replace real player names with consistent aliases, initials, or character names, and remove identifying details from unrelated conversations. Keep any reference connecting those aliases to real identities locally. Do not assume that an AI service's privacy settings eliminate every risk associated with sharing personal information. The safest information to share is information that does not need to be kept private.
#### A Note on Player Names

The vault includes properties intended to identify which players control particular characters. These properties serve a practical purpose in campaign management and do not require a player's legal name.

When sharing campaign records with an AI assistant, prefer player-approved aliases, nicknames, initials, or other non-identifying labels. First names may be retained where appropriate, provided the participants are comfortable with their inclusion and the surrounding information does not unnecessarily expose their identities.

This is a limited allowance for campaign administration, not a general exemption from privacy considerations. Full names, personal contact information, and unrelated identifying details should still be removed from shared material.

The archivist may maintain more complete player information within their private vault while providing a sanitized copy for external processing.

For a player-facing chronicle, normally supply only material that may be used to write that chronicle. If a game master has provided private clarification, decide whether it can be shared at all and whether it belongs in the resulting public note. Label any permitted OOC material explicitly. A collapsed callout in Obsidian does not prevent someone who has access to the Markdown file from reading it.

If the assistant does not need a file, leave it out. Do not include account credentials, API keys, unrelated personal files, private messages or a complete configuration folder merely because they happen to be stored beside the campaign. Consider redacting identifying details in written notes when they are not necessary.

### B. Establish the task and the source of truth

Tell the assistant which campaign, world, session and record set it is working on. State whether it is writing from the party's perspective, maintaining a game master's private records, or reviewing a particular character's knowledge. Establish the session's chronological endpoint: for an ordinary recent session, this is usually the end of that session.

The current local vault is the authoritative copy of its structure and existing records, but it is not automatically proof that every statement within it is correct. Written notes and subsequent confirmations establish what happened. Existing records provide context and previously established information; they should not be used to invent missing events or make later knowledge appear earlier.

Give the assistant permission to propose changes, not blanket permission to rewrite everything. In particular, distinguish journal drafting, worldbuilding updates and framework development. A request to write a journal does not authorize the assistant to change a template, install a plugin, rename folders or redesign the vault.

### C. Preserve the originals

Keep an unchanged copy of your rough notes, even if they are untidy. If they are stored in the draft Session Journal itself, copy them to a scratch note or separate working file before replacing that material. A photograph of handwritten notes is useful when a service supports images, but any uncertain reading should be checked against the original rather than silently corrected.

Make a recoverable backup of the files you plan to modify. Use a working copy when testing an unfamiliar assistant or a large proposed update. A proposal is easy to discard; an unreviewed replacement of a campaign's history is considerably less convenient.

↑ [[#Chapter 14 — Working with AI|Back to top]]

## 3. Give the assistant enough context

An assistant does not necessarily know the vault's conventions, even if it has helped you previously. A new conversation may have no relevant history, and a long-running conversation may contain outdated instructions. Supply the important rules and current files explicitly. If there is a conflict between a remembered convention and the current handbook or templates, ask the assistant to identify the conflict rather than guess which is newer.

### A. Build a small working package

For an ordinary session, begin with these materials:

| Material | Why it is useful |
|---|---|
| Written session notes | The primary evidence for the new chronicle |
| The generated Session Journal or current draft | Preserves the session's actual metadata, layout and existing edits |
| The previous journal | Establishes the starting situation, earlier discoveries and continuity |
| Relevant Party Member notes | Resolves names, participation context and character-specific information |
| Relevant People, Places and Organizations | Resolves names, aliases, links and already-established world facts |
| Relevant Quest and Mystery notes | Establishes current objectives, previous discoveries and open questions |
| Chapters 11–13 of this Handbook | Supplies the ordinary workflow and recordkeeping conventions |
| Current templates or relevant feature chapters, when needed | Supplies the exact schema for new records and supported display behavior |

Include only the applicable records at first. If the group visited one town and dealt with two NPCs, the assistant probably does not need every Place in the world. If the task concerns the entire party or a complex relationship network, more context may be justified.

For journal drafting alone, the written notes, current journal and a small selection of relevant context may be enough. For worldbuilding edits, provide the complete existing versions of every note the assistant is expected to modify. A list of filenames or a screenshot of a dashboard is not a substitute for the content of those notes.

Use the actual Markdown files whenever feasible. They include the YAML properties, wikilinks, callout syntax and formatting that may be invisible in a screenshot or omitted from copied rendered text. A ZIP containing a selected set of files can preserve their relative paths, if the assistant supports archive inspection. When it cannot read archives, attach the individual notes or paste labeled excerpts. Do not assume it has opened a file merely because the file was attached; ask it to identify what it could and could not inspect.

### B. Keep paths and purposes clear

You can include a short manifest with a selected package. For example:

```text
Task: Draft Session 3, then propose related record updates.
Campaign: [exact campaign name]
World: [exact world name]
Session: 3 - The Midnight Ward
Endpoint: End of Session 3
Audience: Shared party-facing chronicle

Evidence:
- Written Session 3 notes (original; do not edit)
- Player clarification notes (if supplied; label confirmed vs tentative)

Current vault files:
- Generated/current Session 3 journal (edit target)
- Session 2 journal (context only)
- Relevant Party Member notes (context; edits require approval)
- Briarford, Mira Vale, Lantern Guild (existing world records)
- Recover the Missing Shipment, The Midnight Lanterns (existing story records)

Instructions:
- Handbook Chapters 11, 12 and 13
- Current templates if a new record is approved
```

Replace the illustrative labels with actual paths and filenames when supplying files. A note name without its path may be ambiguous when two worlds contain a character or settlement with the same name. The assistant should preserve those distinctions.

Do not generate a new session number simply to start an AI task. Use the appropriate journal as described in [[z_Documentation/07 - Session Journals and Character References|Chapter 7]]. If the session already has a note, edit that note rather than creating a competing copy. If it does not, the normal Campaign Dashboard creation method is usually the easiest way to generate the correct properties, calendar date and layout.

### C. If a whole vault is genuinely helpful

A larger selection can be useful when a long session affects many established records. Before sharing one, check the contents and remove irrelevant private material, configuration secrets and large files not needed for the task. Keep the relative paths for the remaining files. A reduced package with the relevant campaign and world, handbook, and current templates is often enough.

Do not equate uploading a vault with granting permission to modify it. An assistant may be able to inspect uploaded copies and return proposed files without having any access to the local Obsidian installation. Unless the actual editing capability and authorization are established, treat all returned material as a proposal. Keep changes within the specified campaign, world and records; request further files if a dependency cannot be checked.

↑ [[#Chapter 14 — Working with AI|Back to top]]

## 4. Review the source before drafting

The everyday workflow begins by reviewing what happened. Asking an assistant to perform this stage explicitly gives you an opportunity to correct misunderstandings before they spread into polished prose and worldbuilding updates.

A useful initial response includes:

- A short account of the supplied material and any files the assistant could not inspect.
- A provisional chronological outline with uncertain ordering identified.
- Established names and potential ambiguous identities or links.
- Important outcomes, discoveries and unresolved questions.
- Focused clarification questions whose answers could materially change the journal or related records.

Not every missing detail needs a question. Exact amounts of minor purchases or the precise order of two unrelated conversations may not be important. A question about whether a character died, who received an artifact, or whether an objective was completed can be much more consequential.

### Copyable prompt — initial review

```text
Help me review written notes from a completed D&D session in my Obsidian vault.

Campaign/world: [names]
Session and endpoint: [number, title, end of session]
Knowledge audience: [party, individual character, or private GM]

Read the attached written notes, relevant vault records, and handbook instructions. First identify which files you actually inspected and any relevant files you could not access. Work only from the supplied material and my explicit clarifications.

Produce a provisional chronological outline, important outcomes, unresolved questions, and a short list of material ambiguities. Attribute reported claims to their sources. Distinguish observations, character beliefs, OOC information, tentative recollections, and theories. Do not invent names, dialogue, motives, events, dates, mechanics, or outcomes to fill gaps. Do not use later knowledge as if it were available during this session.

Ask focused questions where my answer would affect the record. If a detail remains unknown, identify it as unknown and suggest a conservative treatment. Do not draft or modify files yet.
```

The assistant can use plain bullet identifiers or short source excerpts to make its review traceable. For complex claims, ask it to identify the supplied file and heading or bullet supporting the claim. Do not accept invented line numbers or quotations. This is a review aid; it need not turn the final in-world journal into a scholarly citation apparatus.

### Answering clarification questions

When you answer, distinguish your certainty. For example:

- **Confirmed:** Mira was not present at the ward; the party told her about it afterward.
- **Tentative:** I think we returned to town before resting, but I cannot remember.
- **Unknown:** I do not know who created the ward.
- **OOC only:** The game master disclosed something to the players that the characters have not learned. Keep it out of the shared chronicle.

These are illustrative clarification formats, not additional facts in the Briarford adventure. The assistant should incorporate only the answers you actually give. You can defer questions, supply more notes, or leave information unresolved. A lack of clarification does not authorize a guess.

For a very short session, you may be able to approve the outline immediately. For complicated events, repeat this review until the major uncertainties have appropriate treatment. A complete account of everything that occurred is not always possible; a dependable partial account is an acceptable result.

↑ [[#Chapter 14 — Working with AI|Back to top]]

## 5. Draft the Session Journal

Once you have reviewed the account, ask the assistant to turn it into a journal using the actual generated note as its starting point. The journal is the historical foundation for the related record changes.

The expected content follows Chapter 7 and Chapter 11:

| Journal component | What the assistant should do |
|---|---|
| Existing YAML | Preserve valid metadata, including `type`, `campaign`, `world`, `sessionNum`, `date`, `fc-calendar`, `fc-date`, and `gameDate`; update the summary or other specifically approved fields only |
| Session Overview | Keep the existing dashboard and callout structure; make the summary concise and consistent with the Log |
| Party | Include characters established to have participated, not every active roster entry |
| Locations and People & Encounters | Include relevant names and verified links, with NEW markers only when appropriate |
| Gains and Conditions | Record brief lasting or consequential changes supported by the evidence |
| Detailed scene overview | Summarize the meaningful events in chronological order |
| Log | Write a neutral narrative with sufficient context for important decisions and consequences |
| Questions & Mysteries | Record questions that remain open, linking existing Mystery notes where appropriate |

Do not replace the existing banner, hero markup, previous-session link, CSS classes, or nested callouts with a newly invented dashboard. Retain other valid local additions unless an explicit change is approved. If a necessary property is missing or demonstrably wrong, flag it and propose a correction rather than silently guessing a date or identifier. For new names whose target notes do not yet exist, retain plain names or clearly identify proposed links as pending creation.

### Copyable prompt — draft the journal

```text
Using the reviewed Session [number] outline, original written notes, and my clarifications, prepare a proposed revision of the supplied Session Journal.

Follow Handbook Chapters 7, 11 and 13. Preserve its filename unless I approve a rename, existing YAML (apart from the summary or specifically approved changes), dashboard markup, banner, previous-session navigation, and unrelated manual edits. Use the five existing Session details cards (Party, Locations, People & Encounters, Gains, and separate full-width Conditions), Detailed scene overview, Log, and Questions & Mysteries. Apply Chapter 7’s Party card grouping and ordering standard, including separate unrelated players and contextual entries at the bottom. Apply Chapter 13's conventions for emphasis and escaped table aliases. Keep People and Locations cards concise; put scene-specific detail in the narrative. Record lasting Gains and Conditions only when supported.

Use verified wikilinks and title-display session aliases. Apply NEW markers in the appropriate card and first meaningful narrative introduction only. Keep the narrative chronological and neutral. Attribute claims, preserve uncertainty, and respect individual/party/OOC knowledge boundaries.

Return the complete proposed Markdown note, or an explicitly scoped edit if I requested only one section. Separately list the changes, unresolved questions, assumptions, and any unverified links or metadata. Do not update world records yet and do not claim the note has been imported or tested.
```

If you want only a rewritten paragraph, say so. A complete replacement note is useful for reviewing a whole journal, but unnecessary for a localized change. When receiving a full note in chat, copy the actual Markdown rather than the rendered preview. Ensure you do not paste the outer explanatory text or code fence into the file.

### Review the journal before approving it

Read the Log against the original notes and your clarifications. Check that the chronological order is plausible and that all meaningful outcomes are present. Look for details that were never supplied, such as exact dialogue, dramatic motives, extra combat mechanics, distances, names, or a fabricated explanation that conveniently resolves an unanswered question.

Then compare the summary, cards, and scene overview with the Log. Check participation, new introductions, rewards, conditions and open questions. A summary should not introduce a new fact simply because it sounds like a logical conclusion.

Ask for corrections to the draft as needed. If the assistant produces a new revision, it should preserve the parts you already approved and identify any other changes. Approving the journal means that its account is sufficiently supported to inform the next stage; it does not mean every source question has been answered.

↑ [[#Chapter 14 — Working with AI|Back to top]]

## 6. Propose updates to the connected records

The assistant can now use the reviewed journal to identify what changed. Refer to [[z_Documentation/12 - Maintaining Your World|Chapter 12]] for the everyday maintenance method and the feature references in Chapters 5 and 6 for the exact property conventions.

Begin with a proposal, not an instruction to update the entire campaign. A useful proposal distinguishes new records, updates, existing records that should remain unchanged, and items requiring clarification. Identify exact paths where they are known and state the evidence behind each proposed change.

| Proposed action | Appropriate treatment |
|---|---|
| A known NPC supplied new information | Append the relevant session discovery and update fields only if the new event warrants it |
| The party completed an objective | Update the Quest's progression and status, preserving the original history |
| The cause of a mystery was confirmed | Append the discovery and use the supported status; preserve earlier uncertainty in history |
| A new person was briefly mentioned | Consider an unlinked mention before making a permanent note; do not invent their identity or attributes |
| A character gained a new class or subclass | Update separate properties using established values and preserve pairing and links |
| Two records appear to describe one entity | Flag a possible duplicate; do not merge or delete without approval |
| A relationship appears to have changed | Check the actual schema and reciprocal/inverse record when appropriate; do not guess its direction or certainty |

When adding new notes, prefer the normal Campaign Dashboard controls and then populate the generated note, particularly if the creation macro allocates identifiers or creates supporting files. Alternatively, a reviewed patch may contain complete new notes if the assistant has the actual templates and all required information. A template containing unexecuted Templater expressions is not a finished campaign record. Do not leave generated IDs, dates, campaign associations or other required properties as plausible-looking inventions.

### Copyable prompt — worldbuilding review

```text
The revised Session Journal is approved for the end of Session [number]. Review it against the supplied existing campaign/world notes and current templates.

First return a proposed change list grouped into Create, Update, No change, and Needs clarification. Identify the exact relative path of each existing target if known, the specific fields or sections affected, the supporting session evidence, and any uncertainty. Preserve chronology and earlier knowledge; current state must reflect the approved evidence, not conjecture. Check reciprocal or inverse relationships where the schema and evidence warrant them. Do not propose changes outside the affected records simply to standardize the rest of the vault.

Do not write files until I approve the proposal. Ask for the current content of any missing target or template needed to make a safe edit.
```

After approving the proposed changes, ask for only those files or edits. Require complete replacements to be based on the actual current files, not on summaries or remembered versions. For each changed note, preserve unrelated content and manual edits, update history in chronological order, and verify supported statuses and structured property types. Explicitly mark any proposed new notes and link targets. If no suitable source exists for a field, leave it appropriately blank or unknown rather than inventing it.

↑ [[#Chapter 14 — Working with AI|Back to top]]

## 7. A worked example — Briarford's third session

This exercise continues the fictional adventure in Chapters 6 and 10–12. It illustrates the workflow with intentionally short notes; the assistant's responses below are examples of suitable output, not results of an independent live assistant test.

### A. Supply the written evidence

```text
Session 3 — The Midnight Ward
- Return to road outside Briarford; investigate ward at midnight.
- Confirmed: ward conceals magical doorway when lanterns go dark.
- Cause = ward's design, not theft of shipment.
- Creator of ward? Not established.
- No lasting reward/condition recorded in this example.
```

Supply the current Session 3 journal, the relevant portions of Session 2, and the existing records for Briarford, Recover the Missing Shipment, and The Midnight Lanterns. The prior session established that the shipment quest was completed and the mystery only partially answered. No new party roster, exact date, new NPC or additional objective is supplied by these bullets.

### B. Review the assistant's interpretation

A suitable initial review might say:

| Statement | Treatment |
|---|---|
| The party investigated the ward at midnight | Established event |
| The ward conceals a magical doorway | Confirmed discovery |
| The darkness is not caused by the shipment theft | Confirmed distinction |
| The identity of the ward's creator | Unknown |
| A new objective to disable the ward | Not supported |
| Who participated and the precise session dates | Not supplied in these bullets; check the generated note and confirm participation |

The assistant might ask whether the party established any additional facts about the doorway, whether the creator question should become a separate tracked Mystery, and whether any lasting reward or condition is missing from the notes. If the reader confirms nothing else is established, the assistant should preserve that limited scope.

### C. Approve a faithful draft

A possible summary is:

> The party investigated the midnight ward outside Briarford and confirmed that it extinguished the lanterns to conceal a magical doorway. The cause of the darkness was established independently of the shipment theft.

A suitable Questions & Mysteries entry is:

```markdown
- Who created the ward?
```

The existing Session Journal should retain its actual session number, real-world date, captured in-game date, participation information if established, and formatting. Briarford is not new in this adventure. Do not mark it NEW again. If there is no lasting gain or condition, the cards can remain appropriately empty; do not invent loot to complete the layout.

A tempting but unsupported version would say that the Lantern Guild secretly created the doorway to conceal stolen goods and that the party swore to destroy it. None of that is established by the notes. Reject it rather than treating its fluency as evidence.

### D. Review the worldbuilding proposal

| Record | Proposed action | Reason |
|---|---|---|
| Session 3 — The Midnight Ward | Approved journal draft | Captures the actual events |
| The Midnight Lanterns | Update discovery history, relevant session reference and status to Resolved | The original question about the darkness is answered |
| Recover the Missing Shipment | Leave Completed | The new discovery does not reopen the previous quest |
| Briarford | Add a brief relevant historical discovery if useful and not already recorded | The ward is associated with the area |
| Identity of the ward's creator | Consider creating a new Mystery only if approved as a meaningful question | The cause of the darkness and identity of the creator are separate questions |
| Lantern Guild or Mira Vale | No new claim about responsibility or involvement | The written evidence does not establish either |

For the existing Mystery, inspect its real note before editing. Preserve the earlier discovery entries, link the correct Session 3 journal, update `lastSeen` as appropriate, and use the supported status `Resolved`. Do not change `firstSeen` to Session 3 merely because that is when the answer was found. Chapter 6 describes the exact property behavior.

This is enough for a useful ordinary session review. No global metadata cleanup, complete world audit, or further mystery is required simply because the assistant could propose one.

↑ [[#Chapter 14 — Working with AI|Back to top]]

## 8. Receive and import approved changes safely

The method depends on the assistant's actual file capabilities and the scope of the task. A text-only assistant can provide Markdown to paste into Obsidian. A file-capable assistant may be able to return complete notes, a patch, or an archive. Neither method eliminates the need to review changes.

### A. Small manual edits

For a few sections or records, copying the approved content into the existing notes is often easiest. Keep the existing file's identity and unrelated properties. If the assistant returns a YAML example, compare it with the actual frontmatter instead of pasting a second frontmatter block into the note. Use Obsidian's Properties editor for straightforward field changes when appropriate.

### B. A group of Markdown files

For a larger set of reviewed notes, ask for an archive preserving exact vault-relative paths, accompanied by a change list distinguishing replacements from new notes. The archive should contain only the approved changes, not a complete old vault, and should not include deletions, scripts, executable content, plugin settings or other unrelated changes unless separately authorized for a different task.

A useful change report includes the source snapshot or date, approved scope, files created and edited, evidence or rationale for each material change, remaining questions, and what validation was actually performed. It should flag any proposed rename or deletion for separate consideration, rather than hiding such an operation inside a replacement archive.

Review the archive contents before extraction. Make sure paths are relative to the vault root, contain no absolute paths or parent-directory traversal, and correspond to the intended folders. Extract to a temporary directory first if anything is unclear. Compare replacements with your current local files, especially if you edited them since supplying the assistant's working copy. Do not overwrite newer work with a stale proposal. Reconcile differences and retain the original files until you are satisfied.

Once reviewed, copy the approved files to their intended locations. Reopen Obsidian if necessary and check the affected notes and automatic views. An assistant with direct editing tools should follow the same boundaries: explicit approval, current file inspection, limited writes, and a report of actual actions. Do not assume that an upload or a download changes the local vault automatically.

### C. Ask for a final verification report

```text
Prepare only the approved record changes, based on the current versions of the supplied notes. Keep exact relative paths and preserve unrelated content. Provide a change manifest and identify any proposed new notes or unresolved targets.

Check the changed files for valid YAML, supported property values, resolved wikilinks where the target set is available, relevant reciprocal/inverse relationships, chronological history, and preserved manual content. State which checks you actually performed, what you could not check, and any remaining assumptions or review questions. Do not claim live Obsidian rendering, local import, or any other action unless it was actually performed and verified.
```

A successful static check is useful, but does not demonstrate that Dataview, callouts, or other plugins render correctly in the reader's installation. The final confirmation belongs to the person operating the vault.

Before final checks, revisit the approved journal after approved worldbuilding changes establish new record targets. Reconcile provisional names, meaningful wikilinks, overview cards and NEW markers against those records. Preserve the approved narrative; seek approval for substantive corrections. See [[z_Documentation/17 - The AI Collaboration Guide#8. Prompt D — Worldbuilding review and application|Chapter 17, Prompt D]] for the detailed procedure.

↑ [[#Chapter 14 — Working with AI|Back to top]]

## 9. Review, troubleshoot and close out

Use the checklist below after applying changes. Scale it to the work you approved; a one-paragraph rewrite does not need an audit of the entire campaign.

```markdown
- [ ] Original written notes and a recoverable copy of the affected records retained.
- [ ] Journal reviewed against the evidence and explicit clarifications.
- [ ] Important events, outcomes, uncertainty and knowledge boundaries preserved.
- [ ] Summary, cards, scene overview and Log agree.
- [ ] Correct date, session number, properties, campaign/world and meaningful links retained.
- [ ] Worldbuilding changes follow the approved journal and change list.
- [ ] Approved journal reconciled with newly created or updated record targets; substantive corrections separately approved.
- [ ] Affected histories, status dates and reciprocal relationships checked where relevant.
- [ ] New notes and links correspond to real intended targets.
- [ ] Unrelated edits, local assets and existing valid content preserved.
- [ ] Affected notes and relevant dashboards render as expected in Obsidian.
- [ ] Remaining questions recorded; no unsupported claims of completion or testing.
```

| Problem | Recommended response |
|---|---|
| The assistant invented details | Return to the review outline, identify the unsupported statements and request a source-grounded correction. Do not import the draft until corrected. |
| It confused people or worlds with similar names | Supply the correct existing notes with full paths and ask it to preserve the appropriate display aliases. |
| It cannot read a file or ZIP | Provide supported individual files or labeled excerpts. Narrow the task; do not accept a claimed review of inaccessible contents. |
| It omitted material from long notes | Break the task into scenes or manageable groups; maintain one outline and review the joined chronology for omissions and duplicates. |
| It changed formatting or properties unexpectedly | Restore the original note or compare the proposed change against it. Supply the actual template and request a scoped edit. |
| The proposal conflicts with a newer local edit | Use the newest file as the new baseline; reconcile the affected section rather than replacing the whole note. |
| A Dataview table looks stale | Reload or reopen the affected note first. Fully restart Obsidian if necessary, then check the underlying properties, locations and query requirements. |
| The assistant claims everything is tested | Ask for the actual checks and their results. Distinguish file inspection and static validation from live behavior in Obsidian. |
| The assistant keeps using superseded instructions | Supply the current handbook excerpts and latest target files; restate the task boundaries and ask it to identify conflicting instructions. Start a fresh conversation with a self-contained handoff if necessary. |

The final deliverable should be an accurate, useful campaign record that you understand and accept. If the assistant's help creates more review work than doing the task manually, reduce its scope next time. You can use it only for outlines, prose revision, or a second opinion while continuing to maintain the vault yourself.

↑ [[#Chapter 14 — Working with AI|Back to top]]

## 10. Carry the workflow into future sessions

For recurring use, maintain a small reusable context package: the current recordkeeping conventions, a short description of the campaign and knowledge audience, the relevant templates, and your preferred task prompts. Refresh the actual campaign notes for each session. Do not rely on an assistant's recollection of an earlier upload or assume that every previous conversation is accessible.

A continuing campaign conversation can be convenient when it retains useful context. Separate conversations may be preferable for unrelated campaigns, very large tasks, or when accumulated context includes superseded facts. In either case, the local records and approved sources remain authoritative. The portable handoff process will be developed further in a later advanced chapter.

The repeatable sequence is simple: **share the appropriate evidence → review and clarify → draft and approve the journal → propose and approve connected updates → import and verify.** You can stop after any stage if that is all the help you need.

The next advanced chapter expands this same workflow to a more detailed source: recorded sessions converted into written material for review. It is another option, not a replacement for the written-note approach described here.

> [!note] From the archive
> The assistant may be entrusted with drafting the minutes of a council meeting. Determining whether the council actually met remains the responsibility of the archivist.

**Previous:** [[z_Documentation/13 - Recordkeeping Conventions|Recordkeeping Conventions]]  
**Next:** [[z_Documentation/15 - From Recording to Chronicle - Ongoing Session Processing|From Recording to Chronicle: Ongoing Session Processing]]  
**Return:** [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]]

**↑ [[#Chapter 14 — Working with AI|Back to top]]**
