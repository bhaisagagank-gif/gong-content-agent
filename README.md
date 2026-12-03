# Gong Content Agent — Claude Skill

A Claude Skill that turns customer pain points from sales calls (Gong, transcripts, or call notes) into marketing content — SEO blog posts, LinkedIn posts, email nurture sequences and sales one-pagers — ready for a content team to review.

## What it does

1. **Scopes** the run (product focus, time window, call types, output format).
2. **Gathers** call data from the Gong connector, uploaded transcripts, or pasted notes.
3. **Extracts** pain points with verbatim (anonymized) prospect quotes.
4. **Clusters and ranks** them by frequency, product fit, deal impact and search demand — then stops for you to pick.
5. **Drafts** content in the best format for each pain point, using only approved claims.
6. **Hands off** each draft as a markdown file with a brief, evidence and review checklist.

Each run appends to `pain-point-log.csv`, so trends build up over repeated runs.

## Setup

1. Copy the `gong-content-agent` folder into your skills directory (e.g. `~/.claude/skills/`), or upload it as a skill in Claude.
2. **Fill in `references/company-context.md`** — company, products, voice, approved proof points. The agent only claims what's written there.
3. Optional: connect Gong (and Semrush/Ahrefs for keyword volume).

Then ask Claude something like *"Run the content agent on last month's discovery calls."*

## Files

| Path | Purpose |
|---|---|
| `SKILL.md` | The workflow Claude follows |
| `references/company-context.md` | Your company, products and voice — **fill this in** |
| `references/content-formats.md` | Structure for each content format |
| `references/pain-point-schema.md` | Pain-point record fields and anonymization rules |
| `assets/content-brief-template.md` | Template for each draft handed to reviewers |
| `scripts/rank_pain_points.py` | Merges new records into the log and ranks clusters (standard library only) |
