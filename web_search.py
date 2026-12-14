import webbrowser
from urllib.parse import quote


def web_search(query):
    try:
        query = query.strip()

        if not query:
            return "Sorry, I couldn't understand what to search for."

        url = "https://www.google.com/search?q=" + quote(query)

        webbrowser.open(url)

        return f"Searching for {query}."

    except Exception:
        return "Sorry, I couldn't perform the search."