import tkinter as tk
from tkinter import ttk
from typing import Optional


class ConsolePanel(ttk.Frame):
    def __init__(self, master, max_lines: int = 500, **kwargs):
        super().__init__(master, **kwargs)
        self._max_lines = max_lines
        self._lines: list[str] = []

        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

        lbl = ttk.Label(self, text="Console", font=("Segoe UI", 10, "bold"))
        lbl.grid(row=0, column=0, sticky="w", pady=(0, 2))

        self._text = tk.Text(
            self,
            font=("Consolas", 9),
            bg="#1e1e1e",
            fg="#d4d4d4",
            insertbackground="#d4d4d4",
            relief="flat",
            borderwidth=0,
            padx=8,
            pady=8,
            wrap="word",
            state="disabled",
        )
        self._text.grid(row=1, column=0, sticky="nsew")

        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self._text.yview)
        scrollbar.grid(row=1, column=1, sticky="ns")
        self._text.configure(yscrollcommand=scrollbar.set)

        self._text.tag_config("info", foreground="#6A9955")
        self._text.tag_config("warning", foreground="#CE9178")
        self._text.tag_config("error", foreground="#F44747")
        self._text.tag_config("success", foreground="#4EC9B0")

    def append(self, message: str, tag: Optional[str] = None):
        self._text.configure(state="normal")
        self._text.insert("end", message + "\n", tag or "")
        self._text.see("end")
        self._text.configure(state="disabled")
        self._lines.append(message)
        if len(self._lines) > self._max_lines:
            self._lines.pop(0)

    def info(self, message: str):
        self.append(message, "info")

    def warning(self, message: str):
        self.append(message, "warning")

    def error(self, message: str):
        self.append(message, "error")

    def success(self, message: str):
        self.append(message, "success")

    def clear(self):
        self._text.configure(state="normal")
        self._text.delete("1.0", "end")
        self._text.configure(state="disabled")
        self._lines.clear()

    def get_log_text(self) -> str:
        return "\n".join(self._lines)
