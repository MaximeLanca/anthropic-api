import json

from anthropic import Anthropic
from anthropic.types import MessageParam
from dotenv import load_dotenv

load_dotenv()

client = Anthropic()
MODEL = "claude-haiku-4-5"


def add_user_message(messages: list[MessageParam], text: str) -> None:
    messages.append({"role": "user", "content": text})


def add_assistant_message(messages: list[MessageParam], text: str) -> None:
    messages.append({"role": "assistant", "content": text})


def chat(
    messages: list[MessageParam],
    system: str | None = None,
    stop_sequences: list[str] | None = None,
) -> str:
    params = {
        "model": MODEL,
        "max_tokens": 1000,
        "messages": messages,
    }
    if system:
        params["system"] = system
    if stop_sequences:
        params["stop_sequences"] = stop_sequences

    message = client.messages.create(**params)

    if message.stop_reason == "max_tokens":
        raise ValueError("Réponse coupée : augmente max_tokens")

    return message.content[0].text


def main() -> None:
    messages: list[MessageParam] = []

    add_user_message(messages, "Generate a very short EventBridge rule as JSON")
    add_assistant_message(messages, "```json")  

    answer = chat(messages, stop_sequences=["```"])

    rule = json.loads(answer)  
    print(json.dumps(rule, indent=2))


if __name__ == "__main__":
    main()