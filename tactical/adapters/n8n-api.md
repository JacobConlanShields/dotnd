# n8n / API Adapter
## How to load jcs-agent-dna into API-based agents

API-based agents (n8n workflows, custom scripts, Telegram bots)
do not discover files automatically. You load file contents into
the system prompt explicitly.

### Setup

In your n8n workflow or API script, fetch the raw files from GitHub
and concatenate them into the system prompt:

```javascript
// n8n Function node or HTTP Request nodes
const baseUrl = 'https://raw.githubusercontent.com/JacobConlanShields/jcs-agent-dna/main';

const files = [
  'constitutional/IDENTITY.md',
  'constitutional/VOICE.md',
  'constitutional/BOUNDARIES.md',
  'strategic/SOUL.md',
  'strategic/EPISTEMOLOGY.md',
  'tactical/START.md',
  'tactical/MEMORY.md',
  'strategic/SPIRIT.md',
  'strategic/GOALS.md',
  'strategic/AGENTS.md',
  'strategic/USER.md',
  'tactical/PROJECTS.md',
  'tactical/CONTEXT.md',
  'tactical/CANON.md'
];

let systemPrompt = '';
for (const file of files) {
  const response = await fetch(`${baseUrl}/${file}`);
  if (!response.ok) throw new Error(file + " unavailable");
  systemPrompt += await response.text() + '\n\n---\n\n';
}

// Use systemPrompt as the system message in your API call
```

### Context budget

Keep all constitutional files and the startup protocol. Load relevant project records separately in authorized private sessions. Defer work that requires unavailable context.

## Notes

For the Telegram bot (@dabbod_bot), the system prompt is set in
the n8n workflow that handles incoming messages. Update the workflow
to fetch from the jcs-agent-dna repo on each invocation, or cache locally
and refresh on a schedule.
