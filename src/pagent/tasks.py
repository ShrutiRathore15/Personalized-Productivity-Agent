from __future__ import annotations
from datetime import date
from typing import List, Dict, Any

from rich.table import Table
from rich.console import Console

from . import db

console = Console()

VALID_PRIORITIES = ["low", "medium", "high"]

def add(title: str, category: str = "general", priority: str = "medium", due: str | None = None) -> int:
    if priority not in VALID_PRIORITIES:
        raise ValueError(f"priority must be one of {VALID_PRIORITIES}")
    return db.add_task(title, category, priority, due)

def list_tasks(view: str | None = None) -> List[Dict[str, Any]]:
    return list(db.list_tasks(view))

def render_table(rows: List[Dict[str, Any]]) -> None:
    t = Table(title="Tasks")
    t.add_column("ID", justify="right")
    t.add_column("Title")
    t.add_column("Cat")
    t.add_column("Pri")
    t.add_column("Due")
    t.add_column("Done")
    for r in rows:
        t.add_row(str(r["id"]), r["title"], r["category"], r["priority"], str(r["due_date"] or ""), "✅" if r["completed"] else "—")
    console.print(t)
