import os
from .index import add_folder_to_index


def create_folder(parent_folder_path, new_folder):
    try:
        new_path = os.path.join(parent_folder_path, new_folder)

        os.makedirs(new_path, exist_ok=True)

        # Update index immediately
        add_folder_to_index(new_path)

        return f"Created folder '{new_folder}' in '{parent_folder_path}'."

    except Exception as e:
        return f"Error creating folder: {e}"