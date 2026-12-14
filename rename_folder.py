import os
from .index import remove_folder_from_index, add_folder_to_index


def rename_folder(folder_path, new_name):
    try:
        if not os.path.isdir(folder_path):
            return "Folder not found."

        parent = os.path.dirname(folder_path)
        new_path = os.path.join(parent, new_name)

        os.rename(folder_path, new_path)

        remove_folder_from_index(folder_path)
        add_folder_to_index(new_path)

        return f"Folder renamed to '{new_name}'."

    except Exception as e:
        return f"Error renaming folder: {e}"