#!/usr/bin/env python3
"""Generate markdown tables from data/results.json, grouped by organization.

The JSON dataset in data/results.json is the source of truth. This script emits
the per-organization tables so the README can stay in sync with the data.

Usage:
    python3 scripts/generate_readme.py            # print tables to stdout
    python3 scripts/generate_readme.py --write    # write generated/tables.md
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ORG_ORDER = [
    "OpenAI", "Anthropic", "Google DeepMind", "Axiom Math",
    "Harmonic", "Shanghai AI Laboratory", "DeepSeek", "Rethlas", "Archon",
]


def load():
    results = json.loads((ROOT / "data" / "results.json").read_text())
    orgs = json.loads((ROOT / "data" / "organizations.json").read_text())
    return results, {o["name"]: o for o in orgs}


def group_by_org(results):
    grouped = defaultdict(list)
    for result in results:
        primary = result["organizations"][0]
        grouped[primary].append(result)
    return grouped


def render(results, orgs):
    grouped = group_by_org(results)
    lines = []
    # Orgs missing from ORG_ORDER are appended alphabetically, never dropped.
    for org_name in ORG_ORDER + sorted(set(grouped) - set(ORG_ORDER)):
        entries = grouped.get(org_name, [])
        if not entries:
            continue
        entries.sort(key=lambda r: r["publication_date"], reverse=True)
        lines.append(f"## {org_name}\n")
        lines.append("| Result | Date | Reference | Verification |")
        lines.append("|---|---|---|---|")
        for entry in entries:
            title = entry["title"]
            date = entry["publication_date"]
            source = entry["sources"][0]
            verification = entry["formal_verification"].replace("_", " ").title()
            lines.append(f"| {title} | {date} | [source]({source}) | {verification} |")
        lines.append("")
    return "\n".join(lines)


def main():
    write = "--write" in sys.argv
    results, orgs = load()
    output = render(results, orgs)
    if write:
        out_dir = ROOT / "generated"
        out_dir.mkdir(exist_ok=True)
        (out_dir / "tables.md").write_text(output)
        print(f"Wrote {out_dir / 'tables.md'}")
    else:
        print(output)


if __name__ == "__main__":
    main()
