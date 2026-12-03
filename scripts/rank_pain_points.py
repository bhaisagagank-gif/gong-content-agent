#!/usr/bin/env python3
"""Merge new pain-point records into the running log and rank clusters.

Usage:
    python rank_pain_points.py --log pain-point-log.csv [--new new-records.csv] [--top 10]

- --new: CSV with this run's records (same columns as the log). Appended to the log;
  the log is created if it doesn't exist.
- Prints clusters ranked by distinct calls, with product fit, late-stage mentions,
  change vs the previous run, and one example quote.

Standard library only.
"""
import argparse
import csv
import os
from collections import defaultdict

COLUMNS = [
    "run_date", "call_date", "call_ref", "cluster", "pain_point", "quote",
    "product_fit", "persona", "industry", "deal_stage", "current_workaround",
    "content_status",
]
LATE_STAGES = {"evaluation", "negotiation", "closed"}


def read_rows(path):
    if not path or not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return [{c: (r.get(c) or "").strip() for c in COLUMNS} for r in csv.DictReader(f)]


def write_rows(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", required=True)
    ap.add_argument("--new")
    ap.add_argument("--top", type=int, default=10)
    args = ap.parse_args()

    rows = read_rows(args.log)
    new_rows = read_rows(args.new)
    if new_rows:
        rows.extend(new_rows)
        write_rows(args.log, rows)
        print(f"Appended {len(new_rows)} records to {args.log} ({len(rows)} total)\n")

    if not rows:
        print("No records yet.")
        return

    runs = sorted({r["run_date"] for r in rows if r["run_date"]})
    latest = runs[-1] if runs else ""
    previous = runs[-2] if len(runs) > 1 else None

    clusters = defaultdict(lambda: {"calls": set(), "latest": set(), "prev": set(),
                                    "late": 0, "products": defaultdict(int),
                                    "quote": "", "covered": False})
    for r in rows:
        name = r["cluster"] or r["pain_point"] or "(unclustered)"
        c = clusters[name]
        ref = r["call_ref"] or r["quote"][:40]
        c["calls"].add(ref)
        if r["run_date"] == latest:
            c["latest"].add(ref)
        if previous and r["run_date"] == previous:
            c["prev"].add(ref)
        if r["deal_stage"].lower() in LATE_STAGES:
            c["late"] += 1
        if r["product_fit"]:
            c["products"][r["product_fit"]] += 1
        if r["quote"] and len(r["quote"]) > len(c["quote"]):
            c["quote"] = r["quote"]
        if r["content_status"]:
            c["covered"] = True

    ranked = sorted(clusters.items(),
                    key=lambda kv: (len(kv[1]["calls"]), kv[1]["late"]), reverse=True)

    print(f"Runs in log: {len(runs)} | latest: {latest or 'n/a'}"
          + (f" | previous: {previous}" if previous else ""))
    print("-" * 80)
    for i, (name, c) in enumerate(ranked[: args.top], 1):
        product = max(c["products"], key=c["products"].get) if c["products"] else "?"
        trend = ""
        if previous:
            diff = len(c["latest"]) - len(c["prev"])
            trend = f" | vs prev run: {'+' if diff >= 0 else ''}{diff}"
        covered = " | ALREADY COVERED" if c["covered"] else ""
        print(f"{i}. {name}")
        print(f"   calls: {len(c['calls'])} | late-stage mentions: {c['late']} | "
              f"product: {product}{trend}{covered}")
        if c["quote"]:
            print(f'   quote: "{c["quote"]}"')
    print()


if __name__ == "__main__":
    main()
