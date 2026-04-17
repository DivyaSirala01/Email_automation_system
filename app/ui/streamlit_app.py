import streamlit as st
from app.agents.ingestion.email_agent import EmailAgent

st.set_page_config(page_title="AI Email Automation", layout="wide")

st.title("📧 AI Email Automation System")

# Initialize agent
email_agent = EmailAgent()

# Sidebar
st.sidebar.header("Controls")
fetch_button = st.sidebar.button("📥 Fetch Emails")

# State
if "emails" not in st.session_state:
    st.session_state.emails = []

# Fetch emails
if fetch_button:
    with st.spinner("Fetching emails..."):
        emails = email_agent.ingest()
        st.session_state.emails = emails
        st.success(f"Fetched {len(emails)} emails")

# Layout
col1, col2 = st.columns([1, 2])

# 📥 Email List
with col1:
    st.subheader("Inbox")

    for idx, email in enumerate(st.session_state.emails):
        if st.button(f"{email['subject']}", key=idx):
            st.session_state.selected_email = email

# 📄 Email Details
with col2:
    st.subheader("Email Details")

    if "selected_email" in st.session_state:
        email = st.session_state.selected_email

        st.markdown(f"**From:** {email['from']}")
        st.markdown(f"**Subject:** {email['subject']}")
        st.markdown(f"**Timestamp:** {email['timestamp']}")

        st.divider()

        st.markdown("### Body")
        st.write(email["body_text"])

        st.divider()

        st.markdown("### Attachments")

        if email["attachments"]:
            for att in email["attachments"]:
                st.write(f"📎 {att['filename']}")
        else:
            st.write("No attachments")

    else:
        st.info("Select an email to view details")