"""Your first request to Claude. Needs ANTHROPIC_API_KEY; costs less than a cent."""
import anthropic

client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1000,
    messages=[{"role": "user", "content": "Say hello to someone starting a course on Claude."}],
)

for block in message.content:
    if block.type == "text":
        print(block.text)

print("\nWhy it stopped:", message.stop_reason)
print("Tokens in:", message.usage.input_tokens, "| tokens out:", message.usage.output_tokens)
