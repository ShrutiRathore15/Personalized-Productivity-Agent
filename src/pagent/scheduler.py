from __future__ import annotations
from datetime import datetime, timedelta
from typing import List, Dict, Any

PRIORITY_WEIGHT = {"low": 1, "medium": 2, "high": 3}

def suggest_order(tasks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Sort tasks by (completed asc, due soonest, priority desc)."""
    def score(t: Dict[str, Any]) -> tuple:
        due = t.get("due_date")
        due_dt = datetime.max
        if due:
            try:
                due_dt = datetime.strptime(due, "%Y-%m-%d")
            except Exception:
                pass
        return (t.get("completed", 0), due_dt, -PRIORITY_WEIGHT.get(t.get("priority","medium"), 2))
    return sorted(tasks, key=score)

def plan_today(tasks: List[Dict[str, Any]], work_hours: int = 8) -> List[Dict[str, Any]]:
    """Very simple heuristic: take top N high/medium priority tasks."""
    ordered = [t for t in suggest_order(tasks) if not t.get("completed")]
    # naive slice: 1 task per hour
    return ordered[:work_hours]

def plan_week(tasks: List[Dict[str, Any]]) -> Dict[str, List[Dict[str, Any]]]:
    """Distribute top 25 tasks across the next 5 days."""
    ordered = [t for t in suggest_order(tasks) if not t.get("completed")][:25]
    out: Dict[str, List[Dict[str, Any]]] = {}
    today = datetime.now().date()
    for i, task in enumerate(ordered):
        day = today + timedelta(days=i // 5)
        out.setdefault(str(day), []).append(task)
    return out
