from __future__ import annotations
import typer
from rich import print
from typing import Optional

from . import tasks as tasksvc
from . import db
from . import summarizer
from . import emailer
from . import scheduler as plans

app = typer.Typer(add_completion=False, no_args_is_help=True)

task_app = typer.Typer(help="Task management")
notes_app = typer.Typer(help="Notes summarization")
email_app = typer.Typer(help="Email drafting & sending")
plan_app = typer.Typer(help="Planning assistant")

app.add_typer(task_app, name="task")
app.add_typer(notes_app, name="notes")
app.add_typer(email_app, name="email")
app.add_typer(plan_app, name="plan")

@task_app.command("add")
def task_add(
    title: str = typer.Argument(..., help="Title of the task"),
    category: str = typer.Option("general", "--category", "-c"),
    priority: str = typer.Option("medium", "--priority", "-p"),
    due: Optional[str] = typer.Option(None, "--due", "-d", help="YYYY-MM-DD"),
):
    tid = tasksvc.add(title, category, priority, due)
    print(f"[green]Added[/] task {tid}: {title}")

@task_app.command("list")
def task_list(view: Optional[str] = typer.Option(None, "--view", help="today|week|all")):
    rows = tasksvc.list_tasks(view)
    tasksvc.render_table(rows)

@task_app.command("done")
def task_done(task_id: int):
    db.mark_complete(task_id)
    print(f"[green]Completed[/] task {task_id}")

@task_app.command("remove")
def task_remove(task_id: int):
    db.remove_task(task_id)
    print(f"[red]Removed[/] task {task_id}")

@notes_app.command("summarize")
def notes_summarize(text: str = typer.Argument(..., help="Raw notes / minutes")):
    out = summarizer.summarize(text)
    print("\n[bold]Summary[/]:\n" + out)

@notes_app.command("actions")
def notes_actions(text: str = typer.Argument(..., help="Raw notes / minutes"),
                  k: int = typer.Option(5, help="Number of bullets")):
    bullets = summarizer.actionable_bullets(text, k=k)
    print("\n[bold]Action Items:[/]")
    for i, b in enumerate(bullets, 1):
        print(f"{i}. {b}")

@email_app.command("draft")
def email_draft(to: str = typer.Option(..., "--to"),
                subject: str = typer.Option(..., "--subject"),
                context: str = typer.Option(..., "--context"),
                sender_name: str = typer.Option("Your Name", "--sender-name"),
                recipient_name: str = typer.Option("there", "--recipient-name")):
    path = emailer.draft_email(to=to, subject=subject, context=context,
                               sender_name=sender_name, recipient_name=recipient_name)
    print(f"Saved draft at: [cyan]{path}[/]")

@email_app.command("send")
def email_send(to: str = typer.Option(..., "--to"),
               subject: str = typer.Option(..., "--subject"),
               body: str = typer.Option(..., "--body")):
    emailer.send_via_smtp(to, subject, body)
    print("Sent.")

@plan_app.command("today")
def plan_today():
    rows = tasksvc.list_tasks(None)
    picks = plans.plan_today(rows)
    print("\n[bold]Today's Suggested Focus[/]")
    for i, t in enumerate(picks, 1):
        print(f"{i}. {t['title']} ({t['priority']}) [due: {t.get('due_date') or '—'}]")

@plan_app.command("week")
def plan_week():
    rows = tasksvc.list_tasks(None)
    schedule = plans.plan_week(rows)
    print("\n[bold]Week Plan[/]")
    for day, items in schedule.items():
        print(f"\n[underline]{day}[/]")
        for i, t in enumerate(items, 1):
            print(f"  {i}. {t['title']} ({t['priority']}) [due: {t.get('due_date') or '—'}]")

if __name__ == "__main__":
    app()
