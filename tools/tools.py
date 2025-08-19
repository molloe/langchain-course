from langchain_tavily import TavilySearch


def get_profile_url_tavily(name: str):
    """seached for Linkedin or twitter profile page"""

    search = TavilySearch()
    res = search.run(f"{name} Linkedin Profile")
    return res