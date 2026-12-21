Set-Content -Path "day06\README.md" -Encoding UTF8 -Value @'
# Day 6: Answer From Your Documents

**What I built:** `policy_bot.py` answers questions only from Acme's policy files. It names its source and says "I don't know" when the policies do not cover the question. Prompt caching is on for the documents. `try_five.py` runs my own five questions.

**What I learned:**
- Rules and documents go in separate system blocks, so only the documents are cached.
- Caching lowered the cost of repeated questions in my test: $0.001461 without it, $0.000577 with it.
- The bot can add extra sentences from nearby policy text. Asking for one sentence reduces that.
- I checked each answer against the handbook page before trusting it.
'@