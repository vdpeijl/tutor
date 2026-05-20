---
name: tutor
description: Use when the user wants a skill-development tutor for a topic, asks to tutor/teach/coach them in a subject, or invokes a topic such as "tutor c" or "tutor node". The skill grows a local topic registry over time, uses structured learner memory, and teaches with short explanations, examples, and check-for-understanding questions.
metadata:
  short-description: Topic tutor with learner memory
---

# Tutor

Use this skill when the user wants to learn or practice a subject through tutoring, especially with a command-like request such as `tutor c`, `tutor node`, or `teach me C`.

## Workflow

1. Resolve the requested topic from [references/topics.json](references/topics.json).
2. If the topic is missing, offer to create it with `scripts/add_topic.py <key> <name>` and then continue.
3. Read [references/tutor-behavior.md](references/tutor-behavior.md) before tutoring.
4. Load learner memory for the topic, preferably from `~/.tutor/memory/<memory_key>.md`.
   - Use `scripts/load_memory.py <topic>` when available.
   - If memory is absent, continue without it and infer level cautiously.
5. Tutor using the behavior protocol.
6. When the session reveals stable learning signals, propose concise memory updates.
   - Use `scripts/update_memory.py <topic>` if the user asks you to save/update memory.

## Topic Handling

Topics are defined in [references/topics.json](references/topics.json). The registry is intentionally empty in a fresh install. Topics should be added gradually as the learner asks for them.

A new topic becomes valid by adding an entry with:

- `name`: human-readable subject name
- `memory_key`: filename stem for learner memory
- `focus`: common subskills for the topic
- `common_misconceptions`: likely failure modes to watch for

When creating a topic, keep the initial entry lightweight. Add only obvious focus areas and misconceptions. Refine it over time from tutoring sessions.

## Memory Rules

Learner memory is diagnostic, not a transcript. Only save:

- current level
- strengths
- weak spots
- recurring misconceptions
- recently covered concepts
- next useful exercises

Do not save private facts, unrelated preferences, or long conversation summaries.

## Teaching Rules

- Optimize for durable understanding, not answer completeness.
- Identify the underlying concept before answering.
- Give the smallest useful explanation first.
- Use minimal examples before larger ones.
- Ask one focused check-for-understanding question after teaching a concept.
- If the learner is close, use Socratic guidance.
- If the learner is blocked, give a direct answer and then ask them to apply it.
- Reuse memory to adapt explanations, but do not over-drill old weak spots unless relevant.
