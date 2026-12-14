# Claude Code Adapter
## How to load jcs-agent-dna into Claude Code

Claude Code reads CLAUDE.md from the project root and parent
directories.

### Global setup (applies to all projects)

Create ~/.claude/CLAUDE.md with the following content:

```
# Agent Configuration

Read the following files from the .jcs-agent-dna submodule in this project
(or from ~/.jcs-agent-dna/ if no submodule exists) and follow all
instructions within:

Read the project root AGENTS.md and follow .jcs-agent-dna/tactical/START.md in order, including constitutional/BOUNDARIES.md and tactical/MEMORY.md.


For project-specific context, also read any project-context.md
in the project root.
```

### Per-project setup

After adding the jcs-agent-dna submodule to a project:

```bash
git submodule add https://github.com/JacobConlanShields/jcs-agent-dna .jcs-agent-dna
```

Create a project-level CLAUDE.md that references the submodule:

```
# Project Agent Configuration

Read AGENTS.md and follow .jcs-agent-dna/tactical/START.md first.
Project-specific context follows.

## Project: [name]
[project-specific instructions here]
```
