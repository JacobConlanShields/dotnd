# Cursor Adapter
## How to load jcs-agent-dna into Cursor

Cursor reads .cursorrules from the project root.

### Setup

After adding the jcs-agent-dna submodule:

```bash
git submodule add https://github.com/JacobConlanShields/jcs-agent-dna .jcs-agent-dna
```

Create .cursorrules in the project root:

```
Read and follow the agent configuration files in .jcs-agent-dna/.
Load order:
Read the project root AGENTS.md and follow .jcs-agent-dna/tactical/START.md in order, including constitutional/BOUNDARIES.md and tactical/MEMORY.md.
IDENTITY.md and VOICE.md are immutable — never contradict them.
AGENTS.md contains decision-making rules — follow them.
PROJECTS.md and CONTEXT.md have current project state — reference for awareness.
```

### Notes

Cursor's .cursorrules file has a size limit. Keep the loader
directive short and let the referenced files carry the detail.
If files are unavailable, follow the fallback in tactical/START.md.
