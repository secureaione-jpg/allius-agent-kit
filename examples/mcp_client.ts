// Call the Allius MCP server directly.
// npm i @modelcontextprotocol/sdk && npx tsx mcp_client.ts
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";

const transport = new StreamableHTTPClientTransport(new URL("https://allius.app/mcp"), {
  requestInit: { headers: { Authorization: `Bearer ${process.env.ALLIUS_API_KEY}` } },
});
const client = new Client({ name: "allius-example", version: "1.0.0" });
await client.connect(transport);

const { tools } = await client.listTools();
console.log("Tools:", tools.map((t) => t.name).join(", "));

const redacted = await client.callTool({
  name: "redact",
  arguments: { text: "Call Sara Whitfield on 07700 900123 about her claim." },
});
const { text, map } = redacted.structuredContent as { text: string; map: Record<string, string> };
console.log("Model sees:", text);

const restored = await client.callTool({ name: "restore", arguments: { text, map } });
console.log("Back again:", (restored.structuredContent as { text: string }).text);

await client.close();
