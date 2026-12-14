import subprocess
import webbrowser
import urllib.parse
import psutil


CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def open_chrome():
    try:
        subprocess.Popen(CHROME_PATH)
    except:
        webbrowser.open("https://www.google.com")


def close_chrome():
    for process in psutil.process_iter(["name"]):
        if process.info["name"] and "chrome" in process.info["name"].lower():
            process.kill()


def open_website(site):
    site = site.lower().strip()

    # Remove punctuation from speech
    site = site.strip(" .,!?:;")

    # Remove protocol if user says it
    site = site.replace("https://", "").replace("http://", "")

    # Remove www if spoken
    if site.startswith("www."):
        site = site[4:]

    # If user already said .com/.org/.in etc.
    if "." in site:
        url = "https://" + site
    else:
        url = f"https://www.{site}.com"

    webbrowser.open(url)


def google_search(query):
    url = "https://www.google.com/search?q=" + urllib.parse.quote(query)
    webbrowser.open(url)


def youtube_search(query):
    url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(query)
    webbrowser.open(url)