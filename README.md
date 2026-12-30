# Voice Note Task Agent

Converts a voice-note transcript into structured tasks with owners, due dates, and priorities — ready for Todoist, Notion, or a calendar.

Built by **Merhan Mahmoud** — Agentic AI Engineer (Python, LangChain, RAG, n8n, OpenAI API), based in 6th of October, Egypt.

## Features
- Task extraction from free-form spoken language
- Relative date resolution (tomorrow, Friday, next week)
- Priority detection from urgency cues
- JSON output for automation tools like n8n
- Arabic-English friendly keyword handling for common cues

## Run the demo
```bash
python3 app.py
```

## Run the tests
```bash
python3 -m pytest tests/ -q
```

## Design notes
- **Offline-first:** the demo runs with the Python standard library only, so anyone can clone and run it in seconds. Production swaps (LLM, APIs, databases) are isolated behind small functions.
- **Explainable:** outputs carry scores, reasons, or citations instead of opaque answers.
- **Human in the loop:** risky or low-confidence cases are flagged for a person rather than silently automated.

## Tech
Python 3.10+ · standard library · pytest-compatible tests
