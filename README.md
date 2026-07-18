\# AI Agent with Anthropic Claude API



Personal project untuk belajar membangun AI Agent menggunakan Python dan Anthropic Claude API.



\## Projects



\### 1. Hello Claude (`hello.py`)

Basic API call ke Claude — fondasi komunikasi dengan LLM via API.



\### 2. Multi-turn Chat Agent (`chat.py`)

Chat agent dengan memory — Claude bisa mengingat konteks percakapan sebelumnya menggunakan conversation history management.



\### 3. Tools Agent (`tools\_agent.py`)

AI Agent dengan tool use — Claude dapat secara otomatis memilih dan mengeksekusi tools yang tepat:

\- `get\_time()` — mengambil waktu sistem

\- `calculator()` — kalkulasi matematika

\- `get\_system\_info()` — informasi sistem komputer



\## Tech Stack

\- Python 3.13

\- Anthropic Claude API (claude-haiku-4-5)

\- python-dotenv



\## Concepts Learned

\- LLM API integration

\- Conversation memory management

\- ReAct agent pattern (Reason → Act → Observe)

\- Tool use / function calling



\## Setup

1\. Clone repo ini

2\. Install dependencies: `pip install anthropic python-dotenv`

3\. Buat file `.env` dengan API key: `ANTHROPIC\_API\_KEY=your\_key`

4\. Jalankan script yang diinginkan: `python tools\_agent.py`

