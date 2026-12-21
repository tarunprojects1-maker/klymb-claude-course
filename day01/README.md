# Day 1: Your First API Call

**What I built:** `hello.py` sends one question to Claude and prints the answer, the stop reason and the token counts. `ask.py` asks any question and prints what the call cost.

**What I learned:**
- Every call needs a model, a max_tokens limit and a messages list.
- If max_tokens is too small, the answer is cut off and the stop reason says max_tokens.
- Cost depends on input and output tokens, priced per million tokens.
- The API key belongs in `.env`, never in code.