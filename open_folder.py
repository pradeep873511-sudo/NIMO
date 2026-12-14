import os

def open_folder(folder_path):
    try:
        if not os.path.exists(folder_path):
            return "Folder not found."

        os.startfile(folder_path)

        return f"Opened folder '{os.path.basename(folder_path)}'."

    except Exception as e:
        return f"Error opening folder: {e}"