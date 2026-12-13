"""Reconcile one claim-evidence entry with a source-register entry."""

from datetime import date
import re

DESCRIPTION = (
    "Compare selected LexThesis claim and register fields. Use the register key as "
    "source_reference, ISO dates and blank strings for gaps. Omit thesis prose and names."
)
_CLAIM = "source_reference source_url jurisdiction exact_pinpoint source_version_or_date law_as_of verified_on"
_SOURCE = "key url jurisdiction version verified_on"


def _fields(names):
    return {"type": "object", "additionalProperties": False, "required": names.split(),
            "properties": {k: {"type": "string", "maxLength": 1024} for k in names.split()}}


SCHEMA = {
    "type": "object", "additionalProperties": False, "required": ["claim", "source"],
    "properties": {"claim": _fields(_CLAIM), "source": _fields(_SOURCE)},
}
EXAMPLE = {
    "claim": {"source_reference": "example", "source_url": "https://example.org/v1",
              "jurisdiction": "Example", "exact_pinpoint": "s 4(1)", "source_version_or_date": "v1",
              "law_as_of": "2025-12-31", "verified_on": "2025-09-01"},
    "source": {"key": "example", "url": "https://example.org/v2",
               "jurisdiction": "Example", "version": "v2", "verified_on": "2026-01-12"},
}


def _date(value):
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        try:
            return date.fromisoformat(value)
        except ValueError:
            pass
    return None


def analyse(data: dict) -> dict:
    claim, source = data["claim"], data["source"]
    missing = [f"{record}.{key}" for record in ("claim", "source")
               for key, value in data[record].items() if not value.strip()]
    differences = []
    for left, right in (("source_reference", "key"), ("source_url", "url"),
                        ("jurisdiction", "jurisdiction"), ("source_version_or_date", "version")):
        a, b = claim[left].strip(), source[right].strip()
        if a and b and a != b:
            differences.append([f"claim.{left}", f"source.{right}"])

    dates, review = {}, []
    for record, key in (("claim", "law_as_of"), ("claim", "verified_on"), ("source", "verified_on")):
        field = f"{record}.{key}"
        dates[field] = _date(data[record][key].strip())
        if not dates[field] and field not in missing:
            review.append(f"Use a valid YYYY-MM-DD date for {field}.")
    for field in ("claim.verified_on", "source.verified_on"):
        cutoff = dates["claim.law_as_of"]
        if cutoff and dates[field] and dates[field] < cutoff:
            review.append(f"{field} predates the legal cut-off. Check developments through that date.")
    if (dates["claim.verified_on"] and dates["source.verified_on"]
            and dates["claim.verified_on"] < dates["source.verified_on"]):
        review.append("The register was checked later. Revisit the cited passage and verification scope.")
    return {
        "missing": missing, "literal_differences": differences, "date_review": review,
        "next_check": "Compare the pinpoint with the version in force at the cut-off. Record limitations "
                      "and contrary authority. Matching labels alone cannot establish legal support.",
    }
