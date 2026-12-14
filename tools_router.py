from urllib import response

from tools import *

from tools.communication.communication_router import run_communication_tool
from tools.productivity.productivity_router import run_productivity_tool
from tools.productivity.productivity_router import run_productivity_tool


def run_tool(user_input: str):
    """
    Routes commands to productivity tools.
    """
    prod_response = run_productivity_tool(user_input)
    if prod_response:
        return prod_response

    return None


def run_tool(user_input: str):
    text = user_input.lower().strip()

    response = run_files_tool(user_input)

    if response:
        return response
    
    response = run_communication_tool(user_input)

    if response:
        return response

    # ------------------------
    # Productivity Tools
    # ------------------------
    if any(x in text for x in ["remind", "reminder", "task", "todo", "note", "show my day"]):
        resp = run_productivity_tool(user_input)
        if resp and resp != "Productivity command not recognized.":
            return resp


    # ------------------------
    # Chrome
    # ------------------------
    if any(x in text for x in [
        "open chrome",
        "open browser",
        "launch chrome",
        "start chrome",
        "open google"
    ]):
        open_chrome()
        return "Opening Chrome."
 
    # ------------------------
    # Close Chrome
    # ------------------------
    elif any(x in text for x in [
        "close chrome",
        "exit chrome",
        "quit chrome",
        "close browser"
    ]):
        close_chrome()
        return "Closing Chrome."

    # ------------------------
    # Notepad
    # ------------------------
    elif any(x in text for x in [
        "open notepad",
        "start notepad",
        "write something",
        "take notes",
        "open notes"
    ]):
        open_notepad()
        return "Opening Notepad."

    # ------------------------
    # Calculator
    # ------------------------
    elif any(x in text for x in [
        "open calculator",
        "calculator",
        "calculate",
        "do some math"
    ]):
        open_calculator()
        return "Opening Calculator."

    # ------------------------
    # File Explorer
    # ------------------------
    elif any(x in text for x in [
        "open file explorer",
        "open explorer",
        "show my files",
        "open files",
        "file manager"
    ]):
        open_file_explorer()
        return "Opening File Explorer."

    # ------------------------
    # Open Any Website
    # ------------------------
    elif text.startswith("open "):

        site = text.replace("open ", "").strip()

        open_chrome()
        open_website(site)
        return f"Opening {site}."

    # ------------------------
    # Google Search
    # ------------------------
    elif text.startswith("search "):

        query = text.replace("search ", "").strip()

        google_search(query)
        return f"Searching Google for {query}."

    # ------------------------
    # YouTube
    # ------------------------
    elif "youtube" in text:

        query = (
            text.replace("search youtube", "")
                .replace("open youtube", "")
                .replace("play", "")
                .replace("youtube", "")
                .strip()
        )

        if query:
            play_youtube(query)
            return f"Playing {query} on YouTube."

        open_website("youtube")
        return "Opening YouTube."

    # ------------------------
    # Volume Up
    # ------------------------
    elif any(x in text for x in [
        "volume up",
        "increase volume",
        "raise volume",
        "turn up volume",
        "make it louder",
        "it's too quiet",
        "i can't hear",
        "can't hear",
        "too quiet",
        "louder"
    ]):
        volume_up()
        return "Increasing volume."

    # ------------------------
    # Volume Down
    # ------------------------
    elif any(x in text for x in [
        "volume down",
        "decrease volume",
        "lower volume",
        "turn down volume",
        "reduce volume",
        "it's too loud",
        "too loud",
        "lower the sound",
        "reduce the sound",
        "quieter"
    ]):
        volume_down()
        return "Decreasing volume."

    # ------------------------
    # Mute
    # ------------------------
    elif any(x in text for x in [
        "mute",
        "mute volume",
        "silence",
        "be quiet",
        "stop the sound"
    ]):
        mute_volume()
        return "Volume muted."

    # ------------------------
    # Brightness Up
    # ------------------------
    elif any(x in text for x in [
        "brightness up",
        "increase brightness",
        "raise brightness",
        "make it brighter",
        "screen is too dark",
        "too dim",
        "it's so dim",
        "can't see the screen",
        "brighter"
    ]):
        brightness_up()
        return "Increasing brightness."

    # ------------------------
    # Brightness Down
    # ------------------------
    elif any(x in text for x in [
        "brightness down",
        "decrease brightness",
        "lower brightness",
        "reduce brightness",
        "screen is too bright",
        "it's too bright",
        "too bright",
        "reduce the glare",
        "my eyes are hurting",
        "dimmer"
    ]):
        brightness_down()
        return "Decreasing brightness."

    # ------------------------
    # Screenshot
    # ------------------------
    elif any(x in text for x in [
        "take screenshot",
        "capture screen",
        "take a screenshot",
        "screen capture"
    ]):
        take_screenshot()
        return "Screenshot taken."

    # ------------------------
    # Wi-Fi On
    # ------------------------
    elif any(x in text for x in [
        "turn on wifi",
        "turn on wi fi",
        "turn on wi-fi",
        "enable wi fi",
        "enable wifi",
        "enable wi-fi",
        "wifi on",
        "wi fi on",
        "wi-fi on"
        
    ]):
        wifi_on()
        return "Turning Wi-Fi on."

    # ------------------------
    # Wi-Fi Off
    # ------------------------
    elif any(x in text for x in [
        "turn off wifi",
        "turn off wi fi",
        "turn off wi-fi",
        "disable wifi",
        "disable wi fi",
        "disable wi-fi",
        "wifi off",
        "wi fi off",
        "wi-fi off"

    ]):
        wifi_off()
        return "Turning Wi-Fi off."

    # ------------------------
    # Bluetooth On
    # ------------------------
    elif any(x in text for x in [
        "turn on bluetooth",
        "enable bluetooth",
        "bluetooth on"
    ]):
        bluetooth_on()
        return "Turning Bluetooth on."

    # ------------------------
    # Bluetooth Off
    # ------------------------
    elif any(x in text for x in [
        "turn off bluetooth",
        "disable bluetooth",
        "bluetooth off"
    ]):
        bluetooth_off()
        return "Turning Bluetooth off."
    # ------------------------
    # Restart PC
    # ------------------------
    elif any(x in text for x in [
        "restart pc",
        "restart computer",
        "restart laptop",
        "reboot",
        "restart system"
    ]):
        restart_pc()
        return "Restarting your computer."
    # ------------------------
    # Shutdown PC
    # ------------------------
    elif any(x in text for x in [
        "shutdown pc",
        "shutdown computer",
        "shutdown laptop",
        "shut down",
        "power off",
        "turn off computer"
    ]):
       shutdown_pc()
       return "Shutting down your computer."

    return None