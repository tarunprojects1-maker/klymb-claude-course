import sys; sys.path.insert(0, ".")
from common import get_client, text_of

client = get_client()

reply = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=20,
    messages=[{"role": "user", "content": "Explain a health insurance deductible in 2 sentences."}],
)

print(text_of(reply))
print("Stopped because:", reply.stop_reason)
print("Tokens in/out:", reply.usage.input_tokens, reply.usage.output_tokens)