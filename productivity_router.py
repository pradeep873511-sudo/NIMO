import re
from .reminder import set_reminder
from tools.productivity.notes_tasks import handle_task_notes

WORD_TO_NUM = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, 
    "ten": 10, "fifteen": 15, "twenty": 20, "thirty": 30
}

def parse_minutes(text: str) -> float:
    match = re.search(r'(\d+|one|two|three|four|five|ten|fifteen|twenty|thirty)\s*minute', text, re.IGNORECASE)
    if match:
        val = match.group(1).lower()
        return float(WORD_TO_NUM.get(val, val))
    return 1.0

def run_productivity_tool(text: str) -> str:
    lower = text.lower().strip()
    
    # 1. REMINDERS
    if "remind me" in lower or "set reminder" in lower:
        try:
            msg = re.sub(r'.*?(remind me to|set reminder to)', '', lower, flags=re.IGNORECASE)
            msg = re.sub(r'in\s+.*', '', msg).strip()
            
            mins = parse_minutes(lower)
            return set_reminder(msg if msg else "reminder", mins)
        except Exception:
            return "Please specify reminder format like: 'Remind me to take a break in 2 minutes'."

    # 2. NOTES, TASKS & CLEAR COMMANDS
    if any(w in lower for w in ["note", "task", "todo", "show", "list", "day", "clear", "delete", "remove"]):
        return handle_task_notes(text)

    return "Productivity command not recognized."