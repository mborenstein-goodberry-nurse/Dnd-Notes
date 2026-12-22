---
type: <% JSON.stringify(tp.file.folder(false)) %>
date: <% tp.date.now("MM-DD-YYYY") %>
campaign: <% JSON.stringify(tp.user.getThisCampaign(tp)) %>
world: <% JSON.stringify(tp.user.getThisWorld(tp)) %>
status:
summary:
---
# [[<% tp.file.title %>]]
*`=this.summary`*
