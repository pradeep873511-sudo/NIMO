import os
import shutil
from .index import remove_folder_from_index


def delete_folder(folder_path):
    try:
        if not os.path.isdir(folder_path):
            return "Folder not found."

        shutil.rmtree(folder_path)

        # Update index
        remove_folder_from_index(folder_path)

        return f"Deleted folder '{os.path.basename(folder_path)}'."

    except Exception as e:
        return f"Error deleting folder: {e}"