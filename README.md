# Travel Reimbursement Approval Agent

## Overview

This project implements an AI-powered Travel Reimbursement Approval Agent using Python and the Groq LLM.

The agent reviews employee travel reimbursement claims against company travel policies, verifies receipts, calculates the approved reimbursement amount, and returns a structured decision.

The solution demonstrates a lightweight Agentic AI workflow where the LLM decides which tools to use before generating the final response.

---

## Features

- AI-powered reimbursement decision making
- Policy-aware reasoning
- Multi-step tool calling
- Receipt validation
- Approved amount calculation
- Structured JSON output
- Manual Review support for uncertain cases

---

## Project Structure

```
travel-reimbursement-agent/
│
├── agent.py
├── main.py
├── prompts.py
├── tools.py
├── claims.json
├── policy.md
├── requirements.txt
├── .env.example
├── screenshots/
└── README.md
```

---

## AI Workflow

```
Employee Claim
        │
        ▼
Travel Reimbursement Agent
        │
        ▼
LLM
        │
        ├── read_policy()
        ├── check_receipts()
        ├── calculate_approved_amount()
        ▼
Final Decision
```

The LLM selects the appropriate tool whenever additional information is required. The Python application executes the requested tool and returns the result to the LLM, which continues reasoning until it generates the final decision.

---

## Available Tools

### read_policy()

Reads the company travel reimbursement policy from `policy.md`.

### check_receipts()

Checks whether all required receipts are available.

### calculate_approved_amount()

Applies reimbursement rules and calculates the final approved amount.

---

## Technologies Used

- Python
- LangChain Groq
- Groq (Llama 3.3 70B)
- JSON
- Markdown

---

## Setup

### Install dependencies

```bash
pip install -r requirements.txt
```

### Create a `.env` file

```
GROQ_API_KEY=YOUR_GROQ_API_KEY
```

### Run

```bash
python main.py
```

---

## Sample Output

```json
{
    "decision": "Partially Approved",
    "approved_amount": 11500,
    "reason": "Hotel expense exceeded the reimbursement limit.",
    "policy_violations": [
        "Hotel expense exceeded the maximum reimbursement limit."
    ]
}
```

---

## Assumptions

- Sample policy is used.
- Sample reimbursement claims are provided in JSON format.
- Receipts are represented using metadata only.
- Business rules are simplified for demonstration purposes.

---

## Future Improvements

- FastAPI endpoint
- Web interface
- PDF receipt parsing
- OCR integration
- Database support
- Multi-policy support
- Audit logging
- Authentication


## Design Choices

This project implements a lightweight custom AI agent instead of using a framework-specific agent implementation.

The agent follows an iterative workflow:

1. Receives a reimbursement claim.
2. Determines which tool is required.
3. Executes the requested tool.
4. Feeds the tool output back to the LLM.
5. Repeats until a final decision is generated.

This approach was chosen because it:
- Keeps the implementation lightweight and easy to understand.
- Demonstrates the underlying agentic workflow without relying on framework abstractions.
- Makes the orchestration logic explicit and easy to customize.
- Aligns with the assignment's emphasis on GenAI reasoning, tool usage, and workflow control.



## Input Format

The agent accepts a reimbursement claim in JSON format.

Example:

```json
{
    "employee_name": "Ritesh",
    "trip": {
        "from": "Pune",
        "to": "Bangalore"
    },
    "expenses": [
        {
            "category": "Hotel",
            "amount": 10000,
            "receipt_available": true
        },
        {
            "category": "Food",
            "amount": 2500,
            "receipt_available": true
        },
        {
            "category": "Taxi",
            "amount": 1000,
            "receipt_available": true
        }
    ]
}
```

The application reads this input from `claims.json` and processes it through the AI agent.