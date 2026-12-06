from datetime import datetime

import streamlit as st

from app.pipeline import answer
from app.retrieval import Index

st.set_page_config(page_title="ASHA Companion", page_icon="🩺", layout="centered")
st.markdown("""<style>
.hero{background:linear-gradient(120deg,#1F4788,#00796B);padding:22px;border-radius:14px;color:white;margin-bottom:14px}
.hero h2{color:white;margin:0;padding:0}
.urgent{background:#C62828;color:white;padding:18px;border-radius:12px;font-size:1.15rem;font-weight:700}
</style>
<div class="hero"><h2>🩺 ASHA Companion</h2>Offline protocol help for home visits</div>""", unsafe_allow_html=True)

with st.sidebar:
    st.header("Visit details")
    name = st.text_input("Patient name or ID")
    village = st.text_input("Village")
    st.divider()
    st.caption("Hackathon prototype. Not clinically validated.")

q = st.text_input("Ask a question", placeholder="e.g. ORS kaise banaye")


def checklist(title, items, key):
    st.subheader(title)
    return [(s, st.checkbox(s, key=f"{key}-{i}")) for i, s in enumerate(items)]


if q:
    r = answer(q, Index())
    if r["type"] == "urgent":
        plan = r["plan"]
        st.markdown(f'<div class="urgent">🚨 {r["text"]}</div>', unsafe_allow_html=True)
        a, b = st.columns(2)
        a.metric("Ambulance", "102")
        b.metric("Priority", "EMERGENCY")
        done = checklist("✅ Emergency plan", plan["steps"], q)
        st.progress(sum(d for _, d in done) / len(done))
        st.subheader("⛔ Avoid")
        for x in plan["avoid"]:
            st.error(x)
        note = "\n".join(
            ["REFERRAL NOTE", f"Time: {datetime.now():%d-%m-%Y %H:%M}", f"Patient: {name}", f"Village: {village}",
             f"Reported: {q}", f"Flag: possible {plan['title']}", ""]
            + [f"[{'x' if d else ' '}] {s}" for s, d in done])
        st.download_button("📄 Download referral note", note, "referral_note.txt")
        st.caption(f"Based on: [{plan['source']}]({plan['url']}). 'Avoid' items are app safety rules.")
    elif r["type"] == "answer":
        d = r["doc"]
        st.success(f"📘 {d['title']}")
        if "info" in d:
            st.subheader("📋 Key facts")
            for x in d["info"]:
                st.markdown(f"- {x}")
        if "steps" in d:
            checklist("✅ What to do", d["steps"], q)
        if "watch" in d:
            st.subheader("⚠️ Refer immediately if")
            for x in d["watch"]:
                st.warning(x)
        st.caption(f"Source {d['id']}: [{d['source']}]({d['url']})")
    else:
        st.warning(f"👩‍⚕️ {r['text']}")
else:
    st.info("Type a question in Hinglish or English.")
