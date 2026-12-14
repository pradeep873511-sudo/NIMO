import os
from .index import remove_file_from_index


def delete_file(file_path):
    try:
        if not os.path.isfile(file_path):
            return "File not found."

        os.remove(file_path)

        remove_file_from_index(file_path)

        return f"Deleted file '{os.path.basename(file_path)}'."

    except Exception as e:
        return f"Error deleting file: {e}"