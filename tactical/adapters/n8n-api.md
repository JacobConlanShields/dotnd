# API and workflow startup

Supply the full DNA commit from the project's gitlink and its trusted local AGENTS.md instructions. Read the same ordered list as other adapters. Use the returned context only after all required reads succeed. Keep private data in a separate authorized session. A public-facing workflow must never fetch the private hub.

```javascript
async function loadDNA(pin, projectInstructions, get = fetch) {
  if (!/^[0-9a-f]{40}$/.test(pin) || !projectInstructions.trim()) {
    throw new Error("A pinned revision and project instructions are required")
  }
  async function read(path) {
    const res = await get("https://raw.githubusercontent.com/JacobConlanShields/jcs-agent-dna/" + pin + "/" + path)
    if (!res.ok) throw new Error("Unavailable " + path)
    const text = await res.text()
    if (!text.trim()) throw new Error("Empty " + path)
    return text
  }
  const start = await read("tactical/START.md")
  const section = start.split("## Required files\n")[1]?.split("\n## ")[0] || ""
  const paths = Array.from(section.matchAll(/^\d+\. `([a-z]+\/[A-Z]+\.md)`$/gm), m => m[1])
  if (paths.length !== 12 || new Set(paths).size !== 12 ||
      paths[2] !== "constitutional/BOUNDARIES.md") throw new Error("Check startup order")
  const files = await Promise.all(paths.map(read))
  return [projectInstructions, start, ...files].join("\n\n---\n\n")
}
```

Load optional references according to tactical/START.md. If required context does not fit, stop before dependent work. Keep the pin as provenance. Never substitute the latest branch for a missing revision.
