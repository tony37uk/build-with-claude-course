"""Optional: ask the real Claude. Needs ANTHROPIC_API_KEY; costs a few cents at most.

Runs a small test set: three questions the handbook answers and three it does not.
"""
import anthropic

from assistant import build_request, read_answer
from handbook import HANDBOOK

QUESTIONS = [
    ("How long do customers have to return something?", "found"),
    ("What time do you close on Thursday?", "found"),
    ("Can you service my electric bike?", "found"),
    ("Do you offer a student discount?", "not_found"),
    ("How much does a standard service cost?", "not_found"),
    ("Who is the workshop manager?", "not_found"),
]

client = anthropic.Anthropic()
correct = 0
for question, expected in QUESTIONS:
    response = client.messages.create(
        model="claude-sonnet-5-5", max_tokens=4096, **build_request(question, HANDBOOK)
    )
    answer = read_answer(response, HANDBOOK)
    correct += answer.status == expected
    print(f"\nQ: {question}\n   {answer.status} (expected {expected})")
    if answer.text:
        print(f"   {answer.text}\n   Sources: {', '.join(answer.sources) or 'none'}")
print(f"\n{correct} out of {len(QUESTIONS)} as expected")
