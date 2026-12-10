# Bid Desk outbound: handoff (Dec 10, 2026)

Start here. This is everything a new Claude session, a Claude Project, or Mitch needs to pick up the Bid Desk outbound work. If you start a Claude Project, paste this whole file into its instructions and turn on the Notion, Gmail and Google Drive connectors.

---

## 1. What we sell

Dovetail AI (Devin Gannon and Mitch Barker, 50/50) runs **Bid Desk**, a done-for-you bid service for civil contractors.

| Plan | Price | What they get |
|---|---|---|
| **Bid Radar** | $500/mo + $1,000 setup | Tender monitoring and go/no-go Bid Briefs |
| **Bid Desk** | $2,000/mo + $5,000 setup ($2,500 for the first 3 clients) | Everything in Radar, plus proposal drafts |

- First client and reference: **Rivermist Excavating** (Kamloops).
- Naming: the service is Bid Desk. Never write "Bid Engine", "BidEngine" or "Bid Desk Monitor".
- Source of truth: Notion → Dovetail Practice OS → **Bid Desk** hub (Offer, How it works, Deliverables, Customers, Decisions). When this file and Notion disagree, Notion wins. Tell Devin so the gap gets fixed.

## 2. The outbound idea

Public tenders publish who downloaded the package (plan-holder or interested-supplier lists). Those firms are actively bidding the job right now. So:

1. Pick a live civil tender.
2. Read the whole package and write a free 2-page **Bid Brief** on it.
3. Email the brief to the firms on that tender's list.

The brief is the sales pitch. It proves we can save them hours on every tender.

## 3. The Bid Brief (decided Dec 10)

- The **bid-brief** skill lives in `.claude/skills/bid-brief/`. Claude Code loads it automatically in this repo. The packaged copy is `bid-brief.skill`.
- Dovetail branded: ink, paper and gold, Newsreader and Onest fonts, the dovetail mark. 2 Letter pages, rendered to PDF by `scripts/render_pdf.js`.
- **Outreach mode (cold prospects): no score and no BID call.**
  - Why: we don't know a stranger's crews, bonding or backlog, so a score would be a guess we'd have to defend.
  - Instead, page 1 has **"Is it a fit for you?"**: checkable gates from the package, in two columns, "Worth a look if you" and "Probably a pass if you".
- **Client mode (paying clients):** the score /100 on their own Go/No-Go Rubric, plus a BID / BID WITH CONDITIONS / NO BID call.
- Rules:
  - Every fact has a page ref.
  - No cost estimates, ever.
  - Anything we can't confirm is flagged CHECK. Open idea: rename it to "NOT IN PACKAGE" / "VERIFY", because Devin found CHECK unclear.
  - Page 1 never spills over.
  - No em dashes.
  - A person reviews every brief before it goes out.
- The first brief is done: `briefs/AB-2026-07936/` (Foothills County, Hamlet of Cayley Ph 3 prequal).

## 4. Where things live

| Thing | Where |
|---|---|
| Tenders the Grok Bot finds | Notion (Grok Bot is importing), plus weekly CSVs in `tenders/<week>/` |
| Tender packages (PDFs, drawings, addenda) | Google Drive, parent folder `1Szl_ptnxPBcLPoASN3Lyel0v9O8tQJkK`, one subfolder per tender ID |
| Prospects | Notion → Bid Desk → Civil Contractor Prospects. The week's ranked list is in `outreach/` |
| Briefs | `briefs/<tender-id>/` (HTML source and PDF) |
| Email templates and cadence | `outreach/playbook.md` |
| Rivermist rubric and config | Notion → Bid Desk → Customers → Rivermist. **Never use it in outreach.** |

**Getting packages:** Claude cannot download from Alberta Purchasing Connection, BC Bid or MERX; APC blocks bots. The Grok Bot or Devin saves **every file on the posting** (main document, forms, drawings, addenda, Q&A) into the tender's Drive folder. Don't write a brief from a posting summary.

## 5. This week's 5 tenders (picked Dec 10)

From the Grok Bot run: 82 tenders posted Dec 2 to 9, 43 with public lists, 513 firms. We kept 74 civil firms and excluded 18 (national firms, trucking-only firms, Rivermist conflicts). Details are in `outreach/excluded-firms.csv`.

