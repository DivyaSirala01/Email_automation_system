# 🎨 UI Documentation — AI Email Automation System (Streamlit)

---

## 🧠 Overview

This UI provides a **visual interface** for the AI Email Automation System, enabling users to:

* View incoming emails
* Inspect parsed email data
* Track workflow state (future steps)
* Interact with the system (fetch, approve, etc.)

Built using **Streamlit**, the UI is lightweight, fast to develop, and ideal for demonstrating agentic workflows.

---

## 🎯 Goals

* Provide **real-time visibility** into email ingestion
* Enable **interaction with the system** (trigger actions)
* Visualize **workflow state and outputs**
* Serve as a **demo + debugging interface**

---

## 🏗️ Architecture

```text
Streamlit UI
     ↓
Email Agent (Ingestion)
     ↓
Gmail Service
```

Future:

```text
Streamlit UI
     ↓
FastAPI Backend
     ↓
Agent Workflow (LangGraph)
```

---

## 📁 File Structure

```text
ui/
└── streamlit_app.py   # Main UI application
```

---

## 🧩 UI Components

---

### 🔹 1. Header

**Purpose:**
Displays application identity

**Elements:**

* Title: `AI Email Automation System`

---

### 🔹 2. Sidebar Controls

**Purpose:**
User interaction and system triggers

**Elements:**

* 📥 **Fetch Emails Button**

  * Triggers email ingestion via `EmailAgent`

---

### 🔹 3. Email Inbox Panel (Left Column)

**Purpose:**
Displays list of ingested emails

**Data Shown:**

* Subject
* Sender (optional enhancement)
* Timestamp (optional enhancement)

**Behavior:**

* Each email is clickable
* Clicking sets `selected_email` in session state

---

### 🔹 4. Email Detail Panel (Right Column)

**Purpose:**
Displays full details of selected email

**Data Shown:**

* Sender
* Subject
* Timestamp
* Email body (text)
* Attachments

---

### 🔹 5. Attachments Section

**Purpose:**
Displays files attached to email

**Behavior:**

* Lists filenames
* Future: download/view support

---

## 🔄 State Management

Streamlit uses `st.session_state` for persistence.

### Stored Variables:

```python
st.session_state.emails           # List of fetched emails
st.session_state.selected_email   # Currently selected email
```

---

## 🔁 UI Flow

1. User clicks **Fetch Emails**
2. Email Agent fetches and parses emails
3. Emails stored in session state
4. Inbox panel updates
5. User selects an email
6. Details displayed on right panel

---

## 📊 Example UI Layout

```
-------------------------------------------------
| Sidebar         | Inbox       | Email Details  |
|-----------------|-------------|----------------|
| Fetch Emails    | Email 1     | From: ...      |
|                 | Email 2     | Subject: ...   |
|                 | Email 3     | Body: ...      |
|                 |             | Attachments    |
-------------------------------------------------
```

---

## ⚙️ Integration Points

| Component     | Integration Target     |
| ------------- | ---------------------- |
| Email Agent   | Gmail Service          |
| UI Button     | `email_agent.ingest()` |
| Display Layer | Parsed Email Model     |

---

## 🔮 Future UI Enhancements

---

### 🧠 Intent Display (Step 2)

Show:

```text
Intent: Contract / Support
```

---

### 🧠 Planner Decision (Step 3)

Show:

```text
Workflow: Document Pipeline
```

---

### 📄 Document View (Step 4)

* Version (`v1, v2, v3`)
* Redlined changes

---

### 🛑 Approval Controls (Step 5)

Buttons:

* Approve
* Reject

---

### ✍️ Execution Status (Step 6)

* DocuSign status
* Signed document link

---

### 📊 Logs Panel

* Show system logs
* Debug events
* Timestamps

---

## 🎨 UI Design Principles

* **Simple and readable**
* **Two-column layout for clarity**
* **Action on left, detail on right**
* **Expandable for future steps**
* **Minimal cognitive load**

---

## ⚠️ Limitations (Current)

* No real-time updates (manual refresh)
* No authentication layer
* No backend API separation yet
* Attachments not previewable

---

## 💎 Summary

The Streamlit UI acts as a **visual control panel** for the AI Email Automation System, enabling users to:

* Observe email ingestion
* Interact with workflows
* Inspect system outputs

It is designed to **scale seamlessly** as additional agents and steps are introduced.
