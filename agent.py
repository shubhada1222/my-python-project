import asyncio
from fastmcp import Client

async def chat():
    tool_name = "ask_groq"

    async with Client("mcpserver.py") as client:
        while True:
            prompt = input("\nYou (type 'exit' to quit): ")

            if prompt.lower().strip() in ("exit", "quit"):
                print("Bye!")
                break

            result = await client.call_tool(
                tool_name,
                {"prompt": prompt},
            )

            print("\nGroq:", result.data)

if __name__ == "__main__":
    asyncio.run(chat())
