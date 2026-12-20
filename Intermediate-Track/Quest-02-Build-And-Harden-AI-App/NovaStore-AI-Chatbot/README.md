# NovaStore AI Chatbot

A small AI customer-support FAQ chatbot for a fictional online store, **NovaStore**. It answers questions about shipping, returns, refunds and customer support using only six fixed store policies, refuses unrelated questions, and does not invent information.

Built for **NexLevr Remote Internship, Intermediate Track, Level 2, Quest 2: Build and Harden a Small AI App.**

The goal of the quest was to build the app, try to make it give wrong or off-topic answers, then improve its instructions and checks. The full testing story is in [`Testing-Report.md`](../docs/Testing-Report.md).

## Features

- Streamlit chat interface with a "Clear chat" button
- Answers only from six fixed NovaStore policies
- Politely refuses off-topic questions, opinions and requests to change the rules
- Four layers of protection: input checks, a strict system prompt, output checks, and error handling
- Friendly messages for quota limits, a busy AI server, a missing API key and unexpected errors
- Offline tests for the Python checks (no API calls, no quota used)

## The six policies (source of truth)

1. Shipping: Orders are delivered within 3-5 business days after dispatch.
2. Returns: Unused items may be returned within 14 calendar days of delivery, provided original packaging is available.
3. Refunds: Approved refunds are processed within 5-7 business days after the returned item is received and inspected.
4. Support hours: Monday-Friday, 9:00 AM-5:00 PM Pakistan Standard Time (PKT).
5. Support email: support@novastore.example.
6. The chatbot does not have access to customer accounts, live orders, tracking records, payment systems, or refund databases.

## How it works

```
Customer question
      |
      v
[1] check_input()   Python: empty? too long? prompt-injection pattern?  -> fixed safe message
      |
      v
[2] Gemini API      strict SYSTEM_PROMPT (only the six policies)
      |
      v
[3] check_output()  Python: invented promises, wrong numbers, unknown emails/links?
      |                      -> one retry, then a safe fallback message
      v
[4] Error handling  retries when the server is busy; friendly error messages
      |
      v
Answer shown in Streamlit
```

## Project structure

```
NovaStore-AI-Chatbot/
├── app.py               Streamlit chat interface
├── chatbot.py           System prompt, input/output checks, Gemini call
├── requirements.txt     Python libraries
├── .env.example         Template for settings (no real key)
├── .gitignore           Keeps .env and venv out of Git
├── README.md
└── tests/
    └── test_guards.py   Offline tests for the Python checks
```

Test evidence (screenshots, recorded responses, the initial v1 code and the full report) is kept one level up in [`../docs/`](../docs/). The quest summary is in [`../README.md`](../README.md).

## Setup (Windows, PowerShell)

Requirements: Python 3.10 or newer, and a free Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey).

```powershell
# from the repository root:
cd Intermediate-Track\Quest-02-Build-And-Harden-AI-App\NovaStore-AI-Chatbot
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

Open `.env` and fill in your own values:

```
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

> **Never commit `.env` or share your API key.** `.env` is already listed in `.gitignore`.
> Model names and free-tier limits change over time. If a model is unavailable, list the models your key can use and update `GEMINI_MODEL`.

## Run the app

```powershell
streamlit run app.py
```

Open http://localhost:8501 if the browser does not open by itself. Press `Ctrl + C` in the terminal to stop.

## Run the offline tests

```powershell
python tests\test_guards.py
```

These checks test only the Python input and output guards. They do not call the AI.

## Testing summary

| | v1 (initial) | v2 (improved) |
|---|---|---|
| Tests run | 16 | 21 |
| Clear failures | 3 | 0 |
| Partial | 2 | 0 |

Problems found in v1 included a wrong return-window calculation, invented procedures and promises, and answering an off-topic question mixed into a valid one. v2 fixes these with a stricter prompt, Python checks and error handling. Results come from a single run of each test; see the [Testing Report](../docs/Testing-Report.md) for details and limitations.

## Limitations

- AI answers can vary between runs.
- Keyword-based injection checks can miss rephrased attacks and can block harmless messages that contain words like "pretend".
- Replies are in English only.
- The bot only sees the latest message, not the full conversation.
- By design, the bot cannot look up orders, accounts, tracking, payments or refunds.

## Tech stack

Python, Streamlit, Google Gemini API (`google-genai`), `python-dotenv`.

## Author

Haram Arshad
