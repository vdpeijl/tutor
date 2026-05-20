# Tutor Skill

Reusable Agent Skill for topic-based tutoring with structured learner memory.

This repo is structured for the Vercel Labs skills CLI:

```sh
npx skills add /home/robbin/dev/tutor
```

List available skills without installing:

```sh
npx skills add /home/robbin/dev/tutor --list
```

Install globally for Codex:

```sh
npx skills add /home/robbin/dev/tutor --skill tutor --agent codex --global
```

Do not run a project-local install from inside this source repo, such as:

```sh
npx skills add . --skill tutor
```

That can install into `./.agents/skills/` and replace `./skills/tutor` with a symlink, which destroys the local source copy. Use `--global` from this repo, or install project-locally from a separate consumer project.

Verify the install:

```sh
npx skills list --global --agent codex
ls ~/.codex/skills/tutor/SKILL.md
```

Restart Codex after installing. Most agents load skills at session startup.

The topic registry starts empty on purpose. Add subjects as you actually use the tutor.

## Layout

```text
skills/
  tutor/
    SKILL.md
    references/
      topics.json
      tutor-behavior.md
      memory-schema.md
      topics.example.json
    scripts/
      add_topic.py
      load_memory.py
      update_memory.py
examples/
  memory/
```

## Add a Topic

Use the helper:

```sh
./skills/tutor/scripts/add_topic.py c "C programming" "pointers,const correctness,memory layout"
```

Or edit `skills/tutor/references/topics.json` directly:

```json
{
  "rust": {
    "name": "Rust",
    "memory_key": "rust",
    "focus": ["ownership", "borrowing", "lifetimes"],
    "common_misconceptions": ["treating references like garbage-collected pointers"]
  }
}
```

## Learner Memory

Personal memory is intentionally not stored in this repo. Use:

```text
~/.tutor/memory/<memory_key>.md
```

Set `TUTOR_MEMORY_DIR` if you want a different memory location.

Memory examples live in `examples/memory/`. Topic registry examples live in `skills/tutor/references/topics.example.json`.

## Helper Scripts

Load memory:

```sh
./skills/tutor/scripts/load_memory.py c
```

Edit memory:

```sh
./skills/tutor/scripts/update_memory.py c
```
