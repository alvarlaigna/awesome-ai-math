#!/usr/bin/env python3
"""Check that every DOI resolves and that its registered title matches ours.

Needs network access to doi.org, so it runs in CI rather than in the offline
validator. No external dependencies. Exits 0 on success, 1 on failure.
"""
import json
import re
import sys
import time
import unicodedata
import urllib.request
from pathlib import Path

RESULTS = Path(__file__).resolve().parent.parent / "data" / "results.json"
HEADERS = {
    "Accept": "application/vnd.citationstyles.csl+json",
    "User-Agent": "awesome-ai-math (https://github.com/alvarlaigna/awesome-ai-math)",
}


def registered_title(doi, attempts=3):
    request = urllib.request.Request(f"https://doi.org/{doi}", headers=HEADERS)
    for attempt in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return json.load(response)["title"]
        except OSError:
            if attempt == attempts:
                raise
            time.sleep(5 * attempt)


def normalize(title):
    """Keep letters and digits only, so markup and dash styles do not matter."""
    text = re.sub(r"<[^>]+>", "", title)
    text = unicodedata.normalize("NFKD", text).lower()
    return re.sub(r"[^a-z0-9]", "", text)


def main() -> int:
    results = json.loads(RESULTS.read_text(encoding="utf-8"))
    expected = {
        ref["doi"]: ref.get("title", "")
        for result in results for ref in result["references"] if "doi" in ref
    }
    failures = 0
    for doi, title in expected.items():
        try:
            actual = registered_title(doi)
        except (OSError, ValueError, KeyError) as exc:
            failures += 1
            print(f"FAIL {doi}: {exc}")
            continue
        if normalize(actual) == normalize(title):
            print(f"ok   {doi}")
        else:
            failures += 1
            print(f"FAIL {doi}: registered title is '{actual}', ours is '{title}'")
    print(f"{len(expected) - failures} of {len(expected)} DOIs match")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
