# Personal Productivity Agent (Open-Source, Local-First)

An autonomous(ish) personal productivity agent that runs **locally** with **free & open-source** tooling.
It manages tasks, suggests schedules, summarizes notes, and drafts emails — with an optional web UI.

## ✨ Key Features
- **Task Management** (SQLite): add/list/complete/remove, categories, priorities, due dates.
- **Schedule Assistant**: simple daily/weekly suggestions using local rules.
- **Summarization**: local FLAN-T5 (`google/flan-t5-small`) via Hugging Face Transformers.
- **Email Drafting**: generate/save drafts locally; optional SMTP send (Gmail/Outlook).
- **Interfaces**: Rich-powered CLI (default) and Streamlit web UI (optional).
- **Local-First**: no paid APIs. Models run on your machine. (Downloads are free from HF.)

> Top-notch quality: typed Python, modular design, tests, CLI help, env-config, MIT licensed.

---

## 🧱 Architecture
```
User (CLI / Web)
    ↓
 Tasks ── SQLite (local db)
 Scheduler (priorities & due dates)
 Summarizer (local HF model)
 Email Drafts (saved locally / SMTP optional)
    ↓
 Output (Rich CLI / Streamlit)
```

## 🗂 Repo Layout
```
personal-productivity-agent/
├─ src/pagent/
│  ├─ __init__.py
│  ├─ cli.py               # Typer CLI entrypoint
│  ├─ config.py            # .env + defaults
│  ├─ db.py                # SQLite schema + helpers
│  ├─ tasks.py             # Task CRUD + business logic
│  ├─ scheduler.py         # Suggestions & reminders
│  ├─ summarizer.py        # Local FLAN-T5 wrapper
│  ├─ emailer.py           # Draft generation + SMTP (optional)
│  └─ web_app.py           # Streamlit app (optional)
├─ data/                   # Local SQLite & .ics files
├─ drafts/                 # Generated email drafts
├─ tests/                  # Pytest unit tests
├─ .env.example
├─ LICENSE
├─ pyproject.toml
├─ requirements.txt
└─ README.md
```

## 🔧 Requirements
- Python 3.10+
- 8GB+ RAM recommended
- (Optional) GPU for faster inference

## 📦 Installation
```bash
# 1) Create & activate a venv
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2) Install
pip install -r requirements.txt

# 3) (Optional) First-run model download (free)
python -c "from transformers import pipeline; pipeline('summarization', model='google/flan-t5-small')"
```

## ⚙️ Configuration
Copy `.env.example` → `.env` and adjust if needed.

Key envs:
- `PAGENT_DB_PATH` (default: `data/tasks.db`)
- `PAGENT_DRAFTS_DIR` (default: `drafts`)
- `SMTP_HOST`, `SMTP_PORT`, `SMTP_USERNAME`, `SMTP_PASSWORD` (optional, only if sending emails)
- `SENDER_EMAIL` (optional)

## 🚀 Usage (CLI)
```bash
# Show help
python -m pagent --help

# Tasks
python -m pagent task add "Finish report" --category work --priority high --due 2025-08-20
python -m pagent task list --view today
python -m pagent task done 3
python -m pagent task remove 5

# Summarize notes
python -m pagent notes summarize "Long meeting notes here..."

# Draft email
python -m pagent email draft --to alice@example.com --subject "Status Update" --context "Summarize progress on X"

# Suggest schedule for today
python -m pagent plan today
```

## 🌐 Optional Web UI (Streamlit)
```bash
streamlit run src/pagent/web_app.py
```

## 🧪 Tests
```bash
pytest -q
```

## 📨 SMTP (Optional)
To actually send an email (instead of just drafting), set SMTP env vars. Gmail usually needs an App Password.

## 🛡 Privacy
- All data stored locally in `data/` and `drafts/`
- No paid APIs. HF model weights download once (free).

## 🗺 Roadmap
- [ ] Local embeddings + retrieval (FAISS) for note memory
- [ ] Smart priority suggestions (rule-based → ML later)
- [ ] ICS calendar import/export
- [ ] Desktop notifications

## 🪪 License
MIT — do anything, just keep the license.
