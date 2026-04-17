# 📥 Step 1 — Email Ingestion (Gmail API)

## 🎯 Objective

Build a reliable email ingestion system that listens to incoming emails, fetches new messages using Gmail APIs, and converts them into a structured format for downstream processing.

This is the **entry point of the entire system** — all workflows depend on this.

---

## 🧠 Responsibilities

The Email Ingestion layer is responsible for:

* Connecting to Gmail securely (OAuth2)
* Fetching new/unread emails
* Extracting:

  * metadata (sender, subject, timestamp)
  * body (plain text / HTML)
  * attachments
* Converting raw emails → structured JSON
* Pushing structured data to downstream pipeline
* Logging ingestion events

---

## 🏗️ System Components

### 1. Gmail Client

* Handles authentication and API communication
* Uses Gmail REST API

### 2. Email Fetcher

* Pulls unread or new emails
* Supports polling or webhook (Pub/Sub)

### 3. Email Parser

* Extracts structured fields
* Handles MIME formats

### 4. Attachment Handler

* Downloads and stores attachments
* Supports PDF, DOCX, images

### 5. Logger

* Tracks ingestion events

---

## 🔐 Authentication (Gmail API)

We use **OAuth 2.0** for secure access.

### Required Scope:

```
https://www.googleapis.com/auth/gmail.readonly
```

### Steps:

1. Create project in Google Cloud Console
2. Enable Gmail API
3. Configure OAuth consent screen
4. Generate credentials (Client ID + Secret)
5. Store tokens securely

---

## 📥 Input

### Source:

* Gmail Inbox

### Data Received:

Raw email object from Gmail API

Example (simplified):

```json
{
  "id": "email_123",
  "threadId": "thread_456",
  "payload": {
    "headers": [...],
    "body": {...},
    "parts": [...]
  }
}
```

---

## 📤 Output (Structured Email Object)

```json
{
  "email_id": "email_123",
  "thread_id": "thread_456",
  "from": "sender@example.com",
  "to": ["receiver@example.com"],
  "subject": "Contract Review Request",
  "timestamp": "2026-04-17T10:30:00Z",
  "body_text": "...",
  "body_html": "...",
  "attachments": [
    {
      "filename": "contract.pdf",
      "mime_type": "application/pdf",
      "file_path": "/storage/contracts/contract.pdf"
    }
  ]
}
```

---

## 🔄 Flow

```
Gmail API → Fetch Emails → Parse MIME → Extract Fields → Store Attachments → Output JSON
```

---

## ⚙️ Implementation Details

### 1. Fetch Emails

Use Gmail API:

```
GET /users/me/messages?q=is:unread
```

Then fetch full message:

```
GET /users/me/messages/{id}
```

---

### 2. Parse Headers

Extract:

* From
* To
* Subject
* Date

---

### 3. Extract Body

Handle MIME types:

* `text/plain`
* `text/html`
* multipart emails

---

### 4. Handle Attachments

Steps:

1. Detect attachment in MIME parts
2. Get attachment ID
3. Download via API
4. Store locally / cloud

---

### 5. Storage Strategy

* Store attachments in:

  * local storage (dev)
  * cloud (S3 / Azure Blob in prod)

---

## 📊 Logging

### Event: Email Received

```json
{
  "event": "email_received",
  "email_id": "email_123",
  "status": "fetched",
  "timestamp": "2026-04-17T10:30:00Z"
}
```

---

### Event: Email Parsed

```json
{
  "event": "email_parsed",
  "email_id": "email_123",
  "has_attachments": true,
  "attachment_count": 1,
  "timestamp": "2026-04-17T10:30:02Z"
}
```

---

### Error Logging

```json
{
  "event": "email_ingestion_error",
  "email_id": "email_123",
  "error": "attachment_download_failed",
  "timestamp": "2026-04-17T10:30:03Z"
}
```

---

## ☁️ Scalability Considerations

### Polling vs Push

#### Option 1: Polling

* Simple
* Runs every X seconds
* Not real-time

#### Option 2: Push (Recommended)

* Gmail Pub/Sub
* Real-time notifications
* Better for production

---

## ⚠️ Edge Cases

* Large attachments (>25MB)
* Multiple attachments
* Corrupted MIME structure
* HTML-only emails
* Spam / auto-generated emails

---

## 🔐 Security Considerations

* Store OAuth tokens securely
* Avoid logging sensitive email content
* Encrypt stored attachments (optional)

---

## 🧪 Example Pseudocode

```python
def fetch_unread_emails():
    messages = gmail_api.list_messages(query="is:unread")
    
    for msg in messages:
        raw_email = gmail_api.get_message(msg["id"])
        
        parsed_email = parse_email(raw_email)
        
        save_attachments(parsed_email["attachments"])
        
        log_event("email_parsed", parsed_email)
        
        send_to_pipeline(parsed_email)
```

---

## ✅ Output of Step 1

At the end of this step, we have:

* Structured email JSON
* Stored attachments
* Logged ingestion events
* Data ready for **Step 2: Intent Classification**

---

## 💎 Summary

This step transforms raw Gmail data into a **structured, reliable input layer**, forming the foundation for all downstream AI workflows.
