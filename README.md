# Gemini AI Chatbot

A lightweight, interactive terminal chatbot powered by **Google Gemini 2.0 Flash** via the 2026 `google-genai` SDK.

## Features

- 💬 Continuous back-and-forth conversation in your terminal
- 🔑 Secure API key entry (hidden input via `getpass`)
- ⚡ Powered by `gemini-2.0-flash` — fast and free-tier friendly
- 🧹 Clean, modular code — easy to extend

## Prerequisites

- Python 3.8+
- A free Gemini API key → [Get one here](https://aistudio.google.com/app/apikey)

## Installation

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/gemini-chatbot.git
cd gemini-chatbot

# 2. (Optional but recommended) Create a virtual environment
python -m venv .venv
source .venv/bin/activate      # macOS/Linux
.venv\Scripts\activate         # Windows

# 3. Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

You'll be prompted to paste your Gemini API key (input is hidden). Then just start chatting:

```
--- Gemini AI Chatbot ---

Enter your Gemini API key (input is hidden for security).
Get one free at: https://aistudio.google.com/app/apikey

Paste your Gemini API key:

========================================
  Gemini AI Chat — type 'exit' to quit
========================================

You: What is the capital of France?

AI: The capital of France is Paris.

--------------------
You: exit
Goodbye!
```

## Project Structure

```
gemini-chatbot/
├── main.py           # Main chatbot script
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

## Customization

- **Switch models** — change the `model` argument in `run_chat()`, e.g. `"gemini-1.5-pro"`
- **Add system instructions** — pass a `config` parameter to `generate_content()` with a system prompt
- **Store chat history** — accumulate messages in a list and pass `contents=history` for multi-turn memory

## License

MIT — do whatever you like with it.
