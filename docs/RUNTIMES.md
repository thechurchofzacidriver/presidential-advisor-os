# Runtimes

| Runtime | Install | Scripts | Notes |
|---|---|---|---|
| Claude (claude.ai, desktop) | Add `presidential-advisor-os.skill` from the latest release as a skill | Run in the code sandbox | Triggers in Persian and English; default mode `full` |
| Claude Code | Copy the folder to `~/.claude/skills/presidential-advisor-os/` | Run locally (`pip install -r requirements.txt`) | Same behaviour |
| Other LLM agents (Kimi, Grok, …) | Put `SKILL.md` in the system prompt or as a file; give `manifest.index.yaml` first, module files on demand | If the agent can run Python, use `scripts/`; otherwise the memo must mark checks `UNVERIFIED_BY_SCRIPT` | Mode keywords are in SKILL.md §0 |

Load order (all runtimes): `SKILL.md` → `manifest.index.yaml` → `route.py` output (or manual routing) → only the routed `modules/<name>/MODULE.md`. `references.md` files load only when a module asks for theory.
