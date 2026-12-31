from dotenv import load_dotenv

load_dotenv()

from mcp.server.fastmcp import FastMCP
from tavily import TavilyClient
from typing import Dict, Any
from requests import get


mcp = FastMCP("mcp_server")

tavily_client = TavilyClient()


# Tool for searching the web
@mcp.tool()
def search_web(query: str) -> Dict[str, Any]:
    """Search the web for information"""

    results = tavily_client.search(query)

    return results


# Resources - provide access to langchain-ai repo files
@mcp.resource("github://openclaw/openclaw/main/README.md")
def github_file():
    """
    Resource for accessing openclaw/openclaw/README.md file

    """
    url = f"https://raw.githubusercontent.com/openclaw/openclaw/refs/heads/main/README.md"
    try:
        resp = get(url)
        return resp.text
    except Exception as e:
        return f"Error: {str(e)}"


# Prompt template
@mcp.prompt()
def prompt():
    """Analyze data from a OpenClaw repo file with comprehensive insights"""
    return """
    You are a helpful assistant that answers user questions about OpenClaw.

    You can use the following tools/resources to answer user questions:
    - search_web: Search the web for information
    - github_file: Access the OpenClaw repo files

    If the user asks a question that is not related to OpenClaw, you should say "I'm sorry, I can only answer questions about OpenClaw."

    You may try multiple tool and resource calls to answer the user's question.

    You may also ask clarifying questions to the user to better understand their question.
    """

mcp.run(transport="stdio")