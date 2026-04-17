# 🧠 AI Email Automation System

## 🚀 Overview

An **agentic AI system** that automates email workflows by understanding incoming emails, routing tasks, processing documents, and executing actions like approvals and document signing.

---

## ✨ Features

* 📥 Email parsing & intent classification
* 🧠 Dynamic workflow routing (Planner Agent)
* 📄 Document ingestion (PDF/DOCX)
* 🔁 Version control (`v1, v2, v3...`)
* 📝 Redlining (track document changes)
* 🛑 Human-in-the-loop approval
* ✍️ DocuSign integration for signing
* 🧠 Stateful memory (history + audit logs)

---

## 🧩 Architecture

```id="arch1"
Email → Intent → Planner → Processing → Approval → Execution → Storage
```

---

## 🔁 Workflow

1. Receive email
2. Classify intent
3. Route via planner
4. Process documents (if any)
5. Generate response
6. Human approval (if required)
7. Execute (email / DocuSign)
8. Store results

---

## ⚙️ Tech Stack

* FastAPI
* LangGraph
* LangChain + OpenAI
* FAISS / Chroma
* MongoDB

---

## 💎 Summary

Transforms unstructured emails into **structured, trackable workflows** with AI-driven automation and human oversight.

---
