import json
import os
import re

DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")

def load_data():
    if not os.path.exists(DATA_FILE):
        return {"notes": [], "tasks": []}
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return {"notes": [], "tasks": []}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def handle_task_notes(user_input: str) -> str:
    text = user_input.lower().strip()
    data = load_data()

    # --- 1. CLEAR / DELETE OPTIONS ---
    if "clear" in text or "delete" in text or "remove" in text:
        if "task" in text or "todo" in text or "list" in text:
            data["tasks"] = []
            save_data(data)
            return "Cleared all tasks from your list."
        
        if "note" in text:
            data["notes"] = []
            save_data(data)
            return "Cleared all saved notes."
            
        if "all" in text or "everything" in text:
            data["tasks"] = []
            data["notes"] = []
            save_data(data)
            return "Cleared all tasks and notes."

    # --- 2. VIEWING TASKS / NOTES ---
    if "show" in text or "view" in text or "list" in text:
        if "note" in text:
            if not data["notes"]:
                return "You don't have any saved notes."
            notes_str = ", ".join([f"'{n}'" for n in data["notes"]])
            return f"Your notes are: {notes_str}."
        
        if "task" in text or "todo" in text or "to do" in text or "day" in text:
            if not data["tasks"]:
                return "Your task list is empty."
            tasks_str = ", ".join([f"'{t}'" for t in data["tasks"]])
            return f"Your tasks are: {tasks_str}."

    # --- 3. ADDING NOTES ---
    if "note" in text:
        clean_text = re.sub(r".*?\b(take a note|add note|save note|note down|note)\b", "", user_input, flags=re.IGNORECASE).strip()
        clean_text = re.sub(r"^(that|to|about)\s+", "", clean_text, flags=re.IGNORECASE).strip()
        
        if clean_text:
            data["notes"].append(clean_text)
            save_data(data)
            return f"Saved note: '{clean_text}'."
        return "What note would you like me to save?"

    # --- 4. ADDING TASKS ---
    if "task" in text or "todo" in text or "to do" in text:
        clean_text = re.sub(r".*?\b(add task|create task|add to do|task)\b", "", user_input, flags=re.IGNORECASE).strip()
        clean_text = re.sub(r"^(that|to)\s+", "", clean_text, flags=re.IGNORECASE).strip()
        
        if clean_text:
            data["tasks"].append(clean_text)
            save_data(data)
            return f"Added task: '{clean_text}'."
        return "What task would you like to add?"

    return "I couldn't process that task or note request."