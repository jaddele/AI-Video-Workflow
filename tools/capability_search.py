#!/usr/bin/env python3
"""Offline keyword search for the AI Video Workflow capability catalog.

This tool reads only the local JSON catalog. It does not call GitHub, install
packages, execute repository code, or make a recommendation on its own.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

DEFAULT_CATALOG = (
    Path(__file__).resolve().parents[1]
    / "resources"
    / "capability-catalog.json"
)
INACTIVE_STATUSES = {"deprecated", "rejected"}


def normalize(value: str) -> str:
    """Normalize text while retaining Unicode letters and digits."""
    return " ".join(re.sub(r"[^\w]+", " ", value.casefold(), flags=re.UNICODE).split())


def collect_strings(value: Any) -> list[str]:
    """Flatten nested strings from catalog metadata."""
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [part for item in value for part in collect_strings(item)]
    if isinstance(value, dict):
        return [part for item in value.values() for part in collect_strings(item)]
    return []


def load_catalog(path: Path) -> list[dict[str, Any]]:
    """Load and minimally validate a catalog without third-party packages."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Catalog is not valid JSON: {exc}") from exc

    if not isinstance(data, dict) or not isinstance(data.get("records"), list):
        raise ValueError("Catalog must be an object containing a records array.")

    records = data["records"]
    seen_ids: set[str] = set()
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise ValueError(f"Record {index} must be an object.")
        for field in ("id", "name", "repository"):
            if not isinstance(record.get(field), str) or not record[field].strip():
                raise ValueError(f"Record {index} is missing a non-empty '{field}'.")
        if record["id"] in seen_ids:
            raise ValueError(f"Duplicate resource id: {record['id']}")
        seen_ids.add(record["id"])
    return records


def _search_fields(record: dict[str, Any]) -> list[tuple[str, int, str]]:
    """Return searchable field groups and their relative ranking weights."""
    fields = (
        ("name", 10, record.get("name")),
        ("id", 9, record.get("id")),
        ("repository", 8, record.get("repository")),
        ("capabilities", 8, record.get("capabilities")),
        ("search_terms", 7, record.get("search_terms")),
        ("domains", 5, record.get("domains")),
        ("resource_type", 4, record.get("resource_type")),
        ("selection_hints", 2, record.get("selection_hints")),
    )
    return [
        (name, weight, normalize(" ".join(collect_strings(value))))
        for name, weight, value in fields
        if value is not None
    ]


