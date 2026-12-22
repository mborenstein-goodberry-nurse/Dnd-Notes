---
<%*
// Capture the matching calendar's current in-game date once, when available.
// An unavailable calendar must not abort Templater or fabricate an event date.
const campaignCalendar = tp.user.getThisCampaign(tp);
let sessionCalDate = null;
let sessionCalDateDisplay = "Not set";
try {
    const calendarAPI = window.Calendarium?.getAPI?.(campaignCalendar);
    const date = calendarAPI?.getCurrentDate?.();
    if (date && [date.year, date.month, date.day].every(Number.isInteger) && date.month >= 0 && date.day >= 1) {
        const display = calendarAPI.toDisplayDate(date);
        if (typeof display === "string" && display.trim()) {
            sessionCalDate = date;
            sessionCalDateDisplay = display;
        }
    }
} catch (error) {
    console.warn(`Calendarium date unavailable for "${campaignCalendar}":`, error);
}

if (!sessionCalDate) {
    const message = `No valid current in-game date for "${campaignCalendar}". Session will be created with in-game date Not set. Configure its matching calendar if you use one.`;
    console.warn(message);
    // A notice is helpful, but notification failure must never abort generation.
    try {
        if (typeof tp.obsidian?.Notice === "function") new tp.obsidian.Notice(message, 10000);
    } catch (error) {
        console.warn("Unable to display calendar notice:", error);
    }
}

const calendarDateYaml = sessionCalDate
    ? `fc-date:\n  year: ${sessionCalDate.year}\n  month: ${sessionCalDate.month + 1}\n  day: ${sessionCalDate.day}\n`
    : "";
const sessionNumber = tp.user.getThisGameNum(tp);
const partyYaml = campaignCalendar === "Sands of Desolation" ? "party: null\n" : "";
-%>
type: Session Journal
date: <% tp.date.now("MM-DD-YYYY") %>
campaign: <% JSON.stringify(tp.user.getThisCampaign(tp)) %>
world: <% JSON.stringify(tp.user.getThisWorld(tp)) %>
sessionNum: <% sessionNumber %>
fc-calendar: <% JSON.stringify(campaignCalendar) %>
<% calendarDateYaml %>gameDate: <% JSON.stringify(sessionCalDateDisplay) %>
fc-category: Sessions
<% partyYaml %>summary:
<%* tR += await tp.user.getCampaignBanner(tp, 380) -%>
tags:
---
<div class="session-hero">
  <img class="session-hero-frame" src="z_Assets/System/Medieval-Banner.png" alt="">
</div> 
<% await tp.file.rename(`Session `+sessionNumber) %>

## ✧ Session Notes
> [!fas-infobox|full-width no-title session-dashboard] Session Overview
> ## ✧ Session Overview ✧
> | ✦ Session | ✦ Date | ✦ In-game date |
> |:---|:---|:---|
> | *Session `=this.sessionNum`* | *`=this.date`* | *`=this.gameDate`* |
>
> *`=this.summary`*
>
> > [!note|session-cards no-icon]+ Session details — Party · Locations · People · Gains · Conditions
> >
> > > [!grid|col-2]
> > > > [!todo|cyan no-title no-icon]
> > > > ### Party
> > > > -
> > >
> > > > [!todo|brown no-title no-icon]
> > > > ### Locations
> > > > -
> >
> > > [!grid|col-2]
> > > > [!todo|green no-title no-icon]
> > > > ### People & Encounters
> > > > -
> > >
> > > > [!todo|purple no-title no-icon]
> > > > ### Gains
> > > > -
> >
> > > [!todo|red no-title no-icon]
> > > ### Conditions
> > > -
>
> > [!tip|session-scenes]- Detailed scene overview (expand)
> > -
>
<%*
const previousSessionLink = tp.user.getLastGameTitleAlias(tp, sessionNumber);
if (previousSessionLink && previousSessionLink !== "No games found") {
    tR += `> > [!footer]\n> > **Previous Session:** [[${previousSessionLink}]]\n`;
}
-%>

## Log


## ✧ Questions & Mysteries

<!-- Record unanswered questions raised during play. Link recurring mysteries to dedicated notes; keep theories elsewhere. -->
