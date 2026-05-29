import tkinter as tk
from tkinter import ttk


class ProgressPanel(ttk.Frame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.columnconfigure(0, weight=1)

        self._status_var = tk.StringVar(value="Aguardando...")
        self._status_label = ttk.Label(self, textvariable=self._status_var, font=("Consolas", 9))
        self._status_label.grid(row=0, column=0, sticky="w", pady=(0, 2))

        self._progress = ttk.Progressbar(self, mode="determinate")
        self._progress.grid(row=1, column=0, sticky="ew")

    def set_status(self, text: str, value: int = 0, maximum: int = 100):
        self._status_var.set(text)
        if maximum > 0:
            self._progress["maximum"] = maximum
        self._progress["value"] = value
        self.update_idletasks()

    def set_determinate(self, maximum: int = 100):
        self._progress["mode"] = "determinate"
        self._progress["maximum"] = maximum
        self._progress["value"] = 0

    def set_indeterminate(self):
        self._progress["mode"] = "indeterminate"
        self._progress.start(10)

    def reset(self):
        self._progress["value"] = 0
        self._progress["mode"] = "determinate"
        self._status_var.set("Aguardando...")
