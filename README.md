# Allius for AI agents

Keep names, emails, phone numbers, addresses and card numbers out of what
your agent sends. Allius swaps them for believable stand-ins before text
leaves, puts the real values back in the answer, and checks the agent's
actions against your data rules.

One remote MCP server, `https://allius.app/mcp`, packaged for each agent:

| Agent | Install |
|---|---|
| Claude Code | `/plugin marketplace add secureaione-jpg/allius-agent-kit` then `/plugin install allius@allius` |
| Gemini CLI | `gemini extensions install https://github.com/secureaione-jpg/allius-agent-kit` |
| Any agent with Agent Skills | `npx skills add secureaione-jpg/allius-agent-kit` |
| Claude, ChatGPT, Cursor, VS Code, Windsurf | Steps at https://allius.app/developers/mcp |

The first call asks you to sign in to Allius (free accounts include a
monthly allowance). Or send `Authorization: Bearer sai_...` with a key from
https://allius.app/console.

## Tools

- `redact`: swap private details for stand-ins; returns a map back (never stored by Allius)
- `restore`: put the real values back using that map
- `inspect_action`: check a planned tool call against your rules: allow, redact, approve or block
- `check_policy`: read your rules
- `recent_activity`: what your agents have done, as kinds and counts

## What's in this repo

- `.claude-plugin/`, `.mcp.json`: the Claude Code plugin and its marketplace
- `gemini-extension.json`, `GEMINI.md`: the Gemini CLI extension
- `skills/allius-private-data/SKILL.md`: when and how an agent should use Allius
- `examples/`: copy-paste code for curl, Python, TypeScript, the OpenAI Agents SDK and LangChain

MIT licensed. Privacy policy: https://allius.app/privacy-policy
