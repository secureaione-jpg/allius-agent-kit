# Examples

Each example takes personal details out of a prompt with Allius, sends the
safe text to a model, and puts the real details back in the answer.

All of them need an Allius key in `ALLIUS_API_KEY` (create one free at
https://allius.app/console). The model examples also need `OPENAI_API_KEY`.

| File | What it shows |
|---|---|
| [`curl.sh`](curl.sh) | The REST API: redact, then restore |
| [`rest.py`](rest.py) | The same in Python with `requests` |
| [`proxy_openai.py`](proxy_openai.py) | One line: point the OpenAI SDK at Allius and every request is protected |
| [`mcp_client.ts`](mcp_client.ts) | Calling the MCP server from TypeScript with the official MCP SDK |
| [`openai_agents.py`](openai_agents.py) | An OpenAI Agents SDK agent with Allius as an MCP server |
| [`langchain_agent.py`](langchain_agent.py) | A LangChain agent with Allius tools via `langchain-mcp-adapters` |
