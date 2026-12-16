"""Day 1 task: ask Claude a question and print what it cost.

Fill in each TODO, then run from the course folder:
    python day01/ask.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # lets us import the shared files

from common import get_client, text_of
from config import MODEL, PRICES


def cost(usage, model=MODEL):
    """Return the cost of one call in US dollars."""
    return (usage.input_tokens * PRICES[model]["input"] + usage.output_tokens * PRICES[model]["output"]) / 1_000_000


def ask(question, model=MODEL):
    """Send one question to Claude. Return the answer text and the usage."""
    client = get_client()
    reply = client.messages.create(
        model=model,
        max_tokens=500,
        messages=[{"role": "user", "content": question}],
    )
    return text_of(reply), reply.usage


if __name__ == "__main__":
    question = input("Ask Claude: ")
    answer, usage = ask(question)
    print("\n" + answer + "\n")
    print(f"Tokens in/out: {usage.input_tokens}/{usage.output_tokens}")
    print(f"Cost: ${cost(usage):.6f}")