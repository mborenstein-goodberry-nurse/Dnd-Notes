---
type: Reference Sheet
date: 12-01-2025
campaign: Sands of Desolation
world: Astodan
---
# The Party

## Founding rosters — Session 57

Both groups begin at **level 16** in [[The Gay Clicker]]. Names are descriptive, not official. Attendance is documented separately in each journal.

### Shadowfell
- [[Aldren]]
- [[Damien Castellanos|Damien]] / [[Soren]] (shared body; [[Shared Body|roster anchor]])
- [[Jonks]]
- [[Ozzy]]
- [[Thornwick]]
- [[Waffles]]
- [[Wynn]]

### Material Plane
- [[BearCrest|Wanton Bearcrest]]
- [[Diane]]
- [[Hisirdoux]]
- [[Isabelle]]
- [[Jimminey]]
- [[Phoebe]]
- [[Veldrin]]
- [[Weary]]

[[Alathrax]] accompanies this group as an NPC until Session 59; not a PC. No Shadowfell departure is confirmed at this checkpoint.

**Session 62:** [[Goose|Goose Wilder]] is introduced as River’s PC and provisionally assigned to the Material Plane group; the invitation to travel is recorded, but acceptance and level are not established. Founding rosters above remain unchanged.

**Session 63:** [[Caspian]] joins the Shadowfell expedition as guide and PC (River); the founding roster remains unchanged. His individual level is not established.

## Current party assignments

