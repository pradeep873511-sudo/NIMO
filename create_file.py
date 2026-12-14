import os
from .index import add_file_to_index


def create_file(parent_folder_path, file_name):
    try:
        file_path = os.path.join(parent_folder_path, file_name)

        with open(file_path, "w") as f:
            pass

        # Update index immediately
        add_file_to_index(file_path)

        return f"Created file '{file_name}' in '{parent_folder_path}'."

    except Exception as e:
        return f"Error creating file: {e}"