import os
import shutil

from .index import remove_file_from_index, add_file_to_index


def move_file(file_path, destination_folder):

    try:
        if not os.path.exists(file_path):
            return "File not found."

        if not os.path.exists(destination_folder):
            return "Destination folder not found."

        new_path = os.path.join(
            destination_folder,
            os.path.basename(file_path)
        )

        shutil.move(file_path, new_path)

        remove_file_from_index(file_path)
        add_file_to_index(new_path)

        return f"Moved file '{os.path.basename(file_path)}' successfully."

    except Exception as e:
        return f"Error moving file: {e}"