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
]

messages = [{"role": "system", "content": "Always use the tools for calculations and word counting. Never answer directly."}, {"role": "user", "content": "What is 250 + 175?"}]
response = client.chat.completions.create(
    model="openai/gpt-oss-120b", messages=messages, tools=schema)
msg = response.choices[0].message

if msg.tool_calls:
    call = msg.tool_calls[0]
    args = json.loads(call.function.arguments)
    result = tools[call.function.name](**args)
    print("Tool:", call.function.name, "Result:", result)
    messages.append(msg)
    messages.append({"role": "tool", "tool_call_id": call.id,
                     "content": str(result)})
    final = client.chat.completions.create(
        model="openai/gpt-oss-120b", messages=messages)
    print("Final answer:", final.choices[0].message.content)
