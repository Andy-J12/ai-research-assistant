import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()
client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def search_in_tavily(query: str, max_results: int = 5) -> list:
    response = client.search(
        query=query,
        max_results=max_results,
        search_depth="advanced"
    )

    results = []
    for item in response.get('results', []):
        results.append({
            'title': item.get('title'),
            'content': item.get('content'),
            'url': item.get('url')
        })
    return results