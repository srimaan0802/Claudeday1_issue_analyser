# Claude Day 1 — Issue Analyzer

A FastAPI service that classifies and analyzes customer support issues using both keyword-based rules and the Claude AI API.

---

## Project Purpose

This service accepts a free-text issue description and returns a structured analysis including category, priority, root cause, recommended action, and a confidence score. It supports two classification modes:

- **Keyword classifier** — fast, rule-based classification with no external API call
- **Claude AI analyzer** — deep analysis powered by the Anthropic Claude API

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Web framework | FastAPI |
| Data validation | Pydantic v2 |
| AI integration | Anthropic Claude API |
| Testing | Pytest |
| Environment config | python-dotenv |
| Runtime | Python 3.11+ |

---

## Setup Steps

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd claude-day1-issue-analyzer
```

### 2. Create a virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
```bash
cp .env.example .env
```

Edit `.env` and fill in your values:
```
ANTHROPIC_API_KEY=your_api_key_here
CLAUDE_MODEL=claude-opus-4-5
```

Get your API key from: https://console.anthropic.com

---

## How to Run Locally

```bash
uvicorn app.main:app --reload
```

The server starts at: `http://127.0.0.1:8000`

Interactive API docs available at: `http://127.0.0.1:8000/docs`

---

## API Endpoints

### `GET /`
Health check.

**Response:**
```json
{ "status": "running" }
```

---

### `POST /issues/classify`
Fast keyword-based classification. No external API call.

**Request:**
```json
{ "issue_text": "I cannot login to my account" }
```

**Response:**
```json
{
  "category": "access",
  "priority": "medium",
  "recommendation": "Verify user credentials and account access."
}
```

**Categories:** `billing` | `access` | `performance` | `data_sync` | `general`

**Priority levels:** `low` | `medium` | `high`

---

### `POST /issues/analyze-with-claude`
Deep AI-powered analysis using the Claude API.

**Request:**
```json
{ "issue_text": "Payments are failing for all enterprise customers since this morning" }
```

**Response:**
```json
{
  "category": "billing",
  "priority": "high",
  "possible_root_cause": "Payment gateway timeout or misconfiguration affecting enterprise tier",
  "recommended_action": "Check payment gateway logs and escalate to billing engineering team",
  "needs_human_review": true,
  "confidence_score": 0.92
}
```

**Constraints:** `issue_text` must be between 10 and 2000 characters.

---

## How to Run Tests

```bash
pytest tests/ -v
```

Expected output: all tests passing.

```
tests/test_issue_service.py::test_payment_issue_category_is_billing PASSED
tests/test_issue_service.py::test_payment_issue_priority_is_high PASSED
tests/test_issue_service.py::test_login_issue_category_is_access PASSED
tests/test_issue_service.py::test_performance_issue_category_is_performance PASSED
tests/test_issue_service.py::test_unknown_issue_category_is_general PASSED
tests/test_issue_service.py::test_unknown_issue_priority_is_low PASSED
tests/test_issue_service.py::test_data_sync_issue_category_is_data_sync PASSED
tests/test_issue_service.py::test_data_sync_issue_priority_is_medium PASSED
tests/test_issue_service.py::test_mismatch_triggers_data_sync PASSED
tests/test_issue_service.py::test_stale_data_triggers_data_sync PASSED
tests/test_issue_service.py::test_not_updated_triggers_data_sync PASSED
tests/test_issue_service.py::test_claude_response_has_confidence_score PASSED
tests/test_issue_service.py::test_confidence_score_is_between_0_and_1 PASSED
```

---

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `ANTHROPIC_API_KEY` | Yes | Your Anthropic API key from console.anthropic.com |
| `CLAUDE_MODEL` | Yes | Claude model to use e.g. `claude-opus-4-5` |

Copy `.env.example` to `.env` and fill in the values. Never commit `.env` to version control.

---

## What Claude API Is Used For

The `/issues/analyze-with-claude` endpoint sends the issue text to the Claude API with a structured system prompt. Claude is instructed to return a JSON object with the following fields:

| Field | Type | Description |
|-------|------|-------------|
| `category` | string | One of: `billing`, `access`, `performance`, `data_sync`, `general` |
| `priority` | string | One of: `low`, `medium`, `high` |
| `possible_root_cause` | string | Claude's assessment of what likely caused the issue |
| `recommended_action` | string | Suggested next step to resolve the issue |
| `needs_human_review` | boolean | Whether a human agent should review this issue |
| `confidence_score` | float | How confident Claude is in the analysis (0.0 to 1.0) |

The response is validated against the `ClaudeIssueAnalysisResponse` Pydantic model before being returned to the caller. If Claude returns invalid or incomplete JSON, a 500 error is returned and the raw response is logged internally.

---

## Project Structure

```
app/
├── main.py               # App entry point, logging config
├── models/
│   └── issue_models.py   # Pydantic request/response schemas
├── routes/
│   └── issue_routes.py   # API endpoint definitions
└── services/
    ├── issue_service.py   # Keyword-based classification logic
    └── claude_service.py  # Claude API integration
tests/
└── test_issue_service.py  # Unit tests
.env.example               # Environment variable template
```
