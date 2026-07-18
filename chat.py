from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()

messages = []

print("Chat sama Claude! Ketik 'exit' untuk keluar.\n")

while True:
    user_input = input("Kamu: ")
    
    if user_input.lower() == "exit":
        print("Bye!")
        break
    
    messages.append({"role": "user", "content": user_input})
    
    response = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=1024,
        system="Kamu asisten IT yang helpful. Jawab dalam bahasa Indonesia yang casual.",
        messages=messages
    )
    
    reply = response.content[0].text
    messages.append({"role": "assistant", "content": reply})
    
    print(f"\nClaude: {reply}\n")