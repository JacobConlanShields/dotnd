# Project setup

For a new project with no DNA checkout run from the repository root:

    git submodule add https://github.com/JacobConlanShields/jcs-agent-dna.git .jcs-agent-dna

Preserve existing instructions. Add a root AGENTS.md naming the exact GitHub repository as project key, pointing to .jcs-agent-dna/tactical/START.md and naming local source files. Direct CLAUDE.md and other tool entry points to AGENTS.md. Add the private project record through the registry procedure. Check the staged gitlink and run the private health check before declaring it connected. Never add a private memory submodule.

For updates, review the new DNA revision, commit the new gitlink in each project and verify the resulting checkout. Existing clones must pull their project and initialize its recorded submodule. Never overwrite local work.
