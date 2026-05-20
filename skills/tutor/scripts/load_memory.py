#!/usr/bin/env python3
import json
import os
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TOPICS = ROOT / "references" / "topics.json"
MEMORY_ROOT = Path(os.environ.get("TUTOR_MEMORY_DIR", Path.home() / ".tutor" / "memory"))


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: load_memory.py <topic>", file=sys.stderr)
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

    memory_path = MEMORY_ROOT / f"{topic['memory_key']}.md"
    print(f"Topic: {topic['name']}")
    print(f"Memory: {memory_path}")
    print()

    if not memory_path.exists():
        print("No learner memory found for this topic.")
        return 0

    print(memory_path.read_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
