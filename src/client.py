import asyncio
from fastmcp import Client
from .server import mcp

client = Client(mcp)

async def run_client():
    async with client:
        tools = await client.list_tools()
        print("Available tools:")

        for tool in tools:
            print("-", tool.name)

        result = await client.call_tool("add", {"a": 10, "b": 5})
        print("\nAdd Result:", result.content[0].text)

        result = await client.call_tool("subtract", {"a": 10, "b": 3})
        print("Subtract Result:", result.content[0].text)
