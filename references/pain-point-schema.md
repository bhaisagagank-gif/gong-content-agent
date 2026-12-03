# Pain point record schema

One record per distinct pain point per call. These are the columns of `pain-point-log.csv`.

| Column | What goes in it | Example |
|---|---|---|
| `run_date` | Date of this agent run (YYYY-MM-DD) | 2026-10-12 |
| `call_date` | Date of the call, if known | 2026-10-03 |
| `call_ref` | Anonymized call reference — never the company name | call-017 |
| `cluster` | Short plain-language cluster name (filled in at stage 4) | Problems spotted too late |
| `pain_point` | The problem in one neutral sentence | Team can't tell which campaigns are underperforming until budget is already spent |
| `quote` | Prospect's exact words, anonymized | "By the time we notice something is off we've already burned a week of budget" |
| `product_fit` | A product from `company-context.md`, or none | Product A |
| `persona` | Role of the speaker | Marketing manager |
| `industry` | Industry descriptor | B2B SaaS |
| `deal_stage` | Discovery / Demo / Evaluation / Negotiation / Closed | Discovery |
| `current_workaround` | How they handle it today, if mentioned | Weekly manual review in spreadsheets |
| `content_status` | blank, or the file name of content written from it | 2026-10-12-problems-spotted-late.md |

## Anonymization rules

Remove: person names, company names, brand names, deal sizes, exact spend figures, locations narrower than country, and anything else that would let a reader identify the customer. Replace with descriptors ("a mid-size B2B software company", "high six-figure monthly spend" → "significant monthly spend").

Keep: the wording, the emotion, the industry, the role. That's what makes the quote useful.

## What counts as a pain point

Include: problems, frustrations, failed workarounds, things they're spending too much time or money on, things they can't see or measure, objections and concerns about solutions.

Skip: small talk, scheduling, pricing negotiation specifics, and anything the rep said (only the prospect's words count as evidence).
