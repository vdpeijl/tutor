#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TOPICS = ROOT / "references" / "topics.json"


def slug(value: str) -> str:
    normalized = re.sub(r"[^a-z0-9]+", "-", value.strip().lower())
    return normalized.strip("-")


def main() -> int:
    if len(sys.argv) < 3:
        print("usage: add_topic.py <key> <name> [focus,...]", file=sys.stderr)
        return 2

    key = slug(sys.argv[1])
    name = sys.argv[2].strip()
    focus = []
    if len(sys.argv) > 3 and sys.argv[3].strip():
        focus = [item.strip() for item in sys.argv[3].split(",") if item.strip()]

    topics = json.loads(TOPICS.read_text())
    if key in topics:
        print(f"topic already exists: {key}", file=sys.stderr)
        return 1

    topics[key] = {
        "name": name,
        "memory_key": key,
        "focus": focus,
        "common_misconceptions": []
    }
    TOPICS.write_text(json.dumps(topics, indent=2, sort_keys=True) + "\n")
    print(f"added topic: {key}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
