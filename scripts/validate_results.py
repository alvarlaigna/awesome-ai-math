#!/usr/bin/env python3
"""Validate data/results.json against the contract in data/schema.json.

Checks required fields, enum values, date and id formats, unique ids, and URL
schemes. No external dependencies. Exits 0 on success, 1 on failure.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ENUMS = {
    "category": ["DISCOVERY", "FORMALIZATION", "BENCHMARK", "INFRASTRUCTURE"],
    "contribution": [
        "NEW_THEOREM", "OPEN_PROBLEM_RESOLUTION", "COUNTEREXAMPLE",
        "IMPROVED_BOUND", "NEW_PROOF", "FORMALIZATION", "REDISCOVERY",
        "ALGORITHMIC_DISCOVERY", "REASONING_MODEL", "THEOREM_PROVER",
        "FORMAL_LIBRARY", "MIXED",
    ],
    "provenance": ["UNCONFIRMED"],
    "publication_status": [
        "ANNOUNCED", "PREPRINT", "UNDER_REVIEW", "PEER_REVIEWED", "WITHDRAWN",
    ],
    "formal_verification": [
        "NONE", "STATEMENT_ONLY", "PARTIAL", "FORMALLY_VERIFIED",
        "INDEPENDENTLY_RECHECKED",
    ],
    "autonomy": [
        "AI_AUTONOMOUS", "AI_LED", "HUMAN_AI_COLLABORATION",
        "HUMAN_LED_AI_ASSISTED", "AI_FORMALIZATION_ONLY", "UNDISCLOSED",
    ],
}

REQUIRED = [
    "id", "title", "category", "organizations", "contribution",
    "publication_status", "formal_verification", "autonomy",
    "publication_date", "sources",
]

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ID_RE = re.compile(r"^[a-z0-9-]+$")


def main() -> int:
    results_path = ROOT / "data" / "results.json"
    try:
        data = json.loads(results_path.read_text())
    except json.JSONDecodeError as exc:
        print(f"ERROR: results.json is not valid JSON: {exc}")
        return 1

    if not isinstance(data, list):
        print("ERROR: results.json must be a JSON array")
        return 1

    errors = []
    seen_ids = set()

    for i, item in enumerate(data):
        loc = f"results[{i}] ({item.get('id', '?')})"
        if not isinstance(item, dict):
            errors.append(f"{loc}: not an object")
            continue

        for key in REQUIRED:
            if key not in item or item[key] in ("", None, []):
                errors.append(f"{loc}: missing required field '{key}'")

        rid = item.get("id", "")
        if rid and not ID_RE.match(rid):
            errors.append(f"{loc}: id '{rid}' must match {ID_RE.pattern}")
        if rid and rid in seen_ids:
            errors.append(f"{loc}: duplicate id '{rid}'")
        if rid:
            seen_ids.add(rid)

        for key, allowed in ENUMS.items():
            if key in item and item[key] not in allowed:
                errors.append(f"{loc}: {key} '{item[key]}' not in {allowed}")

        date = item.get("publication_date", "")
        if date and not DATE_RE.match(date):
            errors.append(f"{loc}: publication_date '{date}' must be YYYY-MM-DD")

        for src in item.get("sources", []):
            if not (src.startswith("http://") or src.startswith("https://")):
                errors.append(f"{loc}: source '{src}' is not an http(s) URL")

        if not isinstance(item.get("organizations"), list) or not item.get("organizations"):
            errors.append(f"{loc}: organizations must be a non-empty list")

    if errors:
        print(f"VALIDATION FAILED: {len(errors)} error(s)")
        for error in errors:
            print(f"  - {error}")
        return 1

    print(f"OK: {len(data)} results valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
