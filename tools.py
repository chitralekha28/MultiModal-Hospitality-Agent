from crewai.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun

ddg_search = DuckDuckGoSearchRun()

@tool("internet_search")
def search_tool(query: str) -> str:
    """
    Useful to search the internet about a given topic and return relevant results.
    The input should be a single search query string.
    """
    try:
        return ddg_search.run(query)
    except Exception as e:
        return f"Error performing search: {str(e)}"