import wikipediaapi

def search_wikipedia(query: str) -> str:
    """Searches Wikipedia for info on universities, careers, or scholarships."""
    wiki = wikipediaapi.Wikipedia(
        user_agent="CareerCounselorBot/1.0 (contact@example.com)",
        language='en'
    )
    page = wiki.page(query)
    if page.exists():
        return page.summary[:1500]
    return f"Information not found for {query}."