```dataviewjs
const current = dv.current();

const party = dv.pages(`"Campaigns/${current.campaign}/The Party"`)
    .where(p =>
        ((p.type === "Creature" && p.subtype === "PC") ||
         (p.type === "Other" && p.rosterAnchor === true)) &&
        p.campaign === current.campaign
    )
    .array()
    .sort((a, b) => {
        // Match the Party Member statuses; Active first, then temporarily Away.
        // Alphabetize character names within each status group.
        const statusOrder = [
            "Active", "Away", "Unknown", "Missing", "Departed", "Retired",
            "Presumed Dead", "Dead", "Player Departed"
        ];
        const rank = (status) => {
            const value = String(status ?? "").trim().toLowerCase();
            const index = statusOrder.findIndex(s => s.toLowerCase() === value);
            return index === -1 ? statusOrder.length : index;
        };
        const byStatus = rank(a.status) - rank(b.status);
        return byStatus || a.file.name.localeCompare(b.file.name,
            undefined, { sensitivity: "base" });
    });

// Reuse the existing portrait-and-name appearance.
function characterCell(character) {
    const container = document.createElement("div");
    container.style.display = "flex";
    container.style.alignItems = "center";
    container.style.gap = "10px";

    if (character.image) {
        const rawPath = character.image.path
            ? character.image.path
            : String(character.image)
                .replace(/^!?\[\[/, "")
                .replace(/\]\]$/, "")
                .split("|")[0];

        const file = app.metadataCache.getFirstLinkpathDest(
            rawPath,
            character.file.path
        );

        if (file && file.extension !== "md") {
            const img = document.createElement("img");
            img.src = app.vault.getResourcePath(file);
            img.alt = character.file.name;
            img.loading = "lazy";
            img.style.width = "36px";
            img.style.height = "36px";
            img.style.objectFit = "cover";
            img.style.borderRadius = "50%";
            img.style.flexShrink = "0";
            container.appendChild(img);
        }
    }

    const link = document.createElement("a");
    link.className = "internal-link";
    link.textContent = character.rosterAnchor === true
        ? "Arthur / Damien / Soren (Shared Body)" : character.file.name;
    link.href = character.file.path;
    link.setAttribute("data-href", character.file.path);
    container.appendChild(link);
    return container;
}

// Lightweight metadata renderer: show actual lists as readable, linked text
// rather than rendering bullet lists (including empty bullet lists).
function addLink(cell, target, label, sourcePath) {
    const file = app.metadataCache.getFirstLinkpathDest(target, sourcePath);
    const path = file?.path || target;
    const link = document.createElement("a");
    link.className = "internal-link";
    link.href = path;
    link.setAttribute("data-href", path);
    link.textContent = label || target.split("/").pop().replace(/\.md$/, "");
    cell.appendChild(link);
}

function isArrayValue(value) {
    return Array.isArray(value) || dv.isArray(value);
}

function hasContent(value) {
    if (value == null) return false;
    if (isArrayValue(value)) return Array.from(value).some(hasContent);
    if (value.path) return true; // Dataview Link
    if (typeof value === "string") {
        const str = value.trim();
        return str !== "" && str.toLowerCase() !== "null";
    }
    return true; // 0 and false are valid metadata values
}

function addTextWithWikilinks(cell, value, sourcePath) {
    const regex = /\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g;
    let offset = 0;
    let match;
    while ((match = regex.exec(value)) !== null) {
        cell.appendChild(document.createTextNode(value.slice(offset, match.index)));
        addLink(cell, match[1], match[2] || "", sourcePath);
        offset = regex.lastIndex;
    }
    cell.appendChild(document.createTextNode(value.slice(offset)));
}

function appendValue(cell, value, sourcePath) {
    if (!hasContent(value)) {
        cell.textContent = "-";
        return;
    }

    function appendPart(part) {
        if (isArrayValue(part)) {
            let first = true;
            for (const item of Array.from(part)) {
                if (!hasContent(item)) continue;
                if (!first) cell.appendChild(document.createTextNode("; "));
                appendPart(item);
                first = false;
            }
        } else if (part?.path) {
            addLink(cell, part.path, part.display || "", sourcePath);
        } else if (typeof part?.toFormat === "function") {
            cell.appendChild(document.createTextNode(part.toFormat("MM-dd-yyyy")));
        } else {
            addTextWithWikilinks(cell, String(part).trim(), sourcePath);
        }
    }

    appendPart(value);
}

function formatPartyClass(character) {
    const list = value => value == null ? [] : (Array.isArray(value) || dv.isArray(value)) ? Array.from(value) : [value];
    const text = value => value == null ? "" : typeof value.markdown === "function" ? value.markdown() : String(value).trim();
    const present = value => { const s = text(value); return s !== "" && s.toLowerCase() !== "null"; };
    const knownSubclass = value => present(value) && text(value).toLowerCase() !== "unknown";
    const classes = list(character.class);
    const subclasses = list(character.subclass);
    const classText = classes.filter(present).map(text).join("; ");
    const subclassText = subclasses.filter(knownSubclass).map(text).join("; ");
    if (!classText) return subclassText ? "Subclass: " + subclassText : "-";
    if (!subclassText) return classText;
    if (classes.length === subclasses.length && classes.every(present)) {
        return classes.map((value, i) => text(value) + (knownSubclass(subclasses[i]) ? " (" + text(subclasses[i]) + ")" : "")).join("; ");
    }
    // Never infer a class-subclass pairing from differently sized lists.
    return classText + " (Subclasses: " + subclassText + ")";
}

function renderRoster(members) {
    if (!members.length) { dv.paragraph("*No party members recorded in this group.*"); return; }
    const table = document.createElement("table");
    table.className = "dataview table-view-table";

    const thead = table.createTHead();
    thead.className = "table-view-thead";
    const header = thead.insertRow();
    header.className = "table-view-tr-header";

    ["Character", "Player", "Race", "Class", "Level", "Status"]
        .forEach((name, index) => {
            const th = document.createElement("th");
            th.className = "table-view-th";
            th.textContent = index === 0 ? `${name} (${members.length})` : name;
            header.appendChild(th);
        });

    const tbody = table.createTBody();
    tbody.className = "table-view-tbody";
    for (const p of members) {
        const row = tbody.insertRow();
        row.insertCell().appendChild(characterCell(p));
        appendValue(row.insertCell(), p.player, p.file.path);
        appendValue(row.insertCell(), p.race, p.file.path);
        appendValue(row.insertCell(), formatPartyClass(p), p.file.path);
        appendValue(row.insertCell(), p.level, p.file.path);
        appendValue(row.insertCell(), p.status ?? "Unknown", p.file.path);
    }

    // One event handler for the table, rather than one per link.
    table.addEventListener("click", event => {
        const anchor = event.target.closest("a.internal-link[data-href]");
        if (!anchor || !table.contains(anchor)) return;
        event.preventDefault();
        event.stopPropagation();
        app.workspace.openLinkText(
            anchor.getAttribute("data-href"),
            current.file.path,
            event.ctrlKey || event.metaKey
        );
    });
    table.addEventListener("auxclick", event => {
        if (event.button !== 1) return;
        const anchor = event.target.closest("a.internal-link[data-href]");
        if (!anchor || !table.contains(anchor)) return;
        event.preventDefault();
        app.workspace.openLinkText(
            anchor.getAttribute("data-href"),
            current.file.path,
            true
        );
    });
    dv.container.appendChild(table);
}
const groups = ["Shadowfell", "Material Plane"];
// Historical shared-body anchor retains its assigned roster slot without becoming Active.
const rosterAssignment = p => groups.includes(p.party) &&
    (String(p.status ?? "").trim().toLowerCase() === "active" ||
     (p.type === "Other" && p.rosterAnchor === true));
for (const group of groups) {
    dv.header(3, group);
    renderRoster(party.filter(p => rosterAssignment(p) && p.party === group));
}
const unassigned = party.filter(p => String(p.status ?? "").trim().toLowerCase() === "active" && !groups.includes(p.party));
if (unassigned.length) {
    dv.header(3, "Active records without a verified assignment");
    renderRoster(unassigned);
}
```


