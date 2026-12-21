from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

client = Anthropic()
model = "claude-haiku-4-5"

message = client.messages.create(
    model = model,
    max_tokens=1000,
    messages=[
        {
            "role":"user",
            "content" : "What is the quantum computer? Answer is one sentence "
        }
    ]

)   

message = client.messages.create(
    model = model,
    max_tokens=1000,
    messages = [
        {
            "role" : "user",
            "context" : "Write another sentence"
        }
    ],

)

print(message.content[0].text)