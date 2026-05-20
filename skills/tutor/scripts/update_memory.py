#!/usr/bin/env python3
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TOPICS = ROOT / "references" / "topics.json"
SCHEMA = ROOT / "references" / "memory-schema.md"
MEMORY_ROOT = Path(os.environ.get("TUTOR_MEMORY_DIR", Path.home() / ".tutor" / "memory"))


def template(topic_name: str) -> str:
    return f"""# {topic_name} Tutor Memory

## Current Level

## Strengths

## Weak Spots

## Recurring Misconceptions

## Recently Covered

## Next Exercises
"""


def editor_command() -> str:
    return (
        sys.argv[2]
        if len(sys.argv) > 2
        else os.environ.get("EDITOR", "nano")
    )


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: update_memory.py <topic> [editor]", file=sys.stderr)
        return 2

    topic_key = sys.argv[1]
    topics = json.loads(TOPICS.read_text())
    topic = topics.get(topic_key)
    if topic is None:
        print(f"unknown topic: {topic_key}", file=sys.stderr)
        print(
            f"create it first with: scripts/add_topic.py {topic_key} '<Topic name>'",
            file=sys.stderr,
        )
        return 1

    MEMORY_ROOT.mkdir(parents=True, exist_ok=True)
    memory_path = MEMORY_ROOT / f"{topic['memory_key']}.md"
    if not memory_path.exists():
        memory_path.write_text(template(topic["name"]))

    note = "\n\n<!-- Memory schema reference:\n" + SCHEMA.read_text() + "\n-->\n"
    with tempfile.NamedTemporaryFile("w+", suffix=".md", delete=False) as handle:
        tmp = Path(handle.name)
        handle.write(memory_path.read_text() + note)

    subprocess.run([editor_command(), str(tmp)], check=False)
    edited = tmp.read_text().split("\n\n<!-- Memory schema reference:", 1)[0].rstrip() + "\n"
    memory_path.write_text(edited)
    tmp.unlink(missing_ok=True)
    print(memory_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
