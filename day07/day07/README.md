Set-Content -Path "day07\README.md" -Encoding UTF8 -Value @'
# Day 7: Tool Use

**What I built:** `helpdesk_tools.py` is a helpdesk bot that uses two tools. `get_claim_status` looks up a claim from `data/claims.json`. `create_ticket` saves a support ticket, but only after a person approves it. The bot runs a tool loop: it asks Claude for a tool, runs it, sends the result back, and repeats until Claude gives a final answer.

**What I learned:**
- Claude does not run tools itself. It asks for a tool by name, and my code decides what actually runs.
- A tool needs a name, a plain-English description and an input_schema. The description tells Claude when to use it.
- The tool loop checks stop_reason. When it equals "tool_use", the code runs each tool and returns the results.
- Anything that changes data needs a human yes first. Read-only lookups run freely.
- Testing a tool bot means checking the answers and checking the saved data, not only that the code runs.
'@