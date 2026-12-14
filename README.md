# JCS Agent DNA

A shared operating guide for agents working on Jake's projects. [Start here](AGENTS.md). The [startup protocol](tactical/START.md) defines required files, project context, decision authority and handoff.

| Question | Read |
| --- | --- |
| What must remain consistent? | [Identity](constitutional/IDENTITY.md), [voice](constitutional/VOICE.md) and [authority](constitutional/BOUNDARIES.md) |
| What is the work for? | [Goals](strategic/GOALS.md) and [creative judgment](strategic/SPIRIT.md) |
| How should agents operate? | [Operating habits](strategic/SOUL.md), [decisions](strategic/AGENTS.md), [reasoning](strategic/EPISTEMOLOGY.md) and [working preferences](strategic/USER.md) |
| How does work carry forward? | [Projects](tactical/PROJECTS.md), [context](tactical/CONTEXT.md), [memory](tactical/MEMORY.md) and [reviews](tactical/CHECKIN.md) |
| What informed the system? | [Canon](tactical/CANON.md) and [change history](changelog/EVOLUTION.md) |

## Install and verify

Use [project setup](tactical/adapters/project.md) and the adapter for [Claude Code](tactical/adapters/claude-code.md), [Cursor](tactical/adapters/cursor.md), [OpenClaw](tactical/adapters/openclaw.md) or [API workflows](tactical/adapters/n8n-api.md). Codex starts from project AGENTS.md. Keep the public submodule pinned and private records outside the project tree.

Run `python3 verify.py` from this checkout. During review use `python3 verify.py origin/main` to check protected files against the base revision. Run `node test-adapter.cjs` to exercise the documented loader offline. Neither check needs a private checkout.

## Governance

Jake alone edits the constitution. Agents propose strategic changes for Jake's approval. [Contribution rules](CONTRIBUTING.md) govern tactical changes and exceptions. Only public-safe change descriptions go in EVOLUTION.md. Its historical templates do not authorize public decision logging. Project evidence remains with the project. The private hub holds the registry, decisions, receipts and shared lessons.
