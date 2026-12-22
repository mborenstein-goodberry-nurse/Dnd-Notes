# Stage 6 — Quest Giver Display Standard: Import Manifest

The owner confirmed the campaign-local display fix renders more cleanly, and requested it become the Quest standard. Apply this overlay after the Pass 2 Quest Giver Display Fix, at the root of **SOD-Migration**. The existing shared Quest template uses the same verified inline Dataview expression as the 31 already updated Sands of Desolation quests. Known linked quest givers remain clickable, empty lists and unset values display an em dash. No metadata schema or reverse relationship query changes.

Update the Archivist's Handbook's Quests and Mysteries and Metadata Reference notes to specify this presentation fallback. The administrative Setup Quest template has no giver infobox and remains unchanged. No existing other-campaign quests are modified by this patch. During technical QA, verify future-template creation and consider other existing campaign notes separately. This shared template change is expressly requested and should be preserved in the scheduled integration and later branch graduation.

Owner confirmed the previous display fix's appearance; this new template's creation workflow and the local Git checkpoint still require owner-side verification. Replace only matching baseline files; reconcile any local divergent edits. No manual deletes or renames.

| Relative path | Baseline SHA-256 | Overlay SHA-256 |
| --- | --- | --- |
| `z_Documentation/06 - Quests and Mysteries.md` | 41fda02f6334d5d92d78d0ae32d56545eb889c8aa50c1832b5db243fc8b8a643 | e0d4390d6f2ae652b20f3cc9b85cb6fefa47424e7f760725ee9fffe04a557b79 |
| `z_Documentation/90 - Reference/Metadata Reference.md` | aef45dc152a97f09a34e748beb84610b6745e53dc8d1fbae9b58e039de221f8c | 031e4ce63ea36c7477f228d6c11ff6a1193ef11d5609470f7a9cf698fcf3187c |
| `z_Templates/1. Story World Templates/Events/Quest.md` | 2ed825975ffc9d54c52b1e4cabb8d6bfdfcf0b3846066a45a3fdb9c1c6caa57e | dbecf0c8be833609276154a057fdb19c68103fa32c59877c83bd99762db1bcfd |
