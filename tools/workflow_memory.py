#!/usr/bin/env python3
"""Private, local-first project and failure memory for AI Video Workflow.

Memory stays in an ignored local directory by default. Search returns compact
matches only; it never reads chat logs, uploads data, or contacts the network.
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
from pathlib import Path
from typing import Any

from capability_search import collect_strings, normalize

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MEMORY_DIR = Path(
    os.environ.get("AI_VIDEO_WORKFLOW_MEMORY_DIR", ROOT / ".workflow-memory")
).expanduser()
PROJECT_FILE = "projects.json"
FAILURE_FILE = "failures.json"
STORE_VERSION = "1.0.0"
DEFAULT_LIMIT = 2
MAX_LIMIT = 5
MAX_TEXT_LENGTH = 5000


class MemoryError(ValueError):
    """A malformed or unsafe local memory operation."""


def today() -> str:
    return dt.date.today().isoformat()


def store_path(memory_dir: Path, record_type: str) -> Path:
    if record_type == "project":
        return memory_dir / PROJECT_FILE
    if record_type == "failure":
        return memory_dir / FAILURE_FILE
    raise ValueError("record_type must be project or failure")


def empty_store() -> dict[str, Any]:
    return {"memory_version": STORE_VERSION, "updated_at": today(), "records": []}


def _validate_text(value: Any, field: str, *, required: bool = True) -> str:
    if not isinstance(value, str):
        raise MemoryError(f"'{field}' must be text.")
    cleaned = value.strip()
    if required and not cleaned:
        raise MemoryError(f"'{field}' cannot be empty.")
    field_limit = {"project": 200, "title": 200, "source": 500, "tag": 100}.get(field, MAX_TEXT_LENGTH)
    if len(cleaned) > field_limit:
        raise MemoryError(f"'{field}' exceeds {field_limit} characters; store a concise summary.")
    return cleaned


def _validate_date(value: Any, field: str, *, optional: bool = False) -> None:
    if optional and value is None:
        return
    if not isinstance(value, str):
        raise MemoryError(f"'{field}' must be an ISO date.")
    try:
        dt.date.fromisoformat(value)
    except ValueError as exc:
        raise MemoryError(f"'{field}' must be an ISO date.") from exc


def _clean_text_list(values: list[str] | None, field: str) -> list[str]:
    if values is None:
        return []
    if not isinstance(values, list):
        raise MemoryError(f"'{field}' must be a list of text values.")
    return [_validate_text(value, field) for value in values]


def load_store(path: Path, record_type: str) -> dict[str, Any]:
    """Load one local store and validate its minimal invariants."""
    if not path.exists():
        return empty_store()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise MemoryError(f"{path.name} is not valid JSON: {exc}") from exc
    if not isinstance(data, dict) or not isinstance(data.get("records"), list):
        raise MemoryError(f"{path.name} must contain a records array.")
    seen: set[str] = set()
    for index, record in enumerate(data["records"]):
        if not isinstance(record, dict):
            raise MemoryError(f"{path.name} record {index} must be an object.")
        if record.get("record_type") != record_type:
            raise MemoryError(f"{path.name} record {index} has the wrong record_type.")
        record_id = record.get("id")
        if not isinstance(record_id, str) or not record_id.strip():
            raise MemoryError(f"{path.name} record {index} is missing id.")
        if record_id in seen:
            raise MemoryError(f"{path.name} contains duplicate id: {record_id}")
        seen.add(record_id)
        for field in ("project", "title", "source"):
            _validate_text(record.get(field), field)
        tags = record.get("tags")
        if not isinstance(tags, list) or any(not isinstance(tag, str) or not tag.strip() for tag in tags):
            raise MemoryError(f"{path.name} record {record_id} must have a tags array of non-empty strings.")
        status = record.get("status")
        allowed = {"active", "archived"} if record_type == "project" else {"open", "resolved", "obsolete"}
        if status not in allowed:
            raise MemoryError(f"{path.name} record {record_id} has invalid status.")
        if record_type == "project":
            _validate_text(record.get("summary"), "summary")
            if record.get("confidence") not in {"observed", "confirmed", "inferred"}:
                raise MemoryError(f"{path.name} record {record_id} has invalid confidence.")
        else:
            for field in ("symptom", "cause", "resolution"):
                _validate_text(record.get(field), field)
            if record.get("confidence") not in {"hypothesis", "observed", "confirmed"}:
                raise MemoryError(f"{path.name} record {record_id} has invalid confidence.")
            if status == "resolved" and record.get("confidence") != "confirmed":
                raise MemoryError(f"{path.name} record {record_id} is resolved but its confidence is not confirmed.")
            if record.get("severity") not in {"low", "medium", "high"}:
                raise MemoryError(f"{path.name} record {record_id} has invalid severity.")
        for field in ("created_at", "updated_at"):
            _validate_date(record.get(field), field)
        _validate_date(record.get("last_confirmed"), "last_confirmed", optional=True)
    return data


def write_store(path: Path, data: dict[str, Any]) -> None:
    """Atomically persist a local store."""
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
            json.dump(data, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
        os.replace(temp_path, path)
    finally:
        try:
            temp_path.unlink(missing_ok=True)
        except OSError:
            pass


def initialize(memory_dir: Path) -> list[Path]:
    """Create missing stores without overwriting existing memory."""
    memory_dir.mkdir(parents=True, exist_ok=True)
    created: list[Path] = []
    for record_type in ("project", "failure"):
        path = store_path(memory_dir, record_type)
        if not path.exists():
            write_store(path, empty_store())
            created.append(path)
        else:
            load_store(path, record_type)
    return created


def _record_fields(record: dict[str, Any], record_type: str) -> list[tuple[str, int, str]]:
    if record_type == "project":
        groups = [
            ("title", 12, record.get("title")),
            ("project", 10, record.get("project")),
            ("tags", 9, record.get("tags")),
            ("search_terms", 8, record.get("search_terms")),
            ("summary", 7, record.get("summary")),
            ("capabilities", 7, record.get("capabilities")),
            ("decisions", 6, record.get("decisions")),
            ("known_good", 5, record.get("known_good")),
            ("constraints", 4, record.get("constraints")),
            ("avoid", 4, record.get("avoid")),
        ]
    else:
        groups = [
            ("title", 12, record.get("title")),
            ("project", 10, record.get("project")),
            ("tags", 9, record.get("tags")),
            ("search_terms", 8, record.get("search_terms")),
            ("symptom", 8, record.get("symptom")),
            ("cause", 7, record.get("cause")),
            ("resolution", 7, record.get("resolution")),
            ("prevention", 6, record.get("prevention")),
            ("related_capability", 5, record.get("related_capability")),
        ]
    return [
        (name, weight, normalize(" ".join(collect_strings(value))))
        for name, weight, value in groups
        if value is not None
    ]


def _clip(value: Any, limit: int = 180) -> str:
    if not isinstance(value, str):
        return ""
    text = re.sub(r"\s+", " ", value).strip()
    return text if len(text) <= limit else text[: limit - 1] + "…"


def _compact(record: dict[str, Any], record_type: str, score: float) -> dict[str, Any]:
    common = {
        "id": record["id"],
        "record_type": record_type,
        "project": record["project"],
        "title": record["title"],
        "tags": record.get("tags", [])[:8],
        "confidence": record.get("confidence", "unknown"),
        "status": record.get("status", "unknown"),
        "updated_at": record.get("updated_at"),
        "source": _clip(record.get("source", ""), 140),
        "score": round(score, 2),
    }
    if record_type == "project":
        common.update({
            "summary": _clip(record.get("summary", ""), 220),
            "capabilities": [_clip(x, 140) for x in record.get("capabilities", [])[:3]],
            "decisions": [_clip(x, 120) for x in record.get("decisions", [])[:3]],
            "known_good": [_clip(x, 120) for x in record.get("known_good", [])[:3]],
            "constraints": [_clip(x, 100) for x in record.get("constraints", [])[:3]],
            "avoid": [_clip(x, 100) for x in record.get("avoid", [])[:3]],
        })
    else:
        common.update({
            "symptom": _clip(record.get("symptom", ""), 160),
            "cause": _clip(record.get("cause", ""), 160),
            "resolution": _clip(record.get("resolution", ""), 160),
            "prevention": _clip(record.get("prevention", ""), 120),
            "severity": record.get("severity", "unknown"),
        })
    return common


def search_records(
    records: list[dict[str, Any]],
    query: str,
    record_type: str,
    *,
    limit: int = DEFAULT_LIMIT,
) -> list[dict[str, Any]]:
    if limit < 0 or limit > MAX_LIMIT:
        raise ValueError(f"Limit must be between 0 and {MAX_LIMIT}.")
    normalized_query = normalize(query)
    query_tokens = normalized_query.split()
    if not query_tokens:
        raise ValueError("Search query must contain at least one searchable character.")
    ranked: list[tuple[float, dict[str, Any]]] = []
    for record in records:
        if record_type == "project" and record.get("status", "active") != "active":
            continue
        if record_type == "failure" and record.get("status", "open") not in {"open", "resolved"}:
            continue
        score = 0.0
        matched_tokens: set[str] = set()
        for _field, weight, field_text in _record_fields(record, record_type):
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
            if normalized_query in field_text:
                score += weight * 1.5
        if len(matched_tokens) != len(set(query_tokens)):
            continue
        confidence_bonus = {"confirmed": 1.5, "observed": 1.0, "hypothesis": 0.0, "inferred": 0.0}
        score += confidence_bonus.get(record.get("confidence"), 0.0)
        ranked.append((score, record))
    ranked.sort(key=lambda item: (-item[0], item[1].get("title", "").casefold(), item[1]["id"]))
    return [_compact(record, record_type, score) for score, record in ranked[:limit]]


def search_memories(memory_dir: Path, query: str, *, limit: int = DEFAULT_LIMIT) -> dict[str, Any]:
    if limit < 0 or limit > MAX_LIMIT:
        raise ValueError(f"Memory limit must be between 0 and {MAX_LIMIT}.")
    payload: dict[str, Any] = {
        "project_memory": [],
        "failure_memory": [],
        "memory_error": None,
    }
    if limit == 0:
        return payload
    errors: list[str] = []
    for record_type, key in (("project", "project_memory"), ("failure", "failure_memory")):
        try:
            data = load_store(store_path(memory_dir, record_type), record_type)
            payload[key] = search_records(data["records"], query, record_type, limit=limit)
        except (OSError, MemoryError, ValueError) as exc:
            errors.append(f"{record_type}: {exc}")
    if errors:
        payload["memory_error"] = "; ".join(errors)
    return payload


def slug_id(project: str, title: str, record_type: str) -> str:
    raw = normalize(f"{project} {title}")
    slug = re.sub(r"[^a-z0-9]+", "-", raw).strip("-")[:48]
    suffix = hashlib.sha1(f"{project}|{title}|{record_type}".encode("utf-8")).hexdigest()[:6]
    return f"{slug or 'memory'}-{suffix}"


def _add_record(memory_dir: Path, record_type: str, record: dict[str, Any]) -> str:
    initialize(memory_dir)
    path = store_path(memory_dir, record_type)
    data = load_store(path, record_type)
    if any(item["id"] == record["id"] for item in data["records"]):
        raise MemoryError(f"Memory id already exists: {record['id']}. Use a new title or edit the local JSON intentionally.")
    data["records"].append(record)
    data["updated_at"] = today()
    write_store(path, data)
    return record["id"]


def add_project_memory(
    memory_dir: Path,
    *,
    project: str,
    title: str,
    summary: str,
    tags: list[str],
    source: str,
    confidence: str = "observed",
    decisions: list[str] | None = None,
    capabilities: list[str] | None = None,
    known_good: list[str] | None = None,
    constraints: list[str] | None = None,
    avoid: list[str] | None = None,
    last_confirmed: str | None = None,
) -> str:
    if confidence not in {"observed", "confirmed", "inferred"}:
        raise MemoryError("Project confidence must be observed, confirmed, or inferred.")
    if not tags:
        raise MemoryError("At least one --tag is required.")
    record = {
        "id": slug_id(project, title, "project"),
        "record_type": "project",
        "project": _validate_text(project, "project"),
        "title": _validate_text(title, "title"),
        "summary": _validate_text(summary, "summary"),
        "tags": list(dict.fromkeys(_validate_text(x, "tag") for x in tags)),
        "search_terms": [],
        "decisions": _clean_text_list(decisions, "decision"),
        "capabilities": _clean_text_list(capabilities, "capability"),
        "known_good": _clean_text_list(known_good, "known_good"),
        "constraints": _clean_text_list(constraints, "constraint"),
        "avoid": _clean_text_list(avoid, "avoid"),
        "confidence": confidence,
        "status": "active",
        "created_at": today(),
        "updated_at": today(),
        "last_confirmed": last_confirmed,
        "source": _validate_text(source, "source"),
    }
    _validate_date(last_confirmed, "last_confirmed", optional=True)
    return _add_record(memory_dir, "project", record)


def add_failure_memory(
    memory_dir: Path,
    *,
    project: str,
    title: str,
    symptom: str,
    cause: str,
    resolution: str,
    tags: list[str],
    source: str,
    prevention: str = "",
    related_capability: str = "",
    confidence: str = "observed",
    status: str = "open",
    severity: str = "medium",
    last_confirmed: str | None = None,
) -> str:
    if confidence not in {"hypothesis", "observed", "confirmed"}:
        raise MemoryError("Failure confidence must be hypothesis, observed, or confirmed.")
    if status not in {"open", "resolved", "obsolete"}:
        raise MemoryError("Failure status must be open, resolved, or obsolete.")
    if status == "resolved" and confidence != "confirmed":
        raise MemoryError("Resolved failures require confidence=confirmed; otherwise keep status=open.")
    if severity not in {"low", "medium", "high"}:
        raise MemoryError("Failure severity must be low, medium, or high.")
    if not tags:
        raise MemoryError("At least one --tag is required.")
    record = {
        "id": slug_id(project, title, "failure"),
        "record_type": "failure",
        "project": _validate_text(project, "project"),
        "title": _validate_text(title, "title"),
        "symptom": _validate_text(symptom, "symptom"),
        "cause": _validate_text(cause, "cause"),
        "resolution": _validate_text(resolution, "resolution"),
        "prevention": _validate_text(prevention, "prevention", required=False),
        "related_capability": _validate_text(related_capability, "related_capability", required=False),
        "tags": list(dict.fromkeys(_validate_text(x, "tag") for x in tags)),
        "search_terms": [],
        "confidence": confidence,
        "status": status,
        "severity": severity,
        "created_at": today(),
        "updated_at": today(),
        "last_confirmed": last_confirmed,
        "source": _validate_text(source, "source"),
    }
    _validate_date(last_confirmed, "last_confirmed", optional=True)
    return _add_record(memory_dir, "failure", record)


def update_memory(
    memory_dir: Path,
    record_id: str,
    *,
    updates: dict[str, Any],
    append_values: dict[str, list[str]] | None = None,
) -> bool:
    """Update one record deliberately; list values are appended without duplicates."""
    append_values = append_values or {}
    if not any(value is not None for value in updates.values()) and not any(append_values.values()):
        raise MemoryError("Provide at least one field to update.")
    for record_type in ("project", "failure"):
        path = store_path(memory_dir, record_type)
        data = load_store(path, record_type)
        for record in data["records"]:
            if record["id"] != record_id:
                continue
            allowed = (
                {"summary", "confidence", "last_confirmed"}
                if record_type == "project"
                else {"symptom", "cause", "resolution", "prevention", "related_capability", "confidence", "status", "severity", "last_confirmed"}
            )
            for field, value in updates.items():
                if value is None:
                    continue
                if field not in allowed:
                    raise MemoryError(f"Field '{field}' cannot be updated on a {record_type} record.")
                if field == "confidence":
                    choices = {"observed", "confirmed", "inferred"} if record_type == "project" else {"hypothesis", "observed", "confirmed"}
                    if value not in choices:
                        raise MemoryError(f"Invalid confidence for {record_type} memory.")
                elif field == "status":
                    if value not in {"open", "resolved", "obsolete"}:
                        raise MemoryError("Invalid failure status.")
                elif field == "severity":
                    if value not in {"low", "medium", "high"}:
                        raise MemoryError("Invalid failure severity.")
                elif field == "last_confirmed":
                    _validate_date(value, field, optional=True)
                else:
                    _validate_text(value, field, required=(field not in {"prevention", "related_capability"}))
                record[field] = value
            allowed_lists = (
                {"decisions", "capabilities", "known_good", "constraints", "avoid", "tags"}
                if record_type == "project"
                else {"tags"}
            )
            for field, values in append_values.items():
                if field not in allowed_lists:
                    raise MemoryError(f"List field '{field}' cannot be updated on a {record_type} record.")
                cleaned = _clean_text_list(values, field)
                current = record.setdefault(field, [])
                for value in cleaned:
                    if value not in current:
                        current.append(value)
            if record_type == "failure" and record.get("status") == "resolved" and record.get("confidence") != "confirmed":
                raise MemoryError("Resolved failures require confidence=confirmed.")
            record["updated_at"] = today()
            data["updated_at"] = today()
            write_store(path, data)
            load_store(path, record_type)
            return True
    return False


def find_memory(memory_dir: Path, record_id: str) -> dict[str, Any] | None:
    for record_type in ("project", "failure"):
        data = load_store(store_path(memory_dir, record_type), record_type)
        for record in data["records"]:
            if record["id"] == record_id:
                return record
    return None


def archive_memory(memory_dir: Path, record_id: str) -> bool:
    for record_type in ("project", "failure"):
        path = store_path(memory_dir, record_type)
        data = load_store(path, record_type)
        for record in data["records"]:
            if record["id"] == record_id:
                record["status"] = "archived" if record_type == "project" else "obsolete"
                record["updated_at"] = today()
                data["updated_at"] = today()
                write_store(path, data)
                return True
    return False


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Search and maintain private, local project/failure memory (no network access)."
    )
    parser.add_argument("--memory-dir", type=Path, default=DEFAULT_MEMORY_DIR, help="Private memory directory.")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("init", help="Create missing empty local memory stores.")

    search = sub.add_parser("search", help="Search both memory stores.")
    search.add_argument("query", nargs="+")
    search.add_argument("--limit", type=int, default=DEFAULT_LIMIT)
    search.add_argument("--json", action="store_true")

    project = sub.add_parser("record-project", help="Record a concise project decision or reusable capability.")
    project.add_argument("--project", required=True)
    project.add_argument("--title", required=True)
    project.add_argument("--summary", required=True)
    project.add_argument("--tag", action="append", required=True)
    project.add_argument("--decision", action="append", default=[])
    project.add_argument("--capability", action="append", default=[], help="Reusable capability entry: capability -> tool -> status -> note.")
    project.add_argument("--known-good", action="append", default=[])
    project.add_argument("--constraint", action="append", default=[])
    project.add_argument("--avoid", action="append", default=[])
    project.add_argument("--source", required=True)
    project.add_argument("--confidence", choices=("observed", "confirmed", "inferred"), default="observed")
    project.add_argument("--last-confirmed")

    failure = sub.add_parser("record-failure", help="Record a failure observation, hypothesis, or verified resolution.")
    failure.add_argument("--project", required=True)
    failure.add_argument("--title", required=True)
    failure.add_argument("--symptom", required=True)
    failure.add_argument("--cause", required=True)
    failure.add_argument("--resolution", required=True)
    failure.add_argument("--prevention", default="")
    failure.add_argument("--related-capability", default="")
    failure.add_argument("--tag", action="append", required=True)
    failure.add_argument("--source", required=True)
    failure.add_argument("--confidence", choices=("hypothesis", "observed", "confirmed"), default="observed")
    failure.add_argument("--status", choices=("open", "resolved", "obsolete"), default="open")
    failure.add_argument("--severity", choices=("low", "medium", "high"), default="medium")
    failure.add_argument("--last-confirmed")

    update_project = sub.add_parser("update-project", help="Update a project decision or capability by id.")
    update_project.add_argument("id")
    update_project.add_argument("--summary")
    update_project.add_argument("--confidence", choices=("observed", "confirmed", "inferred"))
    update_project.add_argument("--last-confirmed")
    update_project.add_argument("--tag", action="append", default=[])
    update_project.add_argument("--decision", action="append", default=[])
    update_project.add_argument("--capability", action="append", default=[])
    update_project.add_argument("--known-good", action="append", default=[])
    update_project.add_argument("--constraint", action="append", default=[])
    update_project.add_argument("--avoid", action="append", default=[])

    update_failure = sub.add_parser("update-failure", help="Update a failure after further diagnosis or verification.")
    update_failure.add_argument("id")
    update_failure.add_argument("--symptom")
    update_failure.add_argument("--cause")
    update_failure.add_argument("--resolution")
    update_failure.add_argument("--prevention")
    update_failure.add_argument("--related-capability")
    update_failure.add_argument("--confidence", choices=("hypothesis", "observed", "confirmed"))
    update_failure.add_argument("--status", choices=("open", "resolved", "obsolete"))
    update_failure.add_argument("--severity", choices=("low", "medium", "high"))
    update_failure.add_argument("--last-confirmed")
    update_failure.add_argument("--tag", action="append", default=[])

    show = sub.add_parser("show", help="Show one full memory record by id.")
    show.add_argument("id")

    archive = sub.add_parser("archive", help="Hide an old project record or obsolete failure record.")
    archive.add_argument("id")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "init":
            created = initialize(args.memory_dir)
            print(f"Memory directory: {args.memory_dir}")
            print("Created: " + (", ".join(path.name for path in created) if created else "no files; stores already exist"))
            return 0
        if args.command == "search":
            result = search_memories(args.memory_dir, " ".join(args.query), limit=args.limit)
            if args.json:
                print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))
            else:
                for key, label in (("project_memory", "Project memory"), ("failure_memory", "Failure memory")):
                    print(f"{label}: {len(result[key])}")
                    for item in result[key]:
                        if key == "project_memory":
                            print(f"- {item['project']} / {item['title']} [{item['confidence']}] {item['summary']}")
                        else:
                            print(f"- {item['project']} / {item['title']} [{item['confidence']}]")
                            print(f"  Symptom: {item['symptom']} | Cause: {item['cause']} | Fix: {item['resolution']}")
                if result["memory_error"]:
                    print(f"Notice: {result['memory_error']}", file=sys.stderr)
            return 0
        if args.command == "record-project":
            record_id = add_project_memory(
                args.memory_dir,
                project=args.project,
                title=args.title,
                summary=args.summary,
                tags=args.tag,
                source=args.source,
                confidence=args.confidence,
                decisions=args.decision,
                capabilities=args.capability,
                known_good=args.known_good,
                constraints=args.constraint,
                avoid=args.avoid,
                last_confirmed=args.last_confirmed,
            )
            print(f"Recorded project memory: {record_id}")
            return 0
        if args.command == "record-failure":
            record_id = add_failure_memory(
                args.memory_dir,
                project=args.project,
                title=args.title,
                symptom=args.symptom,
                cause=args.cause,
                resolution=args.resolution,
                prevention=args.prevention,
                related_capability=args.related_capability,
                tags=args.tag,
                source=args.source,
                confidence=args.confidence,
                status=args.status,
                severity=args.severity,
                last_confirmed=args.last_confirmed,
            )
            print(f"Recorded failure memory: {record_id}")
            return 0
        if args.command == "update-project":
            changed = update_memory(
                args.memory_dir,
                args.id,
                updates={"summary": args.summary, "confidence": args.confidence, "last_confirmed": args.last_confirmed},
                append_values={
                    "tags": args.tag,
                    "decisions": args.decision,
                    "capabilities": args.capability,
                    "known_good": args.known_good,
                    "constraints": args.constraint,
                    "avoid": args.avoid,
                },
            )
            if not changed:
                print(f"Memory id not found: {args.id}", file=sys.stderr)
                return 1
            print(f"Updated project memory: {args.id}")
            return 0
        if args.command == "update-failure":
            changed = update_memory(
                args.memory_dir,
                args.id,
                updates={
                    "symptom": args.symptom,
                    "cause": args.cause,
                    "resolution": args.resolution,
                    "prevention": args.prevention,
                    "related_capability": args.related_capability,
                    "confidence": args.confidence,
                    "status": args.status,
                    "severity": args.severity,
                    "last_confirmed": args.last_confirmed,
                },
                append_values={"tags": args.tag},
            )
            if not changed:
                print(f"Memory id not found: {args.id}", file=sys.stderr)
                return 1
            print(f"Updated failure memory: {args.id}")
            return 0
        if args.command == "show":
            record = find_memory(args.memory_dir, args.id)
            if record is None:
                print(f"Memory id not found: {args.id}", file=sys.stderr)
                return 1
            print(json.dumps(record, ensure_ascii=False, indent=2))
            return 0
        if args.command == "archive":
            if not archive_memory(args.memory_dir, args.id):
                print(f"Memory id not found: {args.id}", file=sys.stderr)
                return 1
            print(f"Archived memory: {args.id}")
            return 0
    except (OSError, MemoryError, ValueError) as exc:
        print(f"workflow-memory: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
