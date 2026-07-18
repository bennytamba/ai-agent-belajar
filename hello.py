import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()

response = client.messages.create(
    model="claude-haiku-4-5",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Halo Claude! Aku Benn, IT Engineer dari Indonesia. Kenalan dong, jawab bahasa Indonesia ya!"}
    ]
)

print(response.content[0].text)