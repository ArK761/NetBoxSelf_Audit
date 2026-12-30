"""Installed version of the plugin and the line it needs in NetBox's local_requirements.txt."""

import json
from importlib import metadata
from pathlib import Path

DIST = "netbox-self-audit"
REPOSITORY = "https://github.com/ArK761/NetBoxSelf_Audit.git"


def _direct_url() -> dict:
    """pip's record of a git install: {"requested_revision": ..., "commit_id": ...}."""
    try:
        raw = metadata.distribution(DIST).read_text("direct_url.json")
        return json.loads(raw).get("vcs_info") or {} if raw else {}
    except Exception:
        return {}


def _is_ours(line: str) -> bool:
    text = line.split("#", 1)[0].lower().replace("_", "-")
    return DIST in text or "netboxself-audit" in text


def install_info(version: str, netbox_dir: str) -> dict:
    """Everything the badge shows. status: "ok", "wrong" or "unreadable"."""
    vcs = _direct_url()
    # A release tag stays as installed; a branch is pinned to the installed commit,
    # so that upgrade.sh reinstalls exactly what runs now.
    requested = vcs.get("requested_revision")
    ref = version if requested == version else vcs.get("commit_id") or requested or version
    line = f"{DIST} @ git+{REPOSITORY}@{ref}"
    path = Path(netbox_dir).parent / "local_requirements.txt"
    found = []
    try:
        found = [item.strip() for item in path.read_text(encoding="utf-8").splitlines() if _is_ours(item)]
        status = "ok" if found == [line] else "wrong"
    except FileNotFoundError:
        status = "wrong"
    except (OSError, UnicodeError):
        status = "unreadable"
    return {
        "version": version, "commit": (vcs.get("commit_id") or "")[:7],
        "path": str(path), "line": line, "status": status, "found": found,
    }