def search_catalog(
    records: list[dict[str, Any]],
    query: str,
    *,
    domain: str | None = None,
    resource_type: str | None = None,
    status: str | None = None,
    include_inactive: bool = False,
    limit: int = 10,
) -> list[dict[str, Any]]:
    """Rank local catalog records using deterministic lexical matching."""
    normalized_query = normalize(query)
    query_tokens = normalized_query.split()
    if not query_tokens:
        raise ValueError("Search query must contain at least one searchable character.")
    if limit < 1:
        raise ValueError("Limit must be at least 1.")

    domain_filter = normalize(domain) if domain else None
    type_filter = normalize(resource_type) if resource_type else None
    status_filter = normalize(status) if status else None
    ranked: list[dict[str, Any]] = []

    for record in records:
        review_status = normalize(str(record.get("review", {}).get("status", "unknown")))
        if not include_inactive and not status_filter and review_status in INACTIVE_STATUSES:
            continue
        if status_filter and review_status != status_filter:
            continue
        if type_filter and normalize(str(record.get("resource_type", ""))) != type_filter:
            continue
        if domain_filter:
            domains = [normalize(item) for item in collect_strings(record.get("domains", []))]
            if domain_filter not in domains:
                continue

        score = 0.0
        matched_fields: list[str] = []
        matched_tokens: set[str] = set()
        for field_name, weight, field_text in _search_fields(record):
            if not field_text:
                continue
            field_tokens = set(field_text.split())
            hits = {
                token for token in query_tokens
                if token in field_tokens or (not token.isascii() and token in field_text)
            }
            if hits:
                matched_tokens.update(hits)
                score += weight * len(hits) / len(query_tokens)
                matched_fields.append(field_name)
            if normalized_query in field_text:
                score += weight * 2
                if field_name not in matched_fields:
                    matched_fields.append(field_name)

        # Require every query term to match somewhere in the record. This keeps
        # broad multi-word queries from returning noisy one-word coincidences.
        if len(matched_tokens) != len(set(query_tokens)):
            continue

        ranked.append(
            {
                "id": record["id"],
                "name": record["name"],
                "repository": record["repository"],
                "url": record.get("url", ""),
                "resource_type": record.get("resource_type", "unknown"),
                "domains": record.get("domains", []),
                "capabilities": record.get("capabilities", []),
                "review_status": review_status or "unknown",
                "license_status": record.get("license", {}).get("status", "unknown"),
                "license_recorded_value": record.get("license", {}).get("recorded_value", "not recorded"),
                "reviewed_at": record.get("review", {}).get("last_reviewed"),
                "tested_in_workflow": bool(record.get("review", {}).get("tested_in_workflow", False)),
                "upstream_checked_at": record.get("upstream", {}).get("checked_at"),
                "upstream_pushed_at": record.get("upstream", {}).get("pushed_at"),
                "latest_release_tag": record.get("upstream", {}).get("latest_release_tag"),
                "score": round(score, 2),
                "matched_fields": matched_fields,
                "matched_tokens": sorted(matched_tokens),
            }
        )

    ranked.sort(key=lambda item: (-item["score"], item["name"].casefold(), item["id"]))
    return ranked[:limit]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Search the local AI Video Workflow capability catalog (offline keyword search)."
    )
    parser.add_argument("query", nargs="+", help="Task, capability, tool, or keyword to search for.")
    parser.add_argument(
        "--catalog",
        type=Path,
        default=DEFAULT_CATALOG,
        help=f"Catalog JSON path (default: {DEFAULT_CATALOG}).",
    )
    parser.add_argument("--domain", help="Filter by an exact domain label, e.g. audio.")
    parser.add_argument(
        "--type",
        "--resource-type",
        dest="resource_type",
        help="Filter by resource type, e.g. library or cli-tool.",
    )
    parser.add_argument("--status", help="Filter by review status, e.g. candidate or tested.")
    parser.add_argument(
        "--include-inactive",
        action="store_true",
        help="Include resources marked deprecated or rejected.",
    )
    parser.add_argument("--limit", type=int, default=10, help="Maximum results to show (default: 10).")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    query = " ".join(args.query)

    try:
        records = load_catalog(args.catalog)
        results = search_catalog(
            records,
            query,
            domain=args.domain,
            resource_type=args.resource_type,
            status=args.status,
            include_inactive=args.include_inactive,
            limit=args.limit,
        )
    except (OSError, ValueError) as exc:
        print(f"capability-search: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(
            json.dumps(
                {"query": query, "catalog": str(args.catalog), "result_count": len(results), "results": results},
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0

    if not results:
        print(f'No local catalog matches for: "{query}"')
        print("Next step: run a focused GitHub repository search; do not install a result automatically.")
        return 0

    print(f'Local catalog matches for: "{query}" ({len(results)} shown)')
    for index, item in enumerate(results, start=1):
        print(f'\n{index}. {item["name"]} [{item["id"]}]  score={item["score"]}')
        print(f'   Repository: {item["repository"]}')
        print(f'   Type/domains: {item["resource_type"]} / {", ".join(item["domains"])}')
        print(f'   Capabilities: {", ".join(item["capabilities"])}')
        print(
            f'   Review: {item["review_status"]} ({item["reviewed_at"] or "not reviewed"}) | '
            f'License: {item["license_status"]} ({item["license_recorded_value"]})'
        )
        print(f'   Matched: {", ".join(item["matched_fields"])}')
    print("\nNote: lexical matches are discovery hints, not quality rankings or approval to install/use.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
