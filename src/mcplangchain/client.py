import asyncio
import sys
from pathlib import Path
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_mcp_adapters.client import MultiServerMCPClient

load_dotenv()

MATH_SERVER_PATH = str(Path(__file__).parent / "mathserver.py")


async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command": sys.executable,
                "args": [MATH_SERVER_PATH],
                "transport": "stdio",
            },
            "weather": {
                "url": "http://127.0.0.1:8000/mcp",  # Ensure weather.py is running first
                "transport": "streamable-http",
            },
        }
    )

    tools = await client.get_tools()
    llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
    agent = create_agent(llm, tools)

    response = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "What is the weather in Noida, and what is (3 + 5) + 18 * 24?",
                }
            ]
        }
    )

    print(response["messages"][-1].text)


if __name__ == "__main__":
    asyncio.run(main())