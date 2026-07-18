from dotenv import load_dotenv
from anthropic import Anthropic
import datetime
import platform
import math

load_dotenv()
client = Anthropic()

# =====================
# DEFINISI TOOLS
# =====================
tools = [
    {
        "name": "get_time",
        "description": "Ambil waktu dan tanggal sekarang",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "calculator",
        "description": "Hitung operasi matematika",
        "input_schema": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "Ekspresi matematika, contoh: 1234 * 5678"
                }
            },
            "required": ["expression"]
        }
    },
    {
        "name": "get_system_info",
        "description": "Ambil informasi sistem komputer",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
]

# =====================
# FUNGSI TOOLS
# =====================
def get_time():
    now = datetime.datetime.now()
    return f"Sekarang: {now.strftime('%A, %d %B %Y — %H:%M:%S')}"

def calculator(expression):
    try:
        result = eval(expression, {"__builtins__": {}}, {"math": math})
        return f"Hasil {expression} = {result}"
    except Exception as e:
        return f"Error: {str(e)}"

def get_system_info():
    info = {
        "OS": platform.system(),
        "Version": platform.version(),
        "Machine": platform.machine(),
        "Processor": platform.processor()
    }
    return "\n".join([f"{k}: {v}" for k, v in info.items()])

def run_tool(tool_name, tool_input):
    if tool_name == "get_time":
        return get_time()
    elif tool_name == "calculator":
        return calculator(tool_input["expression"])
    elif tool_name == "get_system_info":
        return get_system_info()

# =====================
# AGENT LOOP
# =====================
messages = []
print("Tools Agent siap! Ketik 'exit' untuk keluar.\n")
print("Coba tanya:")
print("- Jam berapa sekarang?")
print("- Berapa 1234 x 5678?")
print("- Cek info sistem komputer ini\n")

while True:
    user_input = input("Kamu: ")
    
    if user_input.lower() == "exit":
        print("Bye!")
        break
    
    messages.append({"role": "user", "content": user_input})
    
    # Agent loop
    while True:
        response = client.messages.create(
            model="claude-haiku-4-5",
            max_tokens=1024,
            system="Kamu asisten IT yang helpful. Gunakan tools yang tersedia untuk menjawab. Jawab bahasa Indonesia.",
            tools=tools,
            messages=messages
        )
        
        # Kalau Claude mau pakai tool
        if response.stop_reason == "tool_use":
            tool_use = next(b for b in response.content if b.type == "tool_use")
            tool_result = run_tool(tool_use.name, tool_use.input)
            
            print(f"\n[Claude pakai tool: {tool_use.name}]")
            
            messages.append({"role": "assistant", "content": response.content})
            messages.append({
                "role": "user",
                "content": [{
                    "type": "tool_result",
                    "tool_use_id": tool_use.id,
                    "content": tool_result
                }]
            })
        
        # Kalau Claude udah selesai
        else:
            reply = response.content[0].text
            messages.append({"role": "assistant", "content": reply})
            print(f"\nClaude: {reply}\n")
            break