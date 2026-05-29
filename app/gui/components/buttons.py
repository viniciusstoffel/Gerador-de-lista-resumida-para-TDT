from tkinter import ttk
from typing import Optional, Callable


class ActionButtons(ttk.Frame):
    def __init__(self, master, on_process: Optional[Callable] = None, **kwargs):
        super().__init__(master, **kwargs)

        self._process_btn = ttk.Button(
            self,
            text="PROCESSAR",
            command=on_process,
            style="success.TButton",
            width=20,
        )
        self._process_btn.pack(side="left", padx=(0, 5))

        self._clear_btn = ttk.Button(
            self,
            text="Limpar Console",
            command=None,
            width=15,
        )
        self._clear_btn.pack(side="left", padx=(0, 5))

    @property
    def process_button(self) -> ttk.Button:
        return self._process_btn

    @property
    def clear_button(self) -> ttk.Button:
        return self._clear_btn

    def set_process_callback(self, callback: Callable):
        self._process_btn.configure(command=callback)

    def set_clear_callback(self, callback: Callable):
        self._clear_btn.configure(command=callback)

    def set_process_enabled(self, enabled: bool):
        state = "normal" if enabled else "disabled"
        self._process_btn.configure(state=state)
