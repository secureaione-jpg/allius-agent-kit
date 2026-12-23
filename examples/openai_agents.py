"""An OpenAI Agents SDK agent that keeps personal data out of what it sends.
pip install openai-agents
"""
import asyncio
import os

from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp


async def main() -> None:
    async with MCPServerStreamableHttp(
        name="Allius",
        params={
            "url": "https://allius.app/mcp",
            "headers": {"Authorization": f"Bearer {os.environ['ALLIUS_API_KEY']}"},
        },
    ) as allius:
        agent = Agent(
            name="Support writer",
            instructions=(
                "Before you send customer text to any other tool, call redact and work "
                "with the redacted text. Call restore on your final answer."
            ),
            mcp_servers=[allius],
        )
        result = await Runner.run(
            agent, "Summarise this ticket: Sara Whitfield (sara@example.com) wants a refund on order 4471."
        )
        print(result.final_output)


asyncio.run(main())
