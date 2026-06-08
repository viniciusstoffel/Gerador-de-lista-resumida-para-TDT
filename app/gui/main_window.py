import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
from typing import Optional
from datetime import datetime
import ttkbootstrap as tb
from ttkbootstrap.constants import *

from app.gui.components.file_selector import FileSelector
from app.gui.components.console_panel import ConsolePanel
from app.gui.components.progress_bar import ProgressPanel
from app.gui.components.buttons import ActionButtons
from app.services.config_service import ConfigService
from app.core.pipeline import Pipeline
from app.utils.constants import APP_NAME, APP_VERSION
import threading


class MainWindow:
    def __init__(self):
        self._config_service = ConfigService()
        self._pipeline: Optional[Pipeline] = None
        self._running = False

        self._root = tb.Window(
            title=f"{APP_NAME} v{APP_VERSION}",
            themename=self._config_service.config.theme,
            resizable=(True, True),
            size=(900, 700),
            minsize=(700, 500),
        )

        self._build_ui()
        self._bind_events()

    def _build_ui(self):
        main = ttk.Frame(self._root, padding=15)
        main.pack(fill="both", expand=True)
        main.columnconfigure(0, weight=1)
        main.rowconfigure(3, weight=1)

        title = ttk.Label(
            main,
            text=f"{APP_NAME} v{APP_VERSION}",
            font=("Segoe UI", 16, "bold"),
            anchor="center",
        )
        title.grid(row=0, column=0, sticky="ew", pady=(0, 15))

        cfg = self._config_service.config

        self._input_selector = FileSelector(
            main,
            label="Input:",
            command_label="Selecionar Input",
            filetypes=[("Arquivos Excel", "*.xlsx;*.xls")],
            default_path=cfg.last_input_dir,
        )
        self._input_selector.grid(row=1, column=0, sticky="ew", pady=(0, 5))

        self._adms_selector = FileSelector(
            main,
            label="Base ADMS:",
            command_label="Selecionar Base ADMS",
            filetypes=[("Arquivos Excel", "*.xlsx;*.xls")],
            default_path=cfg.last_adms_path,
        )
        self._adms_selector.grid(row=2, column=0, sticky="ew", pady=(0, 5))

        self._output_selector = FileSelector(
            main,
            label="Output:",
            command_label="Selecionar Output",
            filetypes=[],
            is_folder=True,
            default_path=cfg.last_output_dir,
        )
        self._output_selector.grid(row=3, column=0, sticky="new", pady=(0, 5))

        progress_frame = ttk.Frame(main)
        progress_frame.grid(row=4, column=0, sticky="ew", pady=(5, 5))
        progress_frame.columnconfigure(0, weight=1)
        self._progress = ProgressPanel(progress_frame)
        self._progress.grid(row=0, column=0, sticky="ew")

        console_frame = ttk.Frame(main)
        console_frame.grid(row=5, column=0, sticky="nsew", pady=(5, 5))
        console_frame.columnconfigure(0, weight=1)
        console_frame.rowconfigure(0, weight=1)
        self._console = ConsolePanel(console_frame)
        self._console.grid(row=0, column=0, sticky="nsew")

        btn_frame = ttk.Frame(main)
        btn_frame.grid(row=6, column=0, sticky="ew", pady=(5, 0))
        self._buttons = ActionButtons(btn_frame, on_process=self._on_process)
        self._buttons.set_clear_callback(self._console.clear)
        self._buttons.pack(fill="x")

    def _bind_events(self):
        self._root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _on_process(self):
        input_path = self._input_selector.path
        output_path = self._output_selector.path
        adms_path = self._adms_selector.path

        if not input_path or not Path(input_path).exists():
            messagebox.showerror("Erro", "Selecione um arquivo de input válido.")
            return
        if not adms_path or not Path(adms_path).exists():
            messagebox.showerror("Erro", "Selecione a base ADMS.")
            return
        if not output_path or not Path(output_path).is_dir():
            messagebox.showerror("Erro", "Selecione uma pasta de output válida.")
            return

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        output_file = Path(output_path) / f"lista_resumida_{Path(input_path).stem}_{timestamp}.xlsx"

        self._config_service.set_last_input_dir(str(Path(input_path).parent))
        self._config_service.set_last_output_dir(output_path)
        self._config_service.set_last_adms_path(adms_path)

        self._running = True
        self._buttons.set_process_enabled(False)
        self._console.clear()
        self._progress.reset()

        thread = threading.Thread(
            target=self._run_pipeline,
            args=(input_path, output_file, adms_path),
            daemon=True,
        )
        thread.start()

    def _run_pipeline(self, input_path: str, output_path: Path, adms_path: str):
        try:
            self._pipeline = Pipeline(status_callback=self._status_callback)
            success, valid_count, error_count, out_file = self._pipeline.run(
                Path(input_path),
                output_path,
                Path(adms_path),
            )
            self._root.after(0, self._on_pipeline_finished, success, valid_count, error_count, out_file)
        except Exception as e:
            self._root.after(0, self._on_pipeline_error, str(e))

    def _status_callback(self, message: str, current: int, total: int):
        self._root.after(0, self._update_ui_status, message, current, total)

    def _update_ui_status(self, message: str, current: int, total: int):
        self._progress.set_status(message, current, total)
        if "✓" in message or "encontrado" in message:
            self._console.success(message)
        elif "✗" in message or "não encontrado" in message:
            self._console.warning(message)
        else:
            self._console.info(message)

    def _on_pipeline_finished(self, success: bool, valid_count: int, error_count: int, out_file: Path):
        self._running = False
        self._buttons.set_process_enabled(True)
        self._progress.set_determinate()

        if success:
            summary = (
                f"Processamento concluído!\n"
                f"Sinais válidos: {valid_count}\n"
                f"Sinais com erro: {error_count}\n"
                f"Arquivo: {out_file}"
            )
            self._console.success(summary)
            messagebox.showinfo("Sucesso", summary)
        else:
            self._console.error("Processamento finalizado com erros.")

    def _on_pipeline_error(self, error_msg: str):
        self._running = False
        self._buttons.set_process_enabled(True)
        self._console.error(f"Erro: {error_msg}")
        messagebox.showerror("Erro", f"Ocorreu um erro durante o processamento:\n{error_msg}")

    def _on_close(self):
        if self._running:
            if not messagebox.askokcancel("Aviso", "Processamento em andamento. Deseja sair?"):
                return
        self._root.destroy()

    def run(self):
        self._root.mainloop()
