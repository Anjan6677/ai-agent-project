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

question = "How many words are in: Anjan is learning AI agents every day"
response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": question}],
    tools=schema,
)
msg = response.choices[0].message
if msg.tool_calls:
    call = msg.tool_calls[0]
    args = json.loads(call.function.arguments)
    result = tools[call.function.name](**args)
    print("AI chose:", call.function.name, args)
    print("Result:", result)
else:
    print(msg.content)
