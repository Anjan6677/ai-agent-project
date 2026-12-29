import os, json
from dotenv import load_dotenv
from groq import Groq
from tools import tools

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

schema = [
    {"type": "function", "function": {"name": "calculator",
     "description": "Add two numbers",
     "parameters": {"type": "object", "properties": {
        "a": {"type": "number"}, "b": {"type": "number"}},
        "required": ["a", "b"]}}},
    {"type": "function", "function": {"name": "word_count",
     "description": "Count words in text",
     "parameters": {"type": "object", "properties": {
        "text": {"type": "string"}}, "required": ["text"]}}},
    {"type": "function", "function": {"name": "current_date",
     "description": "Get today's date",
     "parameters": {"type": "object", "properties": {}}}},
]

messages = [
    {"role": "system", "content": "Always use the tools for calculations and word counting. Never answer directly."},
    {"role": "user", "content": "What is today's date? Also add 100 and 23"},
]

for step in range(5):
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b", messages=messages, tools=schema)
    msg = response.choices[0].message
    if not msg.tool_calls:
        print("Final answer:", msg.content)
        break
    messages.append(msg)
    for call in msg.tool_calls:
        args = json.loads(call.function.arguments)
        result = tools[call.function.name](**args)
        print(f"Step {step+1}:", call.function.name, "Result:", result)
        messages.append({"role": "tool", "tool_call_id": call.id,
                         "content": str(result)})
