import os
import shutil

from .index import remove_folder_from_index, add_folder_to_index


def move_folder(folder_path, destination_folder):

    try:
        if not os.path.exists(folder_path):
            return "Folder not found."

        if not os.path.exists(destination_folder):
            return "Destination folder not found."

        new_path = os.path.join(
            destination_folder,
            os.path.basename(folder_path)
        )

        shutil.move(folder_path, new_path)

        remove_folder_from_index(folder_path)
        add_folder_to_index(new_path)

        return f"Moved folder '{os.path.basename(folder_path)}' successfully."

    except Exception as e:
        return f"Error moving folder: {e}"