from datetime import date

def calculator(a, b):
    return a + b

def word_count(text):
    return len(text.split())

def current_date():
    return str(date.today())

tools = {"calculator": calculator, "word_count": word_count,
         "current_date": current_date}
