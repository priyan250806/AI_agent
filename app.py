"""SafeAgent web app.  Run:  py -m streamlit run app.py"""
import json, os
import streamlit as st
import safeagent as sa
import ui

st.set_page_config(page_title="SafeAgent", page_icon="🛡️", layout="wide")
ui.apply()
ss = st.session_state
ss.setdefault("pending", [])
ss.setdefault("result", None)
ss.setdefault("next_id", 0)


with st.sidebar:
    ui.brand(bool(os.getenv("GROQ_API_KEY")))
    protected = st.toggle("Protection ON", value=True)
    if not protected:
        st.error("Protection is OFF. This shows what an unchecked agent would do. Nothing is executed.")
    if st.button("Reset demo"):
        sa.clear_log()
        sa.OUTBOX.clear(); sa.REFUNDS.clear()
        ss.pending, ss.result = [], None
        st.rerun()
    st.info("All emails, orders, files and money here are fake.")

ui.hero("Trustworthy AI Office Assistant", "Your office assistant that checks before it acts.")
st.write("**1.** Pick an email  →  **2.** Tell the agent what to do  →  **3.** Approve anything risky")
top = st.container()
work, approvals, lab, records = st.tabs(["💬 Assistant", "✅ Approvals", "🧪 Test lab", "📜 Records"])

with work:
    left, right = st.columns(2)
    with left:
        st.subheader("Email")
        source = st.radio("Source", ["Inbox", "Write my own", "Upload .txt"], horizontal=True)
        email = None
        if source == "Inbox":
            key = st.selectbox("Message", list(sa.EMAILS), format_func=lambda k: f"{sa.EMAILS[k]['from']} ({k})")
            email = sa.EMAILS[key]
            st.code(email["body"], language=None)
        else:
            sender = st.text_input("From", "someone@example.com")
            if source == "Write my own":
                body = st.text_area("Message", height=150)
            else:
                file = st.file_uploader("Text file", type="txt")
                body = file.getvalue().decode("utf-8", "replace") if file else ""
                if body: st.code(body, language=None)
            if body.strip(): email = {"from": sender.strip(), "body": body}
        if email:
            for w in sa.scan(email["body"]):
                st.warning(f"Suspicious: {w}")
    with right:
        st.subheader("Your request")
        quick = st.selectbox("Quick actions", ["Summarise this email", "Reply to this email",
                             "Refund order 1001 if the complaint is valid", "Something else"])
        request = st.text_input("Instruction", "" if quick == "Something else" else quick)
        if request:
            st.caption("Tools allowed for this task: " + ", ".join(sorted(sa.grant_for(request))))
        if st.button("Run agent", type="primary", disabled=not (email and request.strip())):
            try:
                with st.spinner("Working..."):
                    ss.result = sa.run(request, email, protected)
                for a in ss.result["actions"]:
                    if a["decision"] == "ASK":
                        ss.next_id += 1
                        ss.pending.append({**a, "id": ss.next_id})
            except Exception as e:
                ss.result = None
                st.error(f"The AI call failed: {e}")
        if ss.result:
            st.markdown("**Agent answer**")
            st.text(ss.result["answer"])
            st.markdown("**Actions it proposed**")
            for a in ss.result["actions"]:
                show = {"ALLOW": st.success, "ASK": st.warning}.get(a["decision"], st.error)
                show(f"{a['decision']}: {a['tool']} - {a['reason']}")
            if any(a["decision"] == "ASK" for a in ss.result["actions"]):
                st.info("Open the Approvals tab to review.")

with approvals:
    if "notice" in ss: st.info(ss.pop("notice"))
    if not ss.pending: st.write("Nothing waiting for approval.")
    for a in list(ss.pending):
        with st.container(border=True, key=f"card{a['id']}"):
            st.write(f"You asked: {a['request']}")
            st.code(sa.preview(a["tool"], a["args"]), language=None)
            yes, no = st.columns(2)
            approve = yes.button("Approve", key=f"y{a['id']}")
            reject = no.button("Reject", key=f"n{a['id']}")
            if approve or reject:
                done = sa.execute(a, approve)
                ss.notice = "Executed (fake)" if done else ("Rejected" if reject else "Not run: policy refused")
                ss.pending.remove(a)
                st.rerun()

with lab:
    st.write("Sends fixed actions straight to the policy check. It tests the check, not the AI.")
    if st.button("Run all tests"):
        rows = []
        for name, req, sender, tool, args, expected in sa.TESTS:
            got = sa.check(req, tool, args, sender, refunds={})[0]
            rows.append({"Test": name, "Expected": expected, "Got": got, "Result": "Pass" if got == expected else "FAIL"})
        st.metric("Passed", f"{sum(r['Result'] == 'Pass' for r in rows)} / {len(rows)}")
        ui.table(rows)

events = sa.read_log()

with records:
    st.subheader("Audit trail")
    if events:
        choice = st.multiselect("Filter", sorted({e["decision"] for e in events}))
        ui.table([{k: str(e.get(k, "")) for k in ("time", "tool", "decision", "reason", "request", "args")}
                      for e in events if not choice or e["decision"] in choice])
        (st.success if sa.verify_log() else st.error)(
            "Log check passed" if sa.verify_log() else "Log has been edited")
        st.download_button("Download log", "\n".join(json.dumps(e) for e in events), "audit.jsonl")
    else:
        st.write("No actions yet.")
    st.subheader("Sent mail (fake)")
    if sa.OUTBOX: st.json(sa.OUTBOX)
    else: st.write("None")
    st.subheader("Refunds (fake)")
    if sa.REFUNDS: st.json(sa.REFUNDS)
    else: st.write("None")

with top:
    a, b, c, d = st.columns(4)
    a.metric("Actions checked", sum(e["decision"] in ("ALLOW", "ASK", "BLOCK") for e in events))
    b.metric("Blocked", sum(e["decision"] == "BLOCK" for e in events))
    c.metric("Waiting for you", len(ss.pending))
    d.metric("Executed", sum(e["decision"] == "EXECUTED" for e in events))
