# AI Agent Project

An AI agent built with Python and Groq (openai/gpt-oss-120b).
The LLM decides which tool to use, runs it, observes the result,
and writes the final answer. It can do multi-step tasks.

## Tools
- calculator: adds two numbers
- word_count: counts words in text
- current_date: returns today's date

## Run
1. pip install -r requirements.txt
2. Create a .env file with GROQ_API_KEY=your_key
3. python agent_multi.py
