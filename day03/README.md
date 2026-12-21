Set-Content -Path "day03\README.md" -Encoding UTF8 -Value @'
# Day 3: Prompting for Developers

**What I built:** `classify.py` sorts support tickets into five categories and scores the prompt on 20 labelled tickets, then 10 new ones.

**What I learned:**
- My first prompt scored 17/20. All three failures were approval questions labelled CLAIMS instead of BENEFITS.
- I added one rule and one example for approval questions, and the score rose to 20/20.
- Judge a prompt by its score, change one thing at a time, and keep the change only if the score goes up.
'@