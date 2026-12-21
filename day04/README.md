Set-Content -Path "day04\README.md" -Encoding UTF8 -Value @'
# Day 4: Getting JSON Back

**What I built:** `extract.py` reads 10 member emails and returns a structured Inquiry for each: member name, claim ID, category, urgent flag and summary. The results are saved to `out/inquiries.csv`.

**What I learned:**
- messages.parse with a Pydantic model returns a Python object, not text.
- A missing value comes back as None, not an invented value.
- A try/except around each call means one failed email does not stop the run.
'@