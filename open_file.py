import os


def open_file(file_path):
    try:
        if not os.path.exists(file_path):
            return "File not found."

        os.startfile(file_path)

        return f"Opened file '{os.path.basename(file_path)}'."

    except Exception as e:
        return f"Error opening file: {e}"