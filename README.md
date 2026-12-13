# mcpLangChain

A multi-server Model Context Protocol (MCP) integration built with Python, `FastMCP`, `langchain-mcp-adapters`, and Google Gemini (`gemini-3.5-flash-lite`).

## Architecture

- **`src/mcplangchain/mathserver.py`** — Local MCP server running over `stdio` transport, exposing `add` and `multiply` tools.
- **`src/mcplangchain/weather.py`** — MCP server running over `streamable-http` transport (`http://127.0.0.1:8000/mcp`), fetching live weather data via Open-Meteo.
- **`src/mcplangchain/client.py`** — LangChain agent using `MultiServerMCPClient` to connect both MCP servers to Gemini simultaneously.

## Project Structure

```text
mcpLangChain/
├── src/
│   └── mcplangchain/
│       ├── __init__.py
│       ├── mathserver.py
│       ├── weather.py
│       └── client.py
├── .gitignore
├── .python-version
├── pyproject.toml
├── README.md
├── requirements.txt
└── uv.lock

## Setup
1.  Clone the repository:

Bash
git clone [https://github.com/Sujalgarg84/mcpLangChain.git](https://github.com/Sujalgarg84/mcpLangChain.git)
cd mcpLangChain

2.  Install dependencies using uv:

Bash
uv sync

3.  Configure environment variables:
Create a .env file in the root directory and add your Google Gemini API key:

Code snippet
GOOGLE_API_KEY=your_gemini_api_key_here

Running the Project

1.  Start the HTTP weather server (Terminal 1):

Bash
uv run python src/mcplangchain/weather.py

2.  Run the LangChain MCP client (Terminal 2):

Bash
uv run python src/mcplangchain/client.py