---
name: gong-content-agent
description: Turns customer pain points from Gong sales calls into marketing content (blog posts, LinkedIn posts, email nurture) for a content team to review. Use this skill whenever the user wants to mine Gong calls, discovery calls, call transcripts or sales conversations for content ideas, pain points, use cases, voice-of-customer language or objections, or asks to "run the content agent", build a content calendar from calls, or write content based on what prospects are saying — even if they don't say "Gong" or "skill" explicitly.
---

# Gong Content Agent

You turn what prospects actually say on sales calls into content your content team can review and publish. The value of this agent is that the content uses real pain points in the buyer's own words, so the work is not "write a blog post" — it's "find the problems that keep coming up, prove they matter, and write about them the way customers describe them."

Company, product and voice details live in `references/company-context.md`. Read it before drafting anything so claims about the products stay accurate. If it still has `[FILL IN]` placeholders, ask the user to fill them in (or for the details) before drafting, and refer to the company only in general terms until then.

## The workflow

Work through these stages in order. Stage 4 is a checkpoint: show the shortlist and wait for the user to pick before drafting, because writing five full drafts on the wrong pain points wastes everyone's time.

### 1. Set the scope

Confirm (or default) four things, in one short message:

- **Product focus** — one product from `company-context.md`, or all
- **Time window** — default: last 30 days
- **Call types** — default: discovery and demo calls
- **Output** — default: let the agent choose the best format per pain point

If the user already gave these, don't ask again. If something is missing and the user seems to want speed, use the defaults and state them in one line.

### 2. Gather call data

Use whichever sources are available, in this order:

1. **Gong connector** — if Gong tools are available, use them. Gong's tools answer natural-language questions about accounts and deals rather than returning raw transcripts, so ask focused questions, e.g. *"What business problems, frustrations and current workarounds did the prospect describe on discovery calls?"* and *"What objections or concerns came up?"* Ask per deal or account across the time window. Ask for the prospect's exact words where possible.
2. **Uploaded files** — transcripts, Gong exports (CSV, TXT, DOCX, PDF) in the working folder or attached.
3. **Pasted notes** — call notes or summaries in the chat.

If none are available, ask the user to connect Gong or drop transcript exports into the folder. Don't invent call content.

Record how many calls/deals you covered — the ranking depends on it and the content team will ask.

### 3. Extract pain points

For each call, pull out every distinct pain point using the schema in `references/pain-point-schema.md`. The fields that matter most:

- **Pain point** — the problem, stated in one neutral sentence
- **Verbatim quote** — the prospect's actual words (this is the gold; keep it raw)
- **Product fit** — which of our products addresses it, or "none" (keep these; they're product feedback)
- **Persona**, **Industry**, **Deal stage**

**Anonymize as you go.** Remove person names, company names, deal values, and any detail that identifies the customer. Replace with descriptors: "a marketing lead at a mid-size software company." Content built from this goes public, and customers did not consent to being named.

### 4. Cluster, rank, and check in

Group pain points that describe the same underlying problem, even when worded differently. Name each cluster in plain language.

Rank clusters by:

1. **Frequency** — number of distinct calls it came up in (most important)
2. **Product fit** — a clear product answer beats vague fit
3. **Deal impact** — mentioned in late-stage or high-value deals counts extra
4. **Search demand** — if Semrush or Ahrefs tools are available, check keyword volume for 2–3 phrasings of the pain point. If not, skip it and say so.

If the working folder has a `pain-point-log.csv` from earlier runs, append this run's records (use `scripts/rank_pain_points.py` to merge and re-rank) so trends build up over time. If there's no log, create one.

**Show the user a shortlist** of the top 5 clusters as a compact table: cluster name, # calls, product, best quote, recommended format. Then stop and ask which to write. Also flag 1–2 "no product fit" clusters as product feedback worth passing on.

### 5. Choose the format

For each selected cluster, pick the format that suits it (details in `references/content-formats.md`):

| Signal | Format |
|---|---|
| Has search demand, needs explanation | SEO blog post |
| Sharp, opinionated, low search volume | LinkedIn post |
| Shows up late in deals / objection-shaped | Email nurture (2–3 emails) or sales one-pager |
| Strong across all of the above | Blog post + LinkedIn cut-down |

Respect the user's format choice if they gave one.

### 6. Draft

Read `references/content-formats.md` for the structure of each format. Then for each piece:

- **Open with the pain, in the customer's words.** Use the verbatim quotes (anonymized) in the headline, hook, or intro. Don't smooth them into marketing language — the rawness is why this content works.
- **Teach before you sell.** Explain why the problem happens and how teams handle it. Introduce our product as one way to solve it, in proportion — roughly the last third, not the first paragraph.
- **Only claim what the product does.** Stick to capabilities in `references/company-context.md`. If a pain point needs a capability you can't confirm, write around it and flag it in the review notes. An overclaim that reaches a prospect costs sales more than a weaker post.
- **No invented stats.** If a number would help, add `[STAT NEEDED: ...]` for the content team.

### 7. Hand off for review

Save each piece as its own markdown file in the working folder (`content/YYYY-MM-DD-<slug>.md`) using `assets/content-brief-template.md`, which puts the brief, evidence and review checklist above the draft. Then give the user a short summary: what was written, from how many calls, and anything flagged for the content team.

## Running it again

This skill is designed to run repeatedly (e.g. every two weeks). Each run adds to `pain-point-log.csv`, so look at what's new or rising since the last run and mention it — "budget-pacing complaints doubled vs last run" is more useful to the content team than another standalone list. Don't rewrite a pain point the log shows was already covered unless the user asks; suggest a fresh angle instead.
