# Dovetail Bid Desk

Outbound and Bid Brief work for Dovetail AI's Bid Desk service. **Read `HANDOFF.md` first.** It has the offer, decisions, this week's tenders, open items and the hard rules.

## Layout

- `.claude/skills/bid-brief/`: the bid-brief skill (template, render script, section guide). Use it for any brief.
- `briefs/<tender-id>/`: one folder per tender, holding the brief's HTML source and PDF.
- `outreach/`: `playbook.md` (emails and cadence), `send-list.md`, and the ranked and excluded firm CSVs.
- `tenders/<week>/`: Grok Bot exports (tenders.csv, plan-holders.csv).
- `scripts/rank_prospects.py`: rebuilds the ranked firm lists from a plan-holders CSV.

## Rules that are never broken

- Nothing is emailed without Devin's explicit yes. Write Gmail drafts only.
- No cost estimates in briefs or emails.
- No outreach inside Rivermist's no-compete zone (see HANDOFF.md §7), and no client data in outreach.
- CASL: published business emails only, plus Dovetail's name, a mailing address and an unsubscribe line.
- Don't try to get around the APC, BC Bid or MERX bot blocks. Packages come through Google Drive.
- Plain words, no em dashes.

## Working habits

- Commit briefs and lists after each working session, because the cloud container is temporary.
- Name new briefs `briefs/<tender-id>/<tender-id>-bid-brief.{html,pdf}`.
- When Notion and this repo disagree, Notion wins. Flag the difference to Devin.
