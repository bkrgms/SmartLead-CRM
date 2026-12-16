# SmartLead CRM

A local, AI-ready CRM prototype for inbound customer messages from Instagram and WhatsApp. It simulates normalized message events and demonstrates persistence, duplicate prevention, deterministic intent categorization, and lead-message status tracking.

**Scope:** No real Meta connection, no live LLM, no automatic replies, no authentication. Use fictional data only. This is a proof of concept, not a production CRM.

## Features
- Simulated inbound message webhook (Instagram / WhatsApp)
- SQLite relational customer and message storage
- Idempotent ingestion with a unique `(channel, external_id)` constraint
- Rule-based intent categories (pricing, appointment, documents, application, other)
- Inbox, status filtering and updating, counts, and a duplicate-event test button
- Swagger/OpenAPI documentation and automated backend tests

## Run locally
Python 3.10+ is required. From the project directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app:app --reload
```

Open http://127.0.0.1:8000/ and http://127.0.0.1:8000/docs.
The database `crm.db` is created automatically on startup. It is excluded from Git.

## Example event

The endpoint accepts a **normalized, synthetic** payload; it does not accept the actual raw Meta event format.

```bash
curl -X POST http://127.0.0.1:8000/webhooks/demo \
  -H 'Content-Type: application/json' \
  -d '{"channel":"instagram","message_id":"demo-001","sender_id":"customer-001","text":"Almanya vizesi için fiyat bilgisi?"}'
```

First request: `{"received":true,"duplicate":false}`. Repeat the same request: `{"received":true,"duplicate":true}`. There is still only one message for this ID in the Instagram channel.

## Architecture

```text
Simulator (HTML/JS) --> POST /webhooks/demo
                              |
                        Pydantic validation
                              |
                       Rule-based classifier
                              |
                      SQLite transaction
                      customers 1 --- N messages
                              |
Dashboard <--------- GET /api/messages
Dashboard ---------> PATCH /api/messages/{message_id}/status
```

| File | Responsibility |
| --- | --- |
| `app.py` | API routes, payload validation, app startup |
| `database.py` | Schema, transactions, parameterized SQL, duplicate prevention |
| `classifier.py` | Deterministic category baseline; not AI |
| `static/index.html` | Dashboard markup |
| `static/app.js` | Fetch calls, form handling, UI rendering |
| `static/style.css` | Responsive layout |
| `tests/test_api.py` | Isolated API tests |

## API

| Method | Path | Purpose |
| --- | --- | --- |
| POST | `/webhooks/demo` | Ingest normalized event |
| GET | `/api/messages` | Read inbox |
| PATCH | `/api/messages/{message_id}/status` | Change message status |

Message states: `new`, `in_progress`, `resolved`. Messages and customers are separate tables. A sender is identified by channel and external sender ID; no cross-channel identity merging is performed. Status is per message, not per lead or conversation.

## Tests

```bash
python -m unittest discover -s tests -v
```

Tests use a temporary database and cover ingestion/deduplication, status changes and missing IDs, validation, channel-scoped identities, and dashboard/static serving.

## Production roadmap

1. Implement Meta webhook GET challenge verification and POST signature validation (HMAC), subscribe to message events and map raw Instagram/WhatsApp payloads to the normalized event format. Use official API permissions, HTTPS, secret management and account-scoped external identifiers. Handle attachments, outgoing echoes, retries, multiple events per payload and unsupported events.
2. Add authentication, role-based access, PostgreSQL migrations, pagination, audit logs, backups and privacy/retention controls. Use an authenticated queue/worker for long-running processing.
3. Replace or augment deterministic classification with structured LLM output, confidence/uncertainty handling, evaluation and human review. Protect against prompt injection and avoid sending sensitive personal data unnecessarily.
4. Add conversation/lead-level status, assignment, follow-up tasks, notifications and an authorized outbound messaging workflow. Respect provider policies and applicable privacy rules.

## Demo script

Send a simulated Instagram pricing question, a WhatsApp appointment question, then resend the last event to show deduplication. Change a message status and refresh the page to demonstrate persistence. Open Swagger and show the normalized request schema.
