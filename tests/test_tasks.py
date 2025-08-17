from pagent import db, tasks

def test_add_and_list(tmp_path, monkeypatch):
    monkeypatch.setenv("PAGENT_DB_PATH", str(tmp_path / "tasks.db"))
    db.init_db()
    tid = tasks.add("Write tests", "dev", "high", None)
    rows = tasks.list_tasks(None)
    assert any(r["id"] == tid for r in rows)
