# jcs-agent-dna

Agent configuration files for Jacob Conlan Shields.

This repo is the source of truth for how AI agents operate on my
behalf — across projects, across tools, across time. The files are
plain markdown. The structure is designed to survive framework churn.

---

## Structure

```
jcs-agent-dna/
├── constitutional/        ← Who I am. Never changes.
│   ├── IDENTITY.md        ← Values, aesthetic, philosophy
│   ├── VOICE.md           ← Writing style and tone
│   └── BOUNDARIES.md      ← Hard limits and non-negotiables
├── strategic/             ← How agents operate. Changes slowly.
│   ├── SOUL.md            ← Subconscious operating layer
│   ├── AGENTS.md          ← Decision-making and operating rules
│   ├── USER.md            ← How to work with me
│   ├── GOALS.md           ← North star, mission, values
│   ├── EPISTEMOLOGY.md    ← How I think and reason
│   └── SPIRIT.md          ← Why we build what we build
├── tactical/              ← Current state. Changes freely.
│   ├── CONTEXT.md         ← Active projects, tools, timeline
│   ├── CANON.md           ← Intellectual inputs and references
│   ├── MEMORY.md          ← Running memory across sessions
│   ├── CHECKIN.md         ← Weekly check-in operational spec
│   ├── PROJECTS.md        ← Operational hub, cross-project links
│   ├── adapters/          ← Per-agent-framework setup guides
│   └── patterns/          ← Learned patterns and anti-patterns
├── changelog/
│   └── EVOLUTION.md       ← Append-only log of all changes
├── CONTRIBUTING.md        ← Rules for modifying this system
└── README.md              ← This file
```

---

## Tiers

**Constitutional** — defines identity and voice. Human-edit only.
No agent PRs accepted against these files.

**Strategic** — defines operating philosophy and working rules.
Agents may propose changes via PR. Jake approves before merge.

**Tactical** — defines current context, adapters, and patterns.
Agents may self-merge additive-only changes. All changes logged.

See CONTRIBUTING.md for full rules.

---

## Using in a project

Begin with [AGENTS.md](AGENTS.md). The [startup sequence](tactical/START.md) governs every adapter. See [project setup](tactical/adapters/project.md) for installation and updates. Only the public rules travel with a project. Authorized agents retrieve private decisions separately.

---

## Philosophy

The system is built on three premises:

1. Markdown is universal. Every agent reads plain text.
2. Identity is durable. Tools change. Who I am does not.
3. Self-improvement is governed. Agents can make the system better.
   They cannot make it different.

The constitutional layer is the barbell — kept rigid so everything
else can be flexible.
