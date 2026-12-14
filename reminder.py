import time
import threading
import os
from plyer import notification

def set_reminder(message: str, minutes: float) -> str:
    seconds = int(minutes * 60)
    
    def alarm_thread():
        time.sleep(seconds)
        
        # 1. Show Windows Toast Notification with the reminder label
        try:
            notification.notify(
                title="⏰ NIMO Reminder!",
                message=message,
                app_name="NIMO Assistant",
                timeout=15
            )
        except Exception:
            pass
            
        # 2. Play Windows Alarm Sound
        os.system("powershell -c (New-Object Media.SoundPlayer 'C:\\Windows\\Media\\alarm01.wav').PlaySync()")

    # Run in background so NIMO stays responsive
    t = threading.Thread(target=alarm_thread, daemon=True)
    t.start()
    
    return f"Reminder set: '{message}' in {minutes} minute(s)."