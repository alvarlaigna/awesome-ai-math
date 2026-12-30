#!/usr/bin/env python3
"""Validate data/results.json.

Field names and allowed values come from data/schema.json. The rules below cover
what a schema cannot express: agreement between fields. No external
dependencies. Exits 0 on success, 1 on failure.
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"

SCOPES = {
    "NONE": {None},
    "STATEMENT_ONLY": {"STATEMENT_ONLY"},
    "PARTIAL": {"PARTIAL", "CONDITIONAL"},
    "FORMALLY_VERIFIED": {"FULL"},
    "INDEPENDENTLY_RECHECKED": {"FULL"},
}
MANUSCRIPTS = {"PREPRINT", "TECHNICAL_REPORT", "JOURNAL_ARTICLE"}
ARXIV_RE = re.compile(r"arxiv\.org/abs/(\d{4}\.\d{5})")


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def check_fields(obj, schema):
    """Check required and unknown fields, enums, and patterns."""
    props = schema["properties"]
    for key in schema["required"]:
        if obj.get(key) in (None, "", []):
            yield f"missing required field '{key}'"
    for key, value in obj.items():
        if key not in props:
            yield f"unknown field '{key}'"
            continue
        allowed = props[key].get("enum")
        if allowed and value not in allowed:
            yield f"{key} '{value}' not in {allowed}"
        pattern = props[key].get("pattern")
        if pattern and not re.search(pattern, str(value)):
            yield f"{key} '{value}' must match {pattern}"


def check_reference(ref):
    url, doi = ref.get("url", ""), ref.get("doi")
    if not url.startswith(("http://", "https://")):
        yield f"'{url}' is not an http(s) URL"
    arxiv = ARXIV_RE.search(url)
    if arxiv and doi != f"10.48550/arXiv.{arxiv[1]}":
        yield f"{url} needs doi 10.48550/arXiv.{arxiv[1]}"
    if ref.get("type") == "JOURNAL_ARTICLE" and not doi:
        yield f"{url} is a journal article without a doi"
    if doi and not ref.get("title"):
        yield f"{url} has a doi but no title"


def check_result(item, organizations):
    """Check that the fields of one result agree with each other."""
    refs = item.get("references", [])
    roles = {r.get("role") for r in refs}
    primary = {r.get("type") for r in refs if r.get("role") == "PRIMARY_RESEARCH"}
    status = item.get("publication_status")
    formal = item.get("formal_verification")

    for name in item.get("organizations", []):
        if name not in organizations:
            yield f"organization '{name}' is not in organizations.json"
    try:
        date.fromisoformat(item.get("publication_date", ""))
    except ValueError:
        yield "publication_date is not a calendar date"
    urls = [r.get("url", "") for r in refs]
    if item.get("sources") != urls:
        yield "sources must list the reference URLs in the same order"
    if len(set(urls)) != len(urls):
        yield "the same URL is listed twice"
    for arxiv in re.findall(r"\b\d{4}\.\d{5}\b", item.get("notes", "")):
        if not any(arxiv in url for url in urls):
            yield f"arXiv:{arxiv} is in the notes but not in references"

    if formal in SCOPES and item.get("verification_scope") not in SCOPES[formal]:
        yield f"verification_scope '{item.get('verification_scope')}' does not fit {formal}"
    if formal == "INDEPENDENTLY_RECHECKED" and "INDEPENDENT_VERIFICATION" not in roles:
        yield f"{formal} needs an INDEPENDENT_VERIFICATION reference"

    if status == "PEER_REVIEWED" and "JOURNAL_ARTICLE" not in primary:
        yield f"{status} needs a JOURNAL_ARTICLE with role PRIMARY_RESEARCH"
    if status == "PREPRINT" and not primary & MANUSCRIPTS:
        yield f"{status} needs a manuscript with role PRIMARY_RESEARCH"
    if status == "ANNOUNCED" and primary & MANUSCRIPTS:
        yield f"{status} conflicts with a manuscript with role PRIMARY_RESEARCH"


def validate(results, schema, organizations):
    ref_schema = schema["properties"]["references"]["items"]
    seen, previous = set(), "9999"
    for item in results:
        rid = item.get("id", "?")
        errors = [*check_fields(item, schema), *check_result(item, organizations)]
        for ref in item.get("references", []):
            errors += [*check_fields(ref, ref_schema), *check_reference(ref)]
        if rid in seen:
            errors.append("duplicate id")
        if item.get("publication_date", "") > previous:
            errors.append("out of order, newest results come first")
        seen.add(rid)
        previous = item.get("publication_date", "")
        yield from (f"{rid}: {error}" for error in errors)


def main() -> int:
    results = load("results.json")
    organizations = {o["name"] for o in load("organizations.json")}
    errors = list(validate(results, load("schema.json"), organizations))
    if errors:
        print(f"VALIDATION FAILED: {len(errors)} error(s)")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"OK: {len(results)} results valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
