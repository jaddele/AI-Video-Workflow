#!/usr/bin/env python3
"""Local-first, cached GitHub repository discovery for AI Video Workflow.

The command searches the local capability catalog first. It contacts GitHub only
when there is no local match or --always-discover is supplied. It performs at
most one repository-search API request per run and never installs or executes
a discovered project.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from capability_search import DEFAULT_CATALOG, load_catalog, normalize, search_catalog

CACHE_FORMAT_VERSION = 1
DEFAULT_TTL_HOURS = 168
DEFAULT_LIMIT = 5
MAX_LIMIT = 10
MAX_QUERY_TERMS = 8
GITHUB_SEARCH_ENDPOINT = "https://api.github.com/search/repositories"


class DiscoveryError(RuntimeError):
    """A safe-to-display GitHub discovery or cache error."""


def utc_now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def isoformat(value: dt.datetime) -> str:
    return value.astimezone(dt.timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def parse_timestamp(value: str) -> dt.datetime:
    return dt.datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(dt.timezone.utc)


def default_cache_dir() -> Path:
    override = os.environ.get("AI_VIDEO_WORKFLOW_CACHE_DIR")
    if override:
        return Path(override).expanduser()
    if os.name == "nt" and os.environ.get("LOCALAPPDATA"):
        return Path(os.environ["LOCALAPPDATA"]) / "AI-Video-Workflow" / "cache" / "github-discovery"
    root = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")).expanduser()
    return root / "ai-video-workflow" / "github-discovery"


def build_search_query(query: str, *, language: str | None = None, min_stars: int = 0) -> str:
    tokens = normalize(query).split()
    if not tokens:
        raise ValueError("Search query must contain at least one word.")
    if len(tokens) > MAX_QUERY_TERMS:
        raise ValueError(f"Use at most {MAX_QUERY_TERMS} concise keywords; do not pass the full task description.")
    if min_stars < 0:
        raise ValueError("--min-stars cannot be negative.")
    parts = [" ".join(tokens), "archived:false", "is:public"]
    if min_stars:
        parts.append(f"stars:>={min_stars}")
    if language:
        if not re.fullmatch(r"[A-Za-z0-9_+#.-]{1,32}", language):
            raise ValueError("Invalid --language value.")
        parts.append(f"language:{language}")
    return " ".join(parts)


def cache_path(
    cache_dir: Path,
    search_query: str,
    *,
    sort: str,
    order: str,
    limit: int,
) -> Path:
    key_data = json.dumps(
        {"q": search_query, "sort": sort, "order": order, "per_page": limit},
        sort_keys=True,
        separators=(",", ":"),
    )
    key = hashlib.sha256(key_data.encode("utf-8")).hexdigest()[:24]
    return cache_dir / f"{key}.json"


def read_cache(path: Path) -> dict[str, Any] | None:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    if (
        not isinstance(payload, dict)
        or payload.get("format_version") != CACHE_FORMAT_VERSION
        or not isinstance(payload.get("results"), list)
        or not isinstance(payload.get("fetched_at"), str)
        or not isinstance(payload.get("expires_at"), str)
    ):
        return None
    return payload


def cache_is_fresh(payload: dict[str, Any], *, now: dt.datetime | None = None) -> bool:
    try:
        return parse_timestamp(payload["expires_at"]) > (now or utc_now())
    except (KeyError, TypeError, ValueError):
        return False


def write_cache(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    handle = tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        dir=path.parent,
        prefix=path.name + ".",
        suffix=".tmp",
        delete=False,
    )
    temp_path = Path(handle.name)
    try:
        with handle:
            json.dump(payload, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
        os.replace(temp_path, path)
    finally:
        try:
            temp_path.unlink(missing_ok=True)
        except OSError:
            pass


def compact_repository(item: dict[str, Any]) -> dict[str, Any]:
    license_info = item.get("license") or {}
    if not isinstance(license_info, dict):
        license_info = {}
    return {
        "full_name": item.get("full_name", ""),
        "name": item.get("name", ""),
        "description": item.get("description") or "",
        "url": item.get("html_url", ""),
        "stars": item.get("stargazers_count", 0),
        "forks": item.get("forks_count", 0),
        "language": item.get("language"),
        "license_spdx": license_info.get("spdx_id"),
        "license_status": "declared" if license_info.get("spdx_id") else "unverified",
        "updated_at": item.get("updated_at"),
        "pushed_at": item.get("pushed_at"),
        "archived": bool(item.get("archived", False)),
        "topics": item.get("topics", [])[:12] if isinstance(item.get("topics"), list) else [],
        "default_branch": item.get("default_branch"),
        "review_status": "candidate",
        "tested_in_workflow": False,
    }


def github_search(
    search_query: str,
    *,
    sort: str = "best-match",
    order: str = "desc",
    limit: int = DEFAULT_LIMIT,
    timeout: float = 8.0,
) -> dict[str, Any]:
    params: dict[str, str] = {"q": search_query, "per_page": str(limit)}
    if sort != "best-match":
        params["sort"] = sort
        params["order"] = order
    url = GITHUB_SEARCH_ENDPOINT + "?" + urllib.parse.urlencode(params)
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "AI-Video-Workflow-CapabilityDiscovery/1.0",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    request = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = json.loads(response.read().decode("utf-8"))
            response_headers = response.headers
    except urllib.error.HTTPError as exc:
        message = ""
        try:
            error_body = json.loads(exc.read().decode("utf-8"))
            message = str(error_body.get("message", ""))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError, AttributeError):
            pass
        if exc.code in (403, 429):
            message = "GitHub search rate limit or access limit reached."
        else:
            message = f"GitHub API returned HTTP {exc.code}" + (f": {message[:160]}" if message else ".")
        raise DiscoveryError(message) from exc
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise DiscoveryError(f"GitHub request failed: {exc}") from exc
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise DiscoveryError("GitHub returned a response that was not valid JSON.") from exc

    if not isinstance(body, dict):
        raise DiscoveryError("GitHub returned an unexpected response shape.")
    items = body.get("items")
    if not isinstance(items, list):
        raise DiscoveryError("GitHub response did not contain a repository results list.")

    remaining = response_headers.get("X-RateLimit-Remaining") if response_headers else None
    return {
        "results": [
            compact_repository(item)
            for item in items
            if isinstance(item, dict) and item.get("private") is False and item.get("visibility") == "public"
        ],
        "incomplete_results": bool(body.get("incomplete_results", False)),
        "rate_limit_remaining": remaining,
    }


def discover(
    query: str,
    records: list[dict[str, Any]],
    *,
    cache_dir: Path,
    limit: int = DEFAULT_LIMIT,
    domain: str | None = None,
    resource_type: str | None = None,
    status: str | None = None,
    include_inactive: bool = False,
    language: str | None = None,
    min_stars: int = 0,
    sort: str = "best-match",
    order: str = "desc",
    ttl_hours: int = DEFAULT_TTL_HOURS,
    refresh: bool = False,
    offline: bool = False,
    always_discover: bool = False,
    memory_dir: Path | None = None,
    memory_limit: int | None = None,
) -> dict[str, Any]:
    if limit < 1 or limit > MAX_LIMIT:
        raise ValueError(f"Limit must be between 1 and {MAX_LIMIT}.")
    if memory_limit is None:
        memory_limit = 2 if memory_dir is not None else 0
    if memory_limit < 0 or memory_limit > 5:
        raise ValueError("Memory limit must be between 0 and 5.")
    if memory_limit and memory_dir is None:
        raise ValueError("A positive memory limit requires an explicitly authorized memory directory.")
    if ttl_hours < 1:
        raise ValueError("--ttl-hours must be at least 1.")
    if sort not in {"best-match", "stars", "updated"}:
        raise ValueError("--sort must be best-match, stars, or updated.")
    if order not in {"asc", "desc"}:
        raise ValueError("--order must be asc or desc.")
    if refresh and offline:
        raise ValueError("--refresh and --offline cannot be used together.")

    memory_results = {"project_memory": [], "failure_memory": [], "memory_error": None}
    if memory_dir is not None and memory_limit:
        from workflow_memory import search_memories

        memory_results = search_memories(memory_dir, query, limit=memory_limit)
    local_results = search_catalog(
        records,
        query,
        domain=domain,
        resource_type=resource_type,
        status=status,
        include_inactive=include_inactive,
        limit=limit,
    )
    base: dict[str, Any] = {
        "query": query,
        "source": "catalog" if local_results else "none",
        "local_results": local_results,
        "project_memory": memory_results["project_memory"],
        "failure_memory": memory_results["failure_memory"],
        "memory_error": memory_results["memory_error"],
        "github_results": [],
        "network_requested": False,
        "cache": {"hit": False, "stale": False, "fetched_at": None, "expires_at": None},
        "github_search_query": None,
        "incomplete_results": False,
        "rate_limit_remaining": None,
        "error": None,
    }

    # A useful local match is the cheapest answer. Do not spend a network call
    # unless the caller explicitly asks to compare against fresh GitHub results.
    if local_results and not always_discover and not refresh:
        return base

    search_query = build_search_query(query, language=language, min_stars=min_stars)
    path = cache_path(cache_dir, search_query, sort=sort, order=order, limit=limit)
    cached = read_cache(path)
    base["github_search_query"] = search_query

    if offline:
        if cached is None:
            base["error"] = "No cached GitHub result is available for this query; offline mode made no network request."
            return base
        base.update(
            source="catalog+github_cache" if local_results else "github_cache",
            github_results=cached["results"],
            incomplete_results=bool(cached.get("incomplete_results", False)),
            cache={
                "hit": True,
                "stale": not cache_is_fresh(cached),
                "fetched_at": cached["fetched_at"],
                "expires_at": cached["expires_at"],
            },
            rate_limit_remaining=cached.get("rate_limit_remaining"),
        )
        return base

    if cached is not None and cache_is_fresh(cached) and not refresh:
        base.update(
            source="catalog+github_cache" if local_results else "github_cache",
            github_results=cached["results"],
            incomplete_results=bool(cached.get("incomplete_results", False)),
            cache={
                "hit": True,
                "stale": False,
                "fetched_at": cached["fetched_at"],
                "expires_at": cached["expires_at"],
            },
            rate_limit_remaining=cached.get("rate_limit_remaining"),
        )
        return base

    base["network_requested"] = True
    try:
        result = github_search(search_query, sort=sort, order=order, limit=limit)
        now = utc_now()
        stored = {
            "format_version": CACHE_FORMAT_VERSION,
            "search_query": search_query,
            "sort": sort,
            "order": order,
            "fetched_at": isoformat(now),
            "expires_at": isoformat(now + dt.timedelta(hours=ttl_hours)),
            **result,
        }
        try:
            write_cache(path, stored)
        except OSError as exc:
            base["error"] = f"Results fetched, but the cache could not be written: {exc}"
        base.update(
            source="catalog+github_live" if local_results else "github_live",
            github_results=result["results"],
            incomplete_results=result["incomplete_results"],
            rate_limit_remaining=result["rate_limit_remaining"],
            cache={
                "hit": False,
                "stale": False,
                "fetched_at": stored["fetched_at"],
                "expires_at": stored["expires_at"],
            },
        )
        return base
    except DiscoveryError as exc:
        if cached is not None:
            base.update(
                source="catalog+github_cache" if local_results else "github_cache",
                github_results=cached["results"],
                incomplete_results=bool(cached.get("incomplete_results", False)),
                cache={
                    "hit": True,
                    "stale": True,
                    "fetched_at": cached["fetched_at"],
                    "expires_at": cached["expires_at"],
                },
                rate_limit_remaining=cached.get("rate_limit_remaining"),
            )
        base["error"] = str(exc)
        return base


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Search the local capability catalog first, then use a cached GitHub repository search only when needed."
    )
    parser.add_argument("query", nargs="+", help="Use 2-5 concise capability keywords, not a full task description.")
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG, help="Local capability catalog JSON.")
    parser.add_argument("--cache-dir", type=Path, default=default_cache_dir(), help="User-local GitHub result cache directory.")
    parser.add_argument("--memory-dir", type=Path, help="Opt in to reading this authorized local project/failure memory directory.")
    parser.add_argument("--memory-limit", type=int, help="Local matches per memory type (0-5); defaults to 0, or 2 with --memory-dir. Positive values require --memory-dir.")
    parser.add_argument("--domain", help="Optional exact local catalog domain filter.")
    parser.add_argument("--type", "--resource-type", dest="resource_type", help="Optional local catalog resource type filter.")
    parser.add_argument("--status", help="Optional local catalog review status filter.")
    parser.add_argument("--include-inactive", action="store_true", help="Include deprecated/rejected local records.")
    parser.add_argument("--language", help="Optional GitHub language qualifier, e.g. TypeScript.")
    parser.add_argument("--min-stars", type=int, default=0, help="Optional GitHub minimum stars; default is no popularity threshold.")
    parser.add_argument("--sort", choices=("best-match", "stars", "updated"), default="best-match")
    parser.add_argument("--order", choices=("asc", "desc"), default="desc")
    parser.add_argument("--limit", type=int, default=DEFAULT_LIMIT, help=f"Maximum local/GitHub results (1-{MAX_LIMIT}, default {DEFAULT_LIMIT}).")
    parser.add_argument("--ttl-hours", type=int, default=DEFAULT_TTL_HOURS, help="GitHub cache lifetime in hours (default 168).")
    parser.add_argument("--refresh", action="store_true", help="Bypass a fresh cache and request GitHub once.")
    parser.add_argument("--offline", action="store_true", help="Never call GitHub; use any matching cached result.")
    parser.add_argument("--always-discover", action="store_true", help="Also query GitHub when local catalog matches exist.")
    parser.add_argument("--json", action="store_true", help="Print compact machine-readable JSON.")
    return parser


def print_human(payload: dict[str, Any]) -> None:
    projects = payload.get("project_memory", [])
    failures = payload.get("failure_memory", [])
    if projects:
        print(f"Project memory matches: {len(projects)}")
        for item in projects:
            print(f"- {item['project']} / {item['title']} [{item['confidence']}]")
            print(f"  {item['summary']}")
            for decision in item.get("decisions", [])[:2]:
                print(f"  Decision: {decision}")
    if failures:
        print(f"\nFailure memory matches: {len(failures)}")
        for item in failures:
            print(f"- {item['project']} / {item['title']} [{item['status']}; {item['confidence']}]")
            print(f"  Symptom: {item['symptom']}")
            print(f"  Cause: {item['cause']} | Resolution: {item['resolution']}")
    if payload.get("memory_error"):
        print(f"Memory notice: {payload['memory_error']}", file=sys.stderr)

    local = payload["local_results"]
    remote = payload["github_results"]
    if local:
        print(f"Local catalog matches: {len(local)}")
        for item in local:
            print(
                f"- {item['name']} [{item['review_status']}; license={item['license_status']}] "
                f"{item['repository']}"
            )
    if remote:
        source = payload["source"]
        age = "stale cache" if payload["cache"]["stale"] else (
            "cache" if payload["cache"]["hit"] else "live GitHub result"
        )
        print(f"\nGitHub candidates ({age}): {len(remote)}")
        for item in remote:
            description = re.sub(r"\s+", " ", item.get("description") or "").strip()
            if len(description) > 150:
                description = description[:147] + "..."
            print(
                f"- {item['full_name']} | stars={item['stars']} | "
                f"{item.get('language') or 'unknown language'} | "
                f"license={item.get('license_spdx') or 'unverified'}"
            )
            if description:
                print(f"  {description}")
            print(f"  {item['url']}")
        if payload["incomplete_results"]:
            print("  Note: GitHub marked these search results as incomplete.")
    if payload["error"]:
        print(f"Notice: {payload['error']}", file=sys.stderr)
    if not local and not remote and not payload["error"]:
        print("No local or GitHub matches. Try 2-5 more specific capability keywords.")
    if payload["rate_limit_remaining"] is not None:
        print(f"\nGitHub search requests remaining in current rate-limit window: {payload['rate_limit_remaining']}")


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    query = " ".join(args.query)
    try:
        records = load_catalog(args.catalog)
        payload = discover(
            query,
            records,
            cache_dir=args.cache_dir,
            limit=args.limit,
            domain=args.domain,
            resource_type=args.resource_type,
            status=args.status,
            include_inactive=args.include_inactive,
            language=args.language,
            min_stars=args.min_stars,
            sort=args.sort,
            order=args.order,
            ttl_hours=args.ttl_hours,
            refresh=args.refresh,
            offline=args.offline,
            always_discover=args.always_discover,
            memory_dir=args.memory_dir,
            memory_limit=args.memory_limit,
        )
    except (OSError, ValueError) as exc:
        print(f"capability-discovery: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
    else:
        print_human(payload)

    if payload["error"] and not payload["local_results"] and not payload["github_results"]:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
