Set-Content -Path "day05\README.md" -Encoding UTF8 -Value @'
# Day 5: Images and PDFs

**What I built:** `receipts.py` reads 5 receipt photos into a table with date, provider and amount, and saves out/receipts.csv. `ask_pdf.py` answers 5 questions about a benefits PDF, each with a page number.

**What I learned:**
- An image or PDF is sent as base64 data inside the message, with a media_type.
- Ask for a page number so the answer can be checked against the source.
- Check the output yourself: compare two receipt amounts and two PDF pages by hand.
'@