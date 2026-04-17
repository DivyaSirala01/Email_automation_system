ai-email-automation/
│
├── app/
│   ├── main.py                     # Entry point (API / runner)
│   ├── config.py                   # Environment configs
│
│   ├── core/                       # 🔥 Shared core (scales across steps)
│   │   ├── orchestrator.py         # Central workflow trigger (future LangGraph)
│   │   ├── state.py                # Shared state object
│   │   └── enums.py                # Intent, status enums
│
│   ├── services/                   # External integrations
│   │   └── gmail_service.py        # Step 1 (Gmail API)
│
│   ├── agents/                     # All agents (modular, extendable)
│   │   ├── ingestion/              # ✅ Step 1 lives here
│   │   │   └── email_agent.py
│   │   │
│   │   ├── classification/         # (Step 2 later)
│   │   ├── planning/               # (Step 3 later)
│   │   ├── document/               # (Step 4+)
│   │   ├── approval/               # (Step 5)
│   │   └── execution/              # (DocuSign etc.)
│
│   ├── parsers/                    # Parsing logic (reusable)
│   │   ├── email_parser.py
│   │   └── attachment_parser.py
│
│   ├── models/                     # Shared schemas
│   │   ├── email_model.py
│   │   ├── document_model.py       # (future)
│   │   └── workflow_model.py       # (future)
│
│   ├── storage/                    # File + DB layer
│   │   ├── file_storage.py
│   │   └── db.py                   # (future MongoDB)
│
│   ├── logging/                    # Central logging system
│   │   ├── logger.py
│   │   └── log_schema.py
│
│   └── utils/
│       └── mime_utils.py
│
├── workflows/                      # 🔥 Future workflows (LangGraph-ready)
│   └── email_workflow.py
│
├── scripts/
│   └── run_ingestion.py            # Step 1 runner
│
├── data/
│   └── attachments/
│
├── tests/
│   ├── ingestion/
│   └── parsers/
│
├── .env
├── requirements.txt
└── README.md