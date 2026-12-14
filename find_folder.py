from pathlib import Path
parent = str(Path.home()/ "onedrive"/"desktop")
import os

def find_folder(folder_name, start_path):
    for root, dirs, files in os.walk(start_path):
        if folder_name.lower() in [d.lower() for d in dirs]:
            for d in dirs:
                if d.lower() == folder_name.lower():
                    return os.path.join(root, d)
    return None