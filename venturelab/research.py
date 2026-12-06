import os
from typing import Any

def web_research(query: str, max_results: int = 5) -> list[dict[str, Any]]:
    """Search the web with Tavily; return no results when the optional key is absent."""
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        return []
    try:
        from tavily import TavilyClient
        response = TavilyClient(api_key=api_key).search(
            query=query, max_results=max_results, search_depth="advanced"
        )
        return [
            {"title": x.get("title", ""), "url": x.get("url", ""), "content": x.get("content", "")}
            for x in response.get("results", [])
        ]
    except Exception as exc:
        return [{"title": "Research unavailable", "url": "", "content": str(exc)}]
