Set-Content -Path "day02\README.md" -Encoding UTF8 -Value @'
# Day 2: Build a Chatbot

**What I built:** `chatbot.py` is a terminal helpdesk bot for Acme Health. It has a system prompt with a role, a tone and rules. It keeps a history list so it remembers earlier messages, streams each answer, and has /reset and /cost commands.

**What I learned:**
- The API has no memory, so my code must send the history every time.
- The system prompt sets the bot's job and rules for every answer.
- Streaming shows words as they are written.
- Long chats cost more, because the whole history is sent each turn.
'@