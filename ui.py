import tkinter as tk
from tkinter import ttk
import threading

class NimoUI:
    def __init__(self, root, router_callback=None):
        self.root = root
        self.router_callback = router_callback

        # Window Setup
        self.root.title("NIMO Assistant")
        self.root.geometry("1100x680")
        self.root.minsize(900, 550)
        self.root.configure(bg="#0a0a0c")

        self.is_listening = False
        self.active_tab = "Chat"

        # UI Initialization
        self._init_styles()
        self._build_sidebar()
        self._build_dashboard()
        self._build_chat_area()

    def _init_styles(self):
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure(".", background="#0a0a0c", foreground="#ffffff", font=("Segoe UI", 10))
        self.style.configure("Sidebar.TFrame", background="#121215")
        self.style.configure("Dash.TFrame", background="#121215")
        self.style.configure("Card.TFrame", background="#18181b")

    def _build_sidebar(self):
        sidebar = ttk.Frame(self.root, style="Sidebar.TFrame", width=200)
        sidebar.pack(side="left", fill="y", padx=0, pady=0)
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="NIMO", font=("Segoe UI", 20, "bold"), bg="#121215", fg="#ffffff").pack(pady=(20, 2))
        tk.Label(sidebar, text="Your Personal AI Assistant", font=("Segoe UI", 9), bg="#121215", fg="#71717a").pack(pady=(0, 20))

        nav_items = [
            ("💬 Chat", "Chat"),
            ("🛠️ Tools", "Tools"),
            ("💾 Memory", "Memory"),
            ("⚙️ Settings", "Settings")
        ]
        
        self.nav_buttons = {}
        for label_text, key in nav_items:
            btn = tk.Button(
                sidebar, text=label_text, anchor="w", bg="#121215", fg="#a1a1aa", 
                activebackground="#27272a", activeforeground="#ffffff", 
                bd=0, font=("Segoe UI", 11), padx=15, pady=8,
                command=lambda k=key: self.on_nav_click(k)
            )
            btn.pack(fill="x", pady=2)
            self.nav_buttons[key] = btn

    def _build_dashboard(self):
        dash = ttk.Frame(self.root, style="Dash.TFrame", width=230)
        dash.pack(side="right", fill="y", padx=(0, 10), pady=10)
        dash.pack_propagate(False)

        tk.Label(dash, text="System Dashboard", font=("Segoe UI", 12, "bold"), bg="#121215", fg="#ffffff").pack(anchor="w", padx=12, pady=(12, 8))

        statuses = [
            ("🎙️ STT (Speech)", "Ready"),
            ("🧠 Router Engine", "Online"),
            ("🔊 Audio FX", "Active"),
            ("📁 File System", "Connected"),
            ("🤖 LLM Core", "Ready"),
            ("💾 Memory Manager", "Connected"),
            ("🗣️ TTS Engine", "Ready")
        ]
        
        for name, stat in statuses:
            card = ttk.Frame(dash, style="Card.TFrame")
            card.pack(fill="x", padx=10, pady=3)
            tk.Label(card, text=name, font=("Segoe UI", 9, "bold"), bg="#18181b", fg="#ffffff").pack(anchor="w", padx=8, pady=(4, 0))
            tk.Label(card, text=f"● {stat}", font=("Segoe UI", 8), bg="#18181b", fg="#22c55e").pack(anchor="w", padx=8, pady=(0, 4))

    def _build_chat_area(self):
        self.center_frame = ttk.Frame(self.root)
        self.center_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        header = ttk.Frame(self.center_frame)
        header.pack(fill="x", pady=(0, 10))
        self.header_label = tk.Label(header, text="NIMO Chat Dashboard", font=("Segoe UI", 18, "bold"), bg="#0a0a0c", fg="#ffffff")
        self.header_label.pack(side="left")

        self.chat_display = tk.Text(
            self.center_frame, bg="#121215", fg="#ffffff", insertbackground="white", 
            relief="flat", font=("Segoe UI", 11), state="disabled", padx=12, pady=12, wrap="word"
        )
        self.chat_display.pack(fill="both", expand=True, pady=(0, 10))

        self.chat_display.tag_config("user_tag", foreground="#89b4fa", font=("Segoe UI", 11, "bold"))
        self.chat_display.tag_config("nimo_tag", foreground="#a6e3a1", font=("Segoe UI", 11, "bold"))

        input_frame = ttk.Frame(self.center_frame)
        input_frame.pack(fill="x")

        self.entry = tk.Entry(input_frame, bg="#18181b", fg="#ffffff", insertbackground="white", relief="flat", font=("Segoe UI", 11))
        self.entry.pack(side="left", fill="x", expand=True, ipady=8, padx=(0, 8))
        self.entry.bind("<Return>", lambda e: self.send_text_command())

        self.mic_btn = tk.Button(
            input_frame, text="🎙️", bg="#27272a", fg="#ffffff", 
            activebackground="#ef4444", activeforeground="#ffffff", relief="flat", 
            command=self.trigger_voice_listen, width=4
        )
        self.mic_btn.pack(side="left", padx=(0, 8), ipady=4)

        send_btn = tk.Button(
            input_frame, text="Send ➔", bg="#27272a", fg="#ffffff", 
            activebackground="#3f3f46", activeforeground="#ffffff", relief="flat", 
            command=self.send_text_command, padx=12
        )
        send_btn.pack(side="left", ipady=4)

        self.add_message("NIMO", "Online and ready. How can I help you today?")

    def add_message(self, sender, text):
        self.chat_display.config(state="normal")
        tag = "nimo_tag" if sender.lower() == "nimo" else "user_tag"
        self.chat_display.insert("end", f"{sender}: ", tag)
        self.chat_display.insert("end", f"{text}\n\n")
        self.chat_display.config(state="disabled")
        self.chat_display.see("end")

    def on_nav_click(self, key):
        self.active_tab = key
        for k, btn in self.nav_buttons.items():
            if k == key:
                btn.config(bg="#27272a", fg="#ffffff")
            else:
                btn.config(bg="#121215", fg="#a1a1aa")
        
        self.header_label.config(text=f"NIMO {key}")
        if key != "Chat":
            self.add_message("NIMO", f"Switched view to {key} tab.")

    def send_text_command(self):
        text = self.entry.get().strip()
        if not text:
            return
        self.entry.delete(0, "end")
        self.add_message("You", text)
        
        if self.router_callback:
            res = self.router_callback(text)
            self.add_message("NIMO", res)
        else:
            if "youtube" in text.lower() or "play" in text.lower():
                res = "Opening YouTube..."
            else:
                res = f"Processing '{text}'..."
            self.add_message("NIMO", res)

    def trigger_voice_listen(self):
        if self.is_listening:
            return
        self.is_listening = True
        self.mic_btn.config(bg="#ef4444", text="🔴")
        self.add_message("NIMO", "Listening...")

        def _listen():
            if self.router_callback:
                res = self.router_callback("_VOICE_INPUT_")
                self.root.after(0, lambda: self.add_message("NIMO", res))
            else:
                self.root.after(0, lambda: self.add_message("NIMO", "Voice captured."))
            self.root.after(0, self._reset_mic_button)

        threading.Thread(target=_listen, daemon=True).start()

    def _reset_mic_button(self):
        self.is_listening = False
        self.mic_btn.config(bg="#27272a", text="🎙️")

if __name__ == "__main__":
    root = tk.Tk()
    app = NimoUI(root)
    root.mainloop()