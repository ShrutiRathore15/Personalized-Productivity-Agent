from __future__ import annotations
import sqlite3
from pathlib import Path
from typing import Iterable, Optional, Dict, Any

from .config import settings

SCHEMA = """
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    category TEXT DEFAULT 'general',
    priority TEXT DEFAULT 'medium', -- low | medium | high
    due_date TEXT,                  -- YYYY-MM-DD
    completed INTEGER DEFAULT 0,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_tasks_due ON tasks(due_date);
CREATE INDEX IF NOT EXISTS idx_tasks_completed ON tasks(completed);
"""

def _connect() -> sqlite3.Connection:
    Path(settings.db_path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(settings.db_path)
    conn.row_factory = sqlite3.Row
    return conn

def init_db() -> None:
    with _connect() as conn:
        conn.executescript(SCHEMA)
        conn.commit()

def add_task(title: str, category: str = "general", priority: str = "medium", due_date: Optional[str] = None) -> int:
    init_db()
    with _connect() as conn:
        cur = conn.execute(
            "INSERT INTO tasks (title, category, priority, due_date) VALUES (?,?,?,?)",
            (title, category, priority, due_date),
        )
        conn.commit()
        return cur.lastrowid

def list_tasks(view: Optional[str] = None) -> Iterable[Dict[str, Any]]:
    init_db()
    query = "SELECT * FROM tasks"
    params = ()
    if view == "today":
        query += " WHERE date(due_date) = date('now') AND completed = 0"
    elif view == "week":
        query += " WHERE date(due_date) BETWEEN date('now') AND date('now','+7 days') AND completed = 0"
    query += " ORDER BY completed ASC, due_date IS NULL, due_date ASC, priority DESC, created_at ASC"
    with _connect() as conn:
        rows = conn.execute(query, params).fetchall()
        return [dict(r) for r in rows]

def mark_complete(task_id: int) -> None:
    init_db()
    with _connect() as conn:
        conn.execute("UPDATE tasks SET completed = 1, updated_at = CURRENT_TIMESTAMP WHERE id = ?", (task_id,))
        conn.commit()

def remove_task(task_id: int) -> None:
    init_db()
    with _connect() as conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        conn.commit()
