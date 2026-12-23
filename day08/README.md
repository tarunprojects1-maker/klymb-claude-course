# Day 8: Testing and Comparing Models

**What I built:** `run_tests.py` runs a list of 20 questions from `data/tests.csv` through the bot. It checks each answer against an expected word, counts the passes, and adds up the cost. I ran the tests on Haiku and Sonnet and recorded the results in `results.md`.

**What I learned:**
- A bot needs a test list, not a single check. One good answer proves little.
- A test passes when the answer contains the expected text. Trick questions expect "don't know".
- Both models passed 20/20, but Sonnet cost about 18 times more, so the cost matters as much as accuracy.
- In practice mode both models give the same simulated answers, so the choice must be retested on live Claude.
