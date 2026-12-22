#!/usr/bin/env python3
"""Lightweight structural QA for full-width Sands of Desolation session dashboards.

Usage: python check_sod_session_dashboard.py path/to/Session.md [more.md ...]
Standard library only. Static syntax checks; verify actual appearance in Obsidian too.
"""
from pathlib import Path
import sys


def check(path: Path):
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    problems = []

    def hits(fragment):
        return [i for i, line in enumerate(lines) if fragment in line]

    if not hits('> [!fas-infobox|full-width'):
        return ["Missing full-width session infobox"]
    if len(hits('> > [!note|session-cards')) != 1:
        problems.append("Expected exactly one Session details callout at depth 2")

    grids = [i for i, l in enumerate(lines) if l.strip().startswith('> > > [!grid|col-2]')]
    if len(grids) != 2:
        problems.append(f"Expected two two-column grid sections, got {len(grids)}")
    cards = [i for i, l in enumerate(lines) if '[!todo|' in l]
    if len(cards) != 5:
        problems.append(f"Expected five dashboard cards, got {len(cards)}")
    if len(grids) == 2:
        first, second = grids
        for i, card in enumerate(cards):
            expected = '> > > > [!todo|' if card < second else '> > > [!todo|'
            # In the second grid, both columns have depth 4; the fifth/Conditions card depth 3.
            if i < 4:
                expected = '> > > > [!todo|'
            else:
                expected = '> > > [!todo|'
            if not lines[card].startswith(expected):
                problems.append(f"Card {i + 1} on line {card + 1}: wrong callout depth")
        for i in [1, 3]:
            if len(cards) > i and lines[cards[i] - 1].strip() != '> > >':
                problems.append(f"Card {i + 1} needs an isolated depth-3 separator before it")

    scenes = [i for i, l in enumerate(lines) if '[!tip|session-scenes]' in l]
    footers = [i for i, l in enumerate(lines) if '[!footer]' in l]
    if len(scenes) != 1:
        problems.append(f"Expected one collapsible scene callout, got {len(scenes)}")
    else:
        i = scenes[0]
        if not lines[i].startswith('> > [!tip|session-scenes]-'):
            problems.append(f"Scene callout on line {i + 1}: must be depth 2, collapsed with '-'")

    # Session 77 regression pattern: close each two-column grid at depth 3,
    # then exit to the shared cards container at depth 2. Conditions is a
    # standalone depth-3 card; both its title and contents must remain depth 3.
    if len(grids) == 2 and len(cards) == 5:
        for boundary, name in [(grids[1], "second grid"), (cards[4], "Conditions card")]:
            if [line.strip() for line in lines[boundary - 2:boundary]] != ['> > >', '> >']:
                problems.append(f"Before {name} on line {boundary + 1}: expected depth-3 then depth-2 separator")
        if len(scenes) == 1 and cards[4] < scenes[0]:
            scene = scenes[0]
            if [line.strip() for line in lines[scene - 2:scene]] != ['> >', '>']:
                problems.append("After Conditions: expected depth-2 then depth-1 separators before scene callout")
            for i in range(cards[4] + 1, scene - 2):
                line = lines[i]
                if line.strip() and (not line.startswith('> > >') or line.startswith('> > > >')):
                    problems.append(f"Conditions content on line {i + 1}: expected depth 3, not an extra nested blockquote")

    if len(footers) != 1:
        problems.append(f"Expected one footer callout, got {len(footers)}")
    else:
        footer = footers[0]
        if not lines[footer].startswith('> > [!footer]'):
            problems.append(f"Footer on line {footer + 1}: must be depth 2")
        # Crucial regression guard: break out of depth-2 scenes before opening depth-2 footer.
        if footer == 0 or lines[footer - 1].strip() != '>':
            problems.append(f"Footer on line {footer + 1}: MUST have solitary '>' separator immediately above, to end the scene callout")
        if footer + 1 >= len(lines) or not lines[footer + 1].startswith('> > **Previous Session:**'):
            problems.append(f"Footer on line {footer + 1}: missing Previous Session at depth 2")
        if len(scenes) == 1 and scenes[0] >= footer:
            problems.append("Scene callout must precede footer")

    log_indices = [i for i, l in enumerate(lines) if l.strip() == '## Log']
    if len(log_indices) != 1:
        problems.append("Expected exactly one top-level ## Log section")
    elif footers and footers[0] >= log_indices[0]:
        problems.append("Footer must precede top-level Log section")
    if any('[!footer]' in line and not line.startswith('> > [!footer]') for line in lines):
        problems.append("Unnested or incorrectly nested footer found")
    # Obsidian tables require escaped alias pipes in wiki links.
    import re
    for i, line in enumerate(lines):
        if line.lstrip("> ").startswith("|"):
            for link in re.findall(r"\[\[.*?\]\]", line):
                if re.search(r"(?<!\\)\|", link):
                    problems.append(f"Table line {i + 1}: unescaped wiki-link alias pipe")
    return problems


def main():
    if len(sys.argv) < 2:
        print(__doc__.strip())
        return 2
    failed = 0
    for arg in sys.argv[1:]:
        path = Path(arg)
        problems = check(path)
        if problems:
            failed += 1
            print(f"FAIL {path}")
            for p in problems:
                print(f"  - {p}")
        else:
            print(f"PASS {path}")
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
