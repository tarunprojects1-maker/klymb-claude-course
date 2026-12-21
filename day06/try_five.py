"""Day 6 exercise: ask the policy bot 5 questions of your own."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from day06.policy_bot import answer_from_policies

questions = [
    "Does my plan cover physiotherapy?",
    "What is the late fee for paying my premium on time?",
    "How many days do I have to add a new baby to my plan?",
    "Does Acme cover pet insurance?",
    "What is the deductible for my plan?",
]

for q in questions:
    answer, usage = answer_from_policies(q)
    print(f"Q: {q}\nA: {answer}\n")