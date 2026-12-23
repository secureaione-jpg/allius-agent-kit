"""A LangChain agent with the Allius tools.
pip install langchain langchain-openai langchain-mcp-adapters
"""
import asyncio
import os

from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient


async def main() -> None:
    client = MultiServerMCPClient(
        {
            "allius": {
                "transport": "streamable_http",
                "url": "https://allius.app/mcp",
                "headers": {"Authorization": f"Bearer {os.environ['ALLIUS_API_KEY']}"},
            }
        }
    )
    tools = await client.get_tools()
    agent = create_agent(
        "openai:gpt-4o-mini",
        tools,
        system_prompt="Redact customer text with Allius before using it, and restore your final answer.",
    )
    result = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "Draft a refund email to Sara Whitfield, sara@example.com."}]}
    )
    print(result["messages"][-1].content)


asyncio.run(main())