| Tender | ID | Owner | Sends | Firms | Package in Drive | Brief |
|---|---|---|---|---|---|---|
| Foothills Cayley Ph 3 prequal | AB-2026-07936 | Foothills County | Devin | 12 | Main PDF only. Forms and addenda missing. | **Done, awaiting Devin's review** |
| Jarvis Creek bridge | AB-2026-07902 | Alberta Transportation (TEC) | Devin | 12 | Yes (spec, drawings, geotech, ERA, Addendum 1, Q&A 1) | To do |
| 41 Ave SW bridge rehab | AB-2026-07987 | Alberta Transportation (TEC) | Devin | 12 | Yes (spec, drawings, ref drawings, ERA) | To do |
| ECRW line repair, Strathmore | AB-2026-07873 | ECRW | Mitch | 7 | Yes (RFP, Form 6.1) | To do |
| Redcliff Eastside Ph 2 | AB-2026-07978 | Town of Redcliff | Mitch | 4 | **Folder empty** | Blocked |

Who gets which brief: `outreach/send-list.md`. Tier A firms come first.

**Foothills deadlines:**
- Questions are due **Tue Dec 15, 4 pm**.
- The prequal closes **Fri Dec 18, 2 pm**.
- Send this one first.

## 6. Open items, in order

1. **Devin reviews the Foothills brief.** He's deciding tone, layout, the fit check, and the CHECK label.
2. **Pull the missing Foothills files from APC**: the Appendix B/C forms and any addenda. Link: https://purchasing.alberta.ca/posting/AB-2026-07936. Then re-render the brief and drop the resolved CHECK flags.
3. **Write briefs** for Jarvis Creek, 41 Ave SW and ECRW. Redcliff waits until its package is in Drive.
4. **Draft the Day 0 emails** as Gmail drafts in devin@getdovetailai.com, Tier A first, with the brief attached. **Devin adds the mailing address** to the footer. Drafts only: nothing is sent without Devin's yes.
5. **Sync Notion** once the Grok Bot import is finished: add or update a Civil Contractor Prospects row for each contacted firm.
6. **Housekeeping:**
   - Reset about 25 stale "Draft ready" rows in Civil Contractor Prospects.
   - Devin deletes 2 old Gmail drafts by hand: Cor-Crete and Alberta Paving.
   - Devin confirms the old "Civil Bid Engine (daily outbound)" routine is turned off. It isn't one of his Claude scheduled tasks, so it's likely in Cowork or Grok.
7. **Not yet approved: Notion hub cleanup.**
   - Link the "Bid Desk Go-To-Market: Two Plans" doc from the hub.
   - Fix the naming drift.
   - Move AI Bid Watch and the Construction Bidder Directory out of Rivermist Bid Desk.
   - Settle the 7am vs 8am digest time.

## 7. Hard rules

- **Rivermist no-compete zone.**
  - No outreach briefs for tenders inside it, and no outreach to civil firms that compete in it.
  - The zone runs north to Bridge Lake and Avola, east to Malakwa and Cherryville, south to Vernon, Lumby and Merritt, and west to Lillooet and Boston Bar.
- **No cost estimates.** Quantities, the owner's published estimate, and sourced public award prices only.
- **CASL.** Email only business addresses published for that role. Every email names Dovetail, gives a mailing address and offers unsubscribe. Honour unsubscribes within 10 business days.
- **Client data stays private.** Nothing from Rivermist or any client appears in outreach.
- **Nothing goes out without Devin's yes.** Write Gmail drafts only.
- **Dovetail submits no bids and sends no RFQs** for anyone.
- **Plain words, no em dashes**, in briefs and emails.

## 8. Weekly loop (once it's running)

| When | What |
|---|---|
| Monday | Grok Bot pulls new tenders. Pick 3 to 5. Packages go to Drive. |
| Tuesday | Write the briefs. Devin reviews. |
| Wednesday | Day 0 drafts. Devin sends. |
| Follow-ups | Day 2, 4 and 7, then after the award (`outreach/playbook.md`) |
| Friday | Numbers: tenders briefed, firms emailed, replies, calls booked, new clients. If replies stay under 10% after 6 weeks, change the tender picks or the email before adding volume. |
