import tkinter as tk
from pathlib import Path
from tkinter import ttk

from sitewatch.checker import check_all
from sitewatch.config import load_config


def main() -> None:
    window = tk.Tk()
    window.title("sitewatch")

    columns = ("name", "status", "code", "time", "error")
    table = ttk.Treeview(window, columns=columns, show="headings")

    table.heading("name", text="Name")
    table.heading("status", text="Status")
    table.heading("code", text="Code")
    table.heading("time", text="Response time")
    table.heading("error", text="Error")

    table.column("name", width=160)
    table.column("status", width=70, anchor="center")
    table.column("code", width=60, anchor="center")
    table.column("time", width=100, anchor="e")
    table.column("error", width=320)

    table.tag_configure("up", background="#262626", foreground="#66bb6a")
    table.tag_configure("down", background="#3a1d1d", foreground="#ff6b6b")

    table.pack(fill="both", expand=True, padx=10, pady=10)

    def run_check() -> None:
        config = load_config(Path("config.yaml"))
        results = check_all(config)

        for item in table.get_children():
            table.delete(item)

        for result in results:
            status = "UP" if result.up else "DOWN"
            code = result.status_code or ""
            time = (
                f"{result.response_time_ms} ms"
                if result.response_time_ms is not None
                else ""
            )
            error = result.error or ""
            tag = "up" if result.up else "down"

            table.insert(
                "",
                "end",
                values=(result.name, status, code, time, error),
                tags=(tag,),
            )

    # Knopf "Check now" mit command=run_check

    button = ttk.Button(window, text="Check now", command=run_check)
    button.pack(pady=10)

    window.mainloop()
