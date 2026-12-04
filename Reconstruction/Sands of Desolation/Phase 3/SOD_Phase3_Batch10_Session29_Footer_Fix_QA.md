# Batch 10 — Session 29 footer callout fix

Root cause: the separator before the footer was `> >` (inside the collapsed scene callout), so Obsidian swallowed the footer into the scene overview and displayed its marker as text. Changed that separator to a lone `>` to exit the scene callout before opening the sibling `> > [!footer]`.

Correct structure:

```markdown
> > [!tip|session-scenes]- Detailed scene overview (expand)
> > **The dungeon changes**
> > - ...
>
> > [!footer]
> > **Previous Session:** [[...]]

## Log
```

QA completed: Session 29 and known-good Session 28 both passed the included reusable static dashboard checker. Confirmed: full-width session wrapper; two 2-column grids; five correctly nested cards; collapsed scene callout; single-depth exit separator before footer; footer/Previous Session at correct depth; Log outside dashboard. Only one Markdown line changed in the session file; no content, YAML, or links changed.

Future session QA: run `python "Reconstruction/Sands of Desolation/Phase 3/check_sod_session_dashboard.py" "Campaigns/Sands of Desolation/Session Journal/<session>.md"` after building or modifying the dashboard. Static checks cannot replace a final Obsidian preview.
