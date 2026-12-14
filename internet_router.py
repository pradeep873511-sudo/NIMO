from .web_search import web_search


def run_internet_tool(user_input: str):
    text = user_input.strip()

    # ------------------------
    # WEB SEARCH
    # ------------------------
    search_prefixes = [
        "search ",
        "google ",
        "search for ",
        "look up ",
        "look for "
    ]

    for prefix in search_prefixes:
        if text.lower().startswith(prefix):
            query = text[len(prefix):].strip()

            if not query:
                return "Sorry, I couldn't understand what to search for."

            return web_search(query)

    return None