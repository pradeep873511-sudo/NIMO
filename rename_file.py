import os
from .index import remove_file_from_index, add_file_to_index


def rename_file(file_path, new_name):
    try:
        if not os.path.isfile(file_path):
            return "File not found."

        parent = os.path.dirname(file_path)
        new_path = os.path.join(parent, new_name)

        os.rename(file_path, new_path)

        remove_file_from_index(file_path)
        add_file_to_index(new_path)

        return f"File renamed to '{new_name}'."

    except Exception as e:
        return f"Error renaming file: {e}"