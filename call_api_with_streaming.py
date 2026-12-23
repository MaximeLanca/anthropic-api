from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()
model = "claude-haiku-4-5"

def add_user_message(messages, text):
    user_message = {"role" : "user", "content": text}
    messages.append(user_message)

def add_assitant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)

def chat(messages, system=None, temperature=1.0):
    params= {
        "model" : model,
        "max_token" : 1000,
        "messages" : messages,
        "temperature" : temperature
    }

    if system:
        params["system"] = system

    message = client.messages.create(**params)
    return message.content[0].text

messages = []

add_user_message(messages, "Write a 1 sentence description of a fake database")

stream = client.messages.create(
    model=model,
    max_tokens=1000,
    messages=messages,
    stream=True
)
for event in stream:
    print(event)

messages = []
add_user_message(messages, "Write a 1 sentence description of a fake database" )
with client.messages.stream(
    model=model,
    max_tokens=1000,
    messages=messages
)  as stream:
    for text in stream.text_stream:
        #print(text, end="")
        pass
stream.get_final_message()