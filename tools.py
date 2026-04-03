import wikipediaapi

def search_wikipedia(query: str) -> str:
    """Searches Wikipedia for info on universities or careers."""
    wiki = wikipediaapi.Wikipedia(
        user_agent="CareerCounselorBot/1.0 (contact@example.com)",
        language='en'
    )
    page = wiki.page(query)
    return page.summary[:1500] if page.exists() else f"No info found for {query}."
