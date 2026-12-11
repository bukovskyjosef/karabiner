#!/usr/bin/env python3
"""Validate, import or export a complete Karabiner configuration."""
import argparse
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
from datetime import datetime

REPO = Path(__file__).resolve().parent.parent / "karabiner.json"
LIVE = Path.home() / ".config/karabiner/karabiner.json"
BACKUPS = Path.home() / ".config/karabiner/manual-backups"


def read_config(path):
    data = path.read_bytes()
    doc = json.loads(data)
    profiles = doc.get("profiles") if isinstance(doc, dict) else None
    if not isinstance(profiles, list) or not profiles:
        raise ValueError(f"{path}: missing profiles")
    if any(not isinstance(p, dict) for p in profiles):
        raise ValueError(f"{path}: invalid profile")
    selected = [p for p in profiles if p.get("selected") is True]
    if len(selected) != 1:
        raise ValueError(f"{path}: expected exactly one selected profile")
    for profile in profiles:
        cm = profile.get("complex_modifications", {})
        rules = cm.get("rules", [])
        if not isinstance(rules, list):
            raise ValueError(f"{path}: invalid rules")
        for rule in rules:
            if not isinstance(rule, dict) or not isinstance(rule.get("description"), str) or not isinstance(rule.get("manipulators"), list):
                raise ValueError(f"{path}: invalid complex modification")
    return data


def atomic_write(path, data, mode):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".karabiner-", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as handle:
            os.fchmod(handle.fileno(), mode)
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)
    finally:
        Path(tmp).unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("check", "import", "export"))
    args = parser.parse_args()
    if args.action == "check":
        read_config(REPO)
        print(f"OK: {REPO}")
        return
    if REPO.resolve() == LIVE.resolve() or REPO.is_symlink() or LIVE.is_symlink():
        raise ValueError("Import/export requires separate regular configuration files, not symlinks")
    if args.action == "export":
        data = read_config(LIVE)
        atomic_write(REPO, data, 0o644)
        print(f"Exported: {REPO}. Review git diff before committing.")
        return
    data = read_config(REPO)
    if LIVE.exists():
        if LIVE.read_bytes() == data:
            print("Already up to date; no changes made.")
            return
        BACKUPS.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        backup = BACKUPS / f"karabiner-{stamp}.json"
        shutil.copy2(LIVE, backup)
        print(f"Backup: {backup}")
    atomic_write(LIVE, data, 0o600)
    print(f"Imported: {LIVE}. Check Karabiner and test your shortcuts.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        sys.exit(f"Error: {exc}")
