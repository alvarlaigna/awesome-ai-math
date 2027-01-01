#!/usr/bin/env python3
"""Generate the result tables and counts in README.md from data/results.json.

Text between a `<!-- begin:NAME -->` and `<!-- end:NAME -->` marker is replaced.
Everything else in the README is written by hand.

Usage:
    python3 scripts/generate_readme.py            # update README.md
    python3 scripts/generate_readme.py --check    # exit 1 if README.md is stale
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"

# README sections and the organizations they list. All other results go to the "other" table.
SECTIONS = {
    "OpenAI": ["OpenAI"],
    "Anthropic": ["Anthropic"],
    "Google": ["Google DeepMind", "Google Research"],
    "Axiom Math": ["Axiom Math"],
    "Meta": ["Meta"],
}

VERIFICATION = {
    "NONE": "None",
    "STATEMENT_ONLY": "Statement only",
    "PARTIAL": "Partial",
    "FORMALLY_VERIFIED": "Verified",
    "INDEPENDENTLY_RECHECKED": "Rechecked",
}


def verification(result):
    if result.get("verification_scope") == "CONDITIONAL":
        return "Conditional"
    return VERIFICATION[result["formal_verification"]]


def credit(result, with_organizations):
    people = result.get("human_contributors", [])
    if len(people) > 3:
        people = [f"{people[0]} et al."]
    systems = result.get("systems", [])
    if result.get("provenance") == "UNCONFIRMED":
        systems = ["AI use unconfirmed"]
    parts = [people, systems]
    if with_organizations:
        parts.insert(0, result["organizations"])
    return " / ".join(", ".join(part) for part in parts if part)


def reference(ref):
    link = f"[{ref['label']}]({ref['url']})"
    doi_url = f"https://doi.org/{ref['doi']}" if "doi" in ref else ref["url"]
    return link if doi_url == ref["url"] else f"{link} ([DOI]({doi_url}))"


def table(results, with_organizations=False):
    lead = "Organization / People / System" if with_organizations else "People / System"
    lines = [f"| Result | Date | {lead} | Verification | References |", "|---|---|---|---|---|"]
    for r in results:
        cells = [
            r["title"], r["publication_date"], credit(r, with_organizations),
            verification(r), ", ".join(map(reference, r["references"])),
        ]
        lines.append(f"| {' | '.join(cells)} |")
    return "\n" + "\n".join(lines) + "\n"


def blocks(results):
    out = {"count": str(len(results))}
    listed = set()
    for name, organizations in SECTIONS.items():
        out[name] = table([r for r in results if r["organizations"][0] in organizations])
        listed.update(organizations)
    out["other"] = table(
        [r for r in results if r["organizations"][0] not in listed],
        with_organizations=True,
    )
    return out


def render(text, results):
    for name, body in blocks(results).items():
        pattern = rf"(<!-- begin:{re.escape(name)} -->).*?(<!-- end:{re.escape(name)} -->)"
        text, found = re.subn(pattern, lambda m: m[1] + body + m[2], text, flags=re.S)
        if found != 1:
            raise SystemExit(f"README.md needs exactly one '{name}' block, found {found}")
    return text


def main() -> int:
    results = json.loads((ROOT / "data" / "results.json").read_text(encoding="utf-8"))
    current = README.read_text(encoding="utf-8")
    updated = render(current, results)
    if "--check" in sys.argv:
        if updated != current:
            print("README.md is stale. Run: python3 scripts/generate_readme.py")
            return 1
        print("OK: README.md matches data/results.json")
        return 0
    README.write_text(updated, encoding="utf-8")
    print(f"Updated README.md from {len(results)} results")
    return 0


if __name__ == "__main__":
    sys.exit(main())
