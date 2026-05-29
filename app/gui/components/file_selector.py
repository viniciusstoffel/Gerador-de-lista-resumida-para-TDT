import tkinter as tk
from tkinter import filedialog
from tkinter import ttk
from typing import Optional, Callable


class FileSelector(ttk.Frame):
    def __init__(
        self,
        master,
        label: str,
        command_label: str,
        filetypes: list[tuple[str, str]],
        is_folder: bool = False,
        default_path: Optional[str] = None,
        on_select: Optional[Callable[[str], None]] = None,
        **kwargs,
    ):
        super().__init__(master, **kwargs)
        self._filetypes = filetypes
        self._is_folder = is_folder
        self._on_select = on_select
        self._path_var = tk.StringVar(value=default_path or "")

        self.columnconfigure(1, weight=1)

        lbl = ttk.Label(self, text=label, font=("Segoe UI", 10, "bold"))
        lbl.grid(row=0, column=0, sticky="w", padx=(0, 5))

        self._entry = ttk.Entry(self, textvariable=self._path_var, font=("Consolas", 9))
        self._entry.grid(row=0, column=1, sticky="ew", padx=(0, 5))

        self._btn = ttk.Button(self, text=command_label, command=self._browse)
        self._btn.grid(row=0, column=2)

    def _browse(self):
        if self._is_folder:
            path = filedialog.askdirectory(title="Selecionar pasta")
        else:
            path = filedialog.askopenfilename(title="Selecionar arquivo", filetypes=self._filetypes)
        if path:
            self._path_var.set(path)
            self._entry.xview_moveto(1.0)
            if self._on_select:
                self._on_select(path)

    @property
    def path(self) -> str:
        return self._path_var.get()

    @path.setter
    def path(self, value: str):
        self._path_var.set(value)
        self._entry.xview_moveto(1.0)
