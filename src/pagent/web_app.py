import streamlit as st
from pagent import tasks as tasksvc
from pagent import db
from pagent import summarizer
from pagent import scheduler as plans

st.set_page_config(page_title="Personal Productivity Agent", layout="wide")

st.title("🧠 Personal Productivity Agent (Local-First)")

tab_tasks, tab_notes, tab_plan = st.tabs(["Tasks", "Notes", "Plan"])

with tab_tasks:
    st.header("Tasks")
    with st.form("add_task"):
        title = st.text_input("Title")
        category = st.text_input("Category", value="general")
        priority = st.selectbox("Priority", ["low","medium","high"], index=1)
        due = st.date_input("Due date", value=None)
        submitted = st.form_submit_button("Add Task")
        if submitted and title:
            tid = tasksvc.add(title, category, priority, due.isoformat() if due else None)
            st.success(f"Added task {tid}")

    view = st.selectbox("View", ["all","today","week"], index=0)
    rows = tasksvc.list_tasks(None if view=="all" else view)
    st.dataframe(rows)

    done_id = st.number_input("Mark complete (ID)", step=1, min_value=0)
    if st.button("Complete"):
        db.mark_complete(int(done_id))
        st.success(f"Completed task {int(done_id)}")

    rm_id = st.number_input("Remove (ID)", step=1, min_value=0, key="rm")
    if st.button("Remove"):
        db.remove_task(int(rm_id))
        st.warning(f"Removed task {int(rm_id)}")

with tab_notes:
    st.header("Notes & Summarization")
    raw = st.text_area("Paste notes")
    if st.button("Summarize") and raw.strip():
        out = summarizer.summarize(raw)
        st.subheader("Summary")
        st.write(out)

with tab_plan:
    st.header("Suggested Plan")
    rows = tasksvc.list_tasks(None)
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Today")
        picks = plans.plan_today(rows)
        st.table([{"title": t["title"], "priority": t["priority"], "due": t["due_date"]} for t in picks])
    with col2:
        st.subheader("Week")
        plan = plans.plan_week(rows)
        st.json(plan)
