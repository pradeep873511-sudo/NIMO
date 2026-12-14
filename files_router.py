from .create_file import create_file
from .create_folder import create_folder
from .delete_file import delete_file
from .delete_folder import delete_folder
from .rename_file import rename_file
from .rename_folder import rename_folder
from .index import find_folder, find_file
from .open_folder import open_folder
from .open_file import open_file
from .move_file import move_file
from .move_folder import move_folder


def run_files_tool(user_input: str):
    text = user_input.lower().strip()

    # ------------------------
    # CREATE FOLDER
    # ------------------------
    if text.startswith("create folder ") and " in " in text:

        parts = user_input[len("create folder "):].split(" in ", 1)

        new_folder = parts[0].strip()
        parent_folder_name = parts[1].strip().rstrip(".,!?")

        matches = find_folder(parent_folder_name)

        if not matches:
            return f"I couldn't find any folder named '{parent_folder_name}'."

        return create_folder(matches[0], new_folder)

    # ------------------------
    # CREATE FILE
    # ------------------------
    elif text.startswith("create file ") and " in " in text:

        parts = user_input[len("create file "):].split(" in ", 1)

        file_name = parts[0].strip()
        parent_folder_name = parts[1].strip().rstrip(".,!?")

        matches = find_folder(parent_folder_name)

        if not matches:
            return f"I couldn't find any folder named '{parent_folder_name}'."

        return create_file(matches[0], file_name)

    # ------------------------
    # DELETE FILE
    # ------------------------
    elif text.startswith("delete file "):

        file_name = user_input[len("delete file "):].strip().rstrip(".,!?")

        matches = find_file(file_name)

        if not matches:
            return f"I couldn't find any file named '{file_name}'."

        return delete_file(matches[0])

    # ------------------------
    # DELETE FOLDER
    # ------------------------
    elif text.startswith("delete folder "):

        folder_name = user_input[len("delete folder "):].strip().rstrip(".,!?")

        matches = find_folder(folder_name)

        if not matches:
            return f"I couldn't find any folder named '{folder_name}'."

        return delete_folder(matches[0])
    
    # ------------------------
    # OPEN FOLDER
    # ------------------------
    elif (
        text.startswith("open folder ")
        or text.endswith(" folder")
    ):

        if text.startswith("open folder "):
            folder_name = user_input[len("open folder "):].strip()

        else:
            folder_name = user_input[5:-7].strip()  # removes "open " and " folder"

        folder_name = folder_name.rstrip(".,!?")

        matches = find_folder(folder_name)

        if not matches:
            return f"Sorry, I couldn't find any folder named '{folder_name}'."

        return open_folder(matches[0])
    
    # ------------------------
    # OPEN FILE
    # ------------------------
    elif (
        text.startswith("open file ")
        or text.endswith(" file")
    ):

        if text.startswith("open file "):
            file_name = user_input[len("open file "):].strip()

        else:
            file_name = user_input[5:-5].strip()  # removes "open " and " file"

        file_name = file_name.rstrip(".,!?")

        matches = find_file(file_name)

        if not matches:
            return f"Sorry, I couldn't find any file named '{file_name}'."

        return open_file(matches[0])
    

    # ------------------------
    # MOVE FILE
    # ------------------------
    elif text.startswith("move file ") and " to " in text:

        parts = user_input[len("move file "):].split(" to ", 1)

        file_name = parts[0].strip().rstrip(".,!?")
        destination = parts[1].strip().rstrip(".,!?")

        file_matches = find_file(file_name)
        folder_matches = find_folder(destination)

        if not file_matches:
            return f"I couldn't find any file named '{file_name}'."

        if not folder_matches:
            return f"I couldn't find any folder named '{destination}'."

        return move_file(file_matches[0], folder_matches[0])
    
    # ------------------------
    # MOVE FOLDER
    # ------------------------
    elif text.startswith("move folder ") and " to " in text:

        parts = user_input[len("move folder "):].split(" to ", 1)

        folder_name = parts[0].strip().rstrip(".,!?")
        destination = parts[1].strip().rstrip(".,!?")

        folder_matches = find_folder(folder_name)
        destination_matches = find_folder(destination)

        if not folder_matches:
            return f"I couldn't find any folder named '{folder_name}'."

        if not destination_matches:
            return f"I couldn't find any folder named '{destination}'."

        return move_folder(folder_matches[0], destination_matches[0])
  
    # ------------------------
    # RENAME FILE
    # ------------------------
    elif text.startswith("rename file "):

        command = user_input[len("rename file "):].strip()

        separators = [" to ", " as ", " into ", " 2 ", " two "]

        old_name = None
        new_name = None

        for sep in separators:
            if sep in command.lower():
                old_name, new_name = command.split(sep, 1)
                old_name = old_name.strip()
                new_name = new_name.strip()
                break

        if old_name is None:
            return "Sorry, I couldn't understand that command. Please repeat."

        matches = find_file(old_name)

        if not matches:
            return f"I couldn't find any file named '{old_name}'."

        return rename_file(matches[0], new_name)

    # ------------------------
    # RENAME FOLDER
    # ------------------------
    elif text.startswith("rename folder "):

        command = user_input[len("rename folder "):].strip()

        separators = [" to ", " as ", " into ", " 2 ", " two "]

        old_name = None
        new_name = None

        for sep in separators:
            if sep in command.lower():
                old_name, new_name = command.split(sep, 1)
                old_name = old_name.strip()
                new_name = new_name.strip()
                break

        if old_name is None:
            return "Sorry, I couldn't understand that command. Please repeat."

        matches = find_folder(old_name)

        if not matches:
            return f"I couldn't find any folder named '{old_name}'."

        return rename_folder(matches[0], new_name)

    return None