> [!note]- Former shared-body adventurers
> [[Shared Body]] — historical physical/roster record, destroyed S78. Individual PC profiles: [[Arthur Morgan]], [[Damien Castellanos]], [[Soren]] (Presumed Dead at S79; **Missing** as of S89 after Damien’s Sending).

## Full historical roster

```dataviewjs
const current = dv.current();

const party = dv.pages(`"Campaigns/${current.campaign}/The Party"`)
    .where(p =>
        ((p.type === "Creature" && p.subtype === "PC") ||
         (p.type === "Other" && p.rosterAnchor === true)) &&
        p.campaign === current.campaign
    )
    .array()
    .sort((a, b) => {
        // Match the Party Member statuses; Active first, then temporarily Away.
        // Alphabetize character names within each status group.
        const statusOrder = [
            "Active", "Away", "Unknown", "Missing", "Departed", "Retired",
            "Presumed Dead", "Dead", "Player Departed"
        ];
        const rank = (status) => {
            const value = String(status ?? "").trim().toLowerCase();
            const index = statusOrder.findIndex(s => s.toLowerCase() === value);
            return index === -1 ? statusOrder.length : index;
        };
        const byStatus = rank(a.status) - rank(b.status);
        return byStatus || a.file.name.localeCompare(b.file.name,
            undefined, { sensitivity: "base" });
    });

// Reuse the existing portrait-and-name appearance.
function characterCell(character) {
    const container = document.createElement("div");
    container.style.display = "flex";
    container.style.alignItems = "center";
    container.style.gap = "10px";

    if (character.image) {
        const rawPath = character.image.path
            ? character.image.path
            : String(character.image)
                .replace(/^!?\[\[/, "")
                .replace(/\]\]$/, "")
                .split("|")[0];

        const file = app.metadataCache.getFirstLinkpathDest(
            rawPath,
            character.file.path
        );

        if (file && file.extension !== "md") {
            const img = document.createElement("img");
            img.src = app.vault.getResourcePath(file);
            img.alt = character.file.name;
            img.loading = "lazy";
            img.style.width = "36px";
            img.style.height = "36px";
            img.style.objectFit = "cover";
            img.style.borderRadius = "50%";
            img.style.flexShrink = "0";
            container.appendChild(img);
        }
    }

    const link = document.createElement("a");
    link.className = "internal-link";
    link.textContent = character.rosterAnchor === true
        ? "Arthur / Damien / Soren (Shared Body)" : character.file.name;
    link.href = character.file.path;
    link.setAttribute("data-href", character.file.path);
    container.appendChild(link);
    return container;
}

// Lightweight metadata renderer: show actual lists as readable, linked text
// rather than rendering bullet lists (including empty bullet lists).
function addLink(cell, target, label, sourcePath) {
    const file = app.metadataCache.getFirstLinkpathDest(target, sourcePath);
    const path = file?.path || target;
    const link = document.createElement("a");
    link.className = "internal-link";
    link.href = path;
    link.setAttribute("data-href", path);
    link.textContent = label || target.split("/").pop().replace(/\.md$/, "");
    cell.appendChild(link);
}

function isArrayValue(value) {
    return Array.isArray(value) || dv.isArray(value);
}

function hasContent(value) {
    if (value == null) return false;
    if (isArrayValue(value)) return Array.from(value).some(hasContent);
    if (value.path) return true; // Dataview Link
    if (typeof value === "string") {
        const str = value.trim();
        return str !== "" && str.toLowerCase() !== "null";
    }
    return true; // 0 and false are valid metadata values
}

function addTextWithWikilinks(cell, value, sourcePath) {
    const regex = /\[\[([^\]|]+)(?:\|([^\]]+))?\]\]/g;
    let offset = 0;
    let match;
    while ((match = regex.exec(value)) !== null) {
        cell.appendChild(document.createTextNode(value.slice(offset, match.index)));
        addLink(cell, match[1], match[2] || "", sourcePath);
        offset = regex.lastIndex;
    }
    cell.appendChild(document.createTextNode(value.slice(offset)));
}

function appendValue(cell, value, sourcePath) {
    if (!hasContent(value)) {
        cell.textContent = "-";
        return;
    }

    function appendPart(part) {
        if (isArrayValue(part)) {
            let first = true;
            for (const item of Array.from(part)) {
                if (!hasContent(item)) continue;
                if (!first) cell.appendChild(document.createTextNode("; "));
                appendPart(item);
                first = false;
            }
        } else if (part?.path) {
            addLink(cell, part.path, part.display || "", sourcePath);
        } else if (typeof part?.toFormat === "function") {
            cell.appendChild(document.createTextNode(part.toFormat("MM-dd-yyyy")));
        } else {
            addTextWithWikilinks(cell, String(part).trim(), sourcePath);
        }
    }

    appendPart(value);
}

function formatPartyClass(character) {
    const list = value => value == null ? [] : (Array.isArray(value) || dv.isArray(value)) ? Array.from(value) : [value];
    const text = value => value == null ? "" : typeof value.markdown === "function" ? value.markdown() : String(value).trim();
    const present = value => { const s = text(value); return s !== "" && s.toLowerCase() !== "null"; };
    const knownSubclass = value => present(value) && text(value).toLowerCase() !== "unknown";
    const classes = list(character.class);
    const subclasses = list(character.subclass);
    const classText = classes.filter(present).map(text).join("; ");
    const subclassText = subclasses.filter(knownSubclass).map(text).join("; ");
    if (!classText) return subclassText ? "Subclass: " + subclassText : "-";
    if (!subclassText) return classText;
    if (classes.length === subclasses.length && classes.every(present)) {
        return classes.map((value, i) => text(value) + (knownSubclass(subclasses[i]) ? " (" + text(subclasses[i]) + ")" : "")).join("; ");
    }
    // Never infer a class-subclass pairing from differently sized lists.
    return classText + " (Subclasses: " + subclassText + ")";
}

function renderRoster(members) {
    if (!members.length) { dv.paragraph("*No party members recorded in this group.*"); return; }
    const table = document.createElement("table");
    table.className = "dataview table-view-table";

    const thead = table.createTHead();
    thead.className = "table-view-thead";
    const header = thead.insertRow();
    header.className = "table-view-tr-header";

    ["Character", "Player", "Race", "Class", "Level", "Status"]
        .forEach((name, index) => {
            const th = document.createElement("th");
            th.className = "table-view-th";
            th.textContent = index === 0 ? `${name} (${members.length})` : name;
            header.appendChild(th);
        });

    const tbody = table.createTBody();
    tbody.className = "table-view-tbody";
    for (const p of members) {
        const row = tbody.insertRow();
        row.insertCell().appendChild(characterCell(p));
        appendValue(row.insertCell(), p.player, p.file.path);
        appendValue(row.insertCell(), p.race, p.file.path);
        appendValue(row.insertCell(), formatPartyClass(p), p.file.path);
        appendValue(row.insertCell(), p.level, p.file.path);
        appendValue(row.insertCell(), p.status ?? "Unknown", p.file.path);
    }

    // One event handler for the table, rather than one per link.
    table.addEventListener("click", event => {
        const anchor = event.target.closest("a.internal-link[data-href]");
        if (!anchor || !table.contains(anchor)) return;
        event.preventDefault();
        event.stopPropagation();
        app.workspace.openLinkText(
            anchor.getAttribute("data-href"),
            current.file.path,
            event.ctrlKey || event.metaKey
        );
    });
    table.addEventListener("auxclick", event => {
        if (event.button !== 1) return;
        const anchor = event.target.closest("a.internal-link[data-href]");
        if (!anchor || !table.contains(anchor)) return;
        event.preventDefault();
        app.workspace.openLinkText(
            anchor.getAttribute("data-href"),
            current.file.path,
            true
        );
    });
    dv.container.appendChild(table);
}
renderRoster(party);
const companions = dv.pages(`"Campaigns/${current.campaign}/The Party"`)
    .where(p => p.type === "Creature" && p.subtype === "NPC" && p.campaign === current.campaign)
    .sort(p => p.file.name, "asc").array();
if (companions.length) {
    dv.header(3, "Historical NPC companions");
    renderRoster(companions);
}
```
