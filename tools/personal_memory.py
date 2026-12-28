"""Opt-in, read-only handoff to a host's authorized private Git connection."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Protocol

MANIFEST = "integrations/ai-video-workflow.yaml"
SCHEMA = Path(__file__).resolve().parents[1] / "resources/personal-memory-integration.schema.json"


class Remote(Protocol):
    """Bound by the host to one authorized private repository and revision."""

    def resolve_commit(self) -> str: ...

    def read_blob(self, commit: str, path: str) -> bytes | None:
        """Return regular blob bytes, None for confirmed absence; raise on access errors."""
        ...


@dataclass(frozen=True)
class Status:
    context: str
    reason: str

    def can_proceed(self, *, requires_personal: bool) -> bool:
        return not requires_personal or self.context == "PERSONAL"


class InvalidManifest(ValueError):
    """Contains a public diagnostic code only."""


def _scalar(value: str):
    # The template uses JSON strings and scalars. Also accept plain identifiers.
    if value.startswith('"') or value in ("true", "false") or re.fullmatch(r"-?[0-9]+", value):
        try:
            scalar = json.loads(value)
            if isinstance(scalar, str):
                scalar.encode("utf-8")  # Reject lone surrogates before passing paths to a host.
            return scalar
        except ValueError:
            raise InvalidManifest("INVALID_SCALAR") from None
    if re.fullmatch(r"[a-zA-Z_][a-zA-Z0-9_./-]*", value) and value.lower() not in {
        "true", "false", "null", "yes", "no", "on", "off",
    }:
        return value
    raise InvalidManifest("INVALID_SCALAR")


def parse_manifest(raw: bytes) -> dict:
    """Read the documented two-level YAML block profile, without object construction."""
    if not isinstance(raw, bytes) or len(raw) > 65536:
        raise InvalidManifest("INVALID_DOCUMENT")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeError:
        raise InvalidManifest("INVALID_ENCODING") from None
    root = {}
    section = None
    for line in text.split("\n"):
        line = line.rstrip("\r ")
        if not line or line.lstrip(" ").startswith("#"):
            continue
        match = re.fullmatch(r"(  )?([a-z_]+):(?: +(.+))?", line)
        if not match:
            raise InvalidManifest("INVALID_YAML_PROFILE")
        indent, key, value = match.groups()
        target = section if indent else root
        if target is None or key in target:
            raise InvalidManifest("INVALID_NESTING_OR_DUPLICATE")
        if value is None:
            if indent:
                raise InvalidManifest("MISSING_VALUE")
            section = target[key] = {}
        else:
            target[key] = _scalar(value)
            if not indent:
                section = None
    return root


def validate_manifest(document: dict) -> None:
    """Apply the exact subset of JSON Schema used by the public v1 contract."""
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    types = {"object": dict, "integer": int, "boolean": bool, "string": str}

    def check(value, rule, field):
        if type(value) is not types[rule["type"]]:
            raise InvalidManifest(f"WRONG_TYPE:{field}")
        if "const" in rule and value != rule["const"]:
            if field == "schema_version":
                raise InvalidManifest("UNSUPPORTED_VERSION")
            raise InvalidManifest(f"INVALID_VALUE:{field}")
        if "pattern" in rule and not re.search(rule["pattern"], value):
            raise InvalidManifest(f"INVALID_VALUE:{field}")
        if rule["type"] == "object":
            for name in rule["required"]:
                if name not in value:
                    raise InvalidManifest(f"MISSING:{name}")
                check(value[name], rule["properties"][name], name)
            if not rule["additionalProperties"] and value.keys() - rule["properties"].keys():
                raise InvalidManifest(f"UNKNOWN_FIELD:{field}")

    check(document, schema, "root")


def connect(remote: Remote | None = None, *, authorized: bool = False,
            recover: Callable[[str, bytes], bool] | None = None,
            authority: str = "this_private_repository") -> Status:
    """Delegate only to a trusted host callback, never execute downloaded code."""
    if authorized is not True:
        return Status("PORTABLE", "NO_OPT_IN")
    if remote is None:
        return Status("BLOCKED", "REMOTE_UNAVAILABLE")
    try:
        commit = remote.resolve_commit()
        if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}(?:[0-9a-f]{24})?", commit) or not commit.strip("0"):
            return Status("BLOCKED", "UNVERIFIED_REVISION")
        raw = remote.read_blob(commit, MANIFEST)
    except Exception:
        return Status("BLOCKED", "REMOTE_UNAVAILABLE")
    if raw is None:
        return Status("PORTABLE", "NO_MANIFEST")
    try:
        document = parse_manifest(raw)
        validate_manifest(document)
    except InvalidManifest as error:
        return Status("BLOCKED", str(error))
    except (OSError, ValueError):
        return Status("BLOCKED", "SCHEMA_UNAVAILABLE")

    integration = document["integration"]
    if not integration["enabled"]:
        return Status("PORTABLE", "DISABLED")
    if integration["recovery_authority"] != authority:
        return Status("BLOCKED", "UNSUPPORTED_AUTHORITY")
    if recover is None:
        return Status("BLOCKED", "NO_RECOVERY_HANDLER")
    try:
        entry = remote.read_blob(commit, integration["recovery_entrypoint"])
    except Exception:
        return Status("BLOCKED", "ENTRY_UNAVAILABLE")
    if not isinstance(entry, bytes) or not entry.strip():
        return Status("BLOCKED", "ENTRY_MISSING_OR_EMPTY")
    try:
        confirmed = recover(commit, entry)
    except Exception:
        return Status("BLOCKED", "RECOVERY_FAILED")
    if confirmed is not True:
        return Status("BLOCKED", "RECOVERY_UNCONFIRMED")
    return Status("PERSONAL", "HOST_CONFIRMED")
