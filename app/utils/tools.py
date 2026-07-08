from langchain_tavily import TavilySearch

search = TavilySearch(max_results=3)

SEARCH_KEYWORDS = (
    "research",
    "latest",
    "market",
    "industry",
    "competitor",
    "current",
)


def should_search(task: str) -> bool:
    task = task.lower()
    return any(keyword in task for keyword in SEARCH_KEYWORDS)


def search_web(query: str) -> str:

    try:
        return str(search.invoke(query))
    except Exception:
        return ""