import webbrowser
import yt_dlp
import urllib.parse


def play_youtube(query):
    ydl_opts = {
        "quiet": True,
        "noplaylist": True,
        "default_search": "ytsearch1",
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(query, download=False)
        video_url = info["entries"][0]["webpage_url"]

    webbrowser.open(video_url)