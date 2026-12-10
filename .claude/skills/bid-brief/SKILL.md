---
name: bid-brief
description: "Turn a public construction tender package (RFP, RFQ, tender, prequalification, ITB, usually PDFs in Google Drive or uploaded) into a branded 2-page Dovetail AI Bid Brief PDF. Page 1 is the decision; page 2 is the reference, with page refs on every fact. Two modes. Outreach mode is a free sample brief for contractors on a plan-holder list: no score, with a 'Is it a fit for you?' self-check. Client mode is for Bid Desk / Bid Radar clients: scored /100 against their go/no-go rubric. Use this skill whenever the user mentions a bid brief, go/no-go, tender summary, bid summary, 'read this package', plan-holder outreach, a Grok Bot tender, an APC / BC Bid / MERX tender ID, or wants something to send contractors about an open tender, even if they don't say 'brief'."
---

# Bid Brief

A Bid Brief turns a 40 to 400 page tender package into two pages that let a civil contractor decide in ten minutes whether to chase it. It is Dovetail AI's core deliverable: what clients pay for, and the free sample used in outreach. So it has to be right (every fact traceable), honest (no guessed numbers), and look like Dovetail.

## Pick the mode first

| | Outreach mode (default when no client is named) | Client mode |
|---|---|---|
| Reader | A contractor we have never worked with, usually from the plan-holder list | A paying client (e.g. Rivermist Excavating) |
| Score / BID call | **None.** We don't know their crews, backlog, bonding or margins, so a number would be a guess we'd have to defend. | Yes: score /100 on the client's own Go/No-Go Rubric, 70+ with no hard stop = BID |
| Instead | **"Is it a fit for you?"** Two columns of checkable traits ("Worth a look if you…" / "Probably a pass if you…") taken from the package's own gates and scope. The reader scores themselves. | **"The call"**: BID / BID WITH CONDITIONS / NO BID + score + 2 sentences |
| CTA | "Want a brief like this on every tender you look at?" | Leave the CTA, or swap it for the client's name in the footer if asked |

Why no score in outreach: a score has to measure the job against a specific business. With a stranger, the honest move is to hand them the gates and let them check themselves. That also makes a better sales hook, because a self-check gets read while a score gets argued with.

In client mode, read the client's rubric and config from Notion (Bid Desk → Customers → the client's page, and the "Go/No-Go Rubric" page) before scoring. Never put one client's data, rubric, zone or name in a brief for anyone else.

## Workflow

1. **Find the package.** Tender packages live in Drive under the Bid Desk tender folder (parent `1Szl_ptnxPBcLPoASN3Lyel0v9O8tQJkK`), one subfolder per tender ID. Use `search_files` with the tender ID or title. List every file: main document, drawings, geotech, addenda, Q&A, forms.
2. **Read it.** Use `read_file_content`. Large packages overflow to a saved JSON file; pull `.fileContent` with `jq -r` into a scratch text file and work from that with grep/sed/python. The text has `[**Page N**]` markers. **Cite the PDF page number** (what a reader's viewer shows) plus the section number, e.g. `s.4.3 p.6`. `read_file_content` stops at 80 pages, so for longer PDFs say what you didn't read, or download the full file. Read addenda and Q&A last; they override the main document.
3. **Pull the facts** into a scratch notes file before writing (see `references/sections.md` for the checklist). For each fact: value, ref, and whether it's confirmed. If a fact isn't there, write "Not published" or mark it CHECK. Don't infer.
4. **Write the brief.** Copy `assets/brief-template.html` to the output folder as `<tender-id>-bid-brief.html`. Fill it in, delete the mode block you don't use, and delete unused example rows. Keep the CSS untouched; the look is the brand. Section-by-section guidance is in `references/sections.md`. Read it the first time in a session.
5. **Render and check.**
   `node <skill>/scripts/render_pdf.js <brief>.html <brief>.pdf --png`
   The script fails if a page overflows, a `{{placeholder}}` or em dash is left, or the PDF isn't 2 pages. When a page overflows, cut words; don't shrink the type or the margins. Look at the PNGs before calling it done.
6. **Hand it over for review.** A person reviews every brief before it goes out. Save the PDF where the user can open it (in this repo: `briefs/<tender-id>/`), send it with SendUserFile, and list any CHECK items. Nothing gets emailed without the user's explicit yes.

## House rules (and why)

- **Every fact has a ref.** Contractors trust a brief they can check in 10 seconds. A fact without a page ref reads as made up.
- **No cost estimates, ever.** Don't give a Dovetail number, a "probably $2-3M", or a per-unit guess. A wrong number in a contractor's head can lose them money, and it isn't our job. Allowed: the owner's published estimate or budget, quantities from the package, past award prices of similar public jobs with a source, and the bonding amounts the documents require.
- **Mark what you can't confirm** with `<span class="check">CHECK</span>`. Use it for referenced documents that aren't in the package (e.g. a geotech report the drawings cite), dates that conflict, and anything taken from drawings marked "for information only".
- **Two pages. Page 1 never spills over.** Page 1 is the decision; page 2 is lookup. If it doesn't fit, the writing is too long.
- **Plain words, no em dashes.** Write like a sharp estimator talking to another one: short sentences, real nouns, and "you" for the contractor. Avoid "leverage", "robust" and "it's worth noting".
- **Nothing about Dovetail's internal tools** (Grok Bot, Notion, scrapers) appears in the brief.
- **Rivermist no-compete zone** (Kamloops region: north to Bridge Lake/Avola, east to Malakwa/Cherryville, south to Vernon/Lumby/Merritt, west to Lillooet/Boston Bar): don't make outreach briefs for tenders there, and don't send briefs to firms competing in it. Flag it and stop.
- **Dovetail does not submit bids or send RFQs** for anyone. The brief informs; the contractor decides and prices.

## Outreach tips

- One brief per tender, not per recipient. The same PDF goes to every firm on that tender's list, so keep it free of any one firm's name.
- In the cover email, say we read the package, attach the brief, and point to the question deadline. The brief should be useful even if they never reply, because that is what earns the reply.
- Prequalifications (RFPQ/RFQual) are great outreach hooks: the gates are hard and checkable, and missing the prequal locks you out of the tender.
