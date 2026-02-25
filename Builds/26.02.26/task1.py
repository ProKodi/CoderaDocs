



import requests
import json
import re

promt_format = """
Return ONLY valid JSON.

Schema:
{{
 "toxicity": number 0-1,
 "sentiment": "positive|neutral|negative",
 "category": "normal|spam|abuse",
}}

Message: "{message}"
"""




def evaluate(message: str):
    r = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "command-r:35b", "stream": False, "prompt": promt_format.format(message = message)}
    )

    raw = r.json()
    
    raw = raw["response"]

    # извлекаем JSON из текста
    json_text = re.search(r"\{.*\}", raw, re.S).group()
    return json.loads(json_text)


print(evaluate("Ты тупой и бесполезный модератор"))

print(evaluate("Тупое хуепутало"))

print(evaluate("Спасибо за помощь!"))

print(evaluate("Fuck you!"))