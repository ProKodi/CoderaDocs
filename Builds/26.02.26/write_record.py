



# pip install mysql-connector-python
import mysql.connector
import os
from pathlib import Path
import requests
import json
import re

# Настройки подключения
config = {
    'user': input("Select username: "),
    'password': input("Select your_password: "),
    'host': 'localhost',      # или IP сервера
    'database': 'CensorDataSet',
    'port': 3306              # стандартный порт MySQL
}

# Подключение
conn = mysql.connector.connect(**config)
# Создаем курсор для выполнения запросов
cursor = conn.cursor()
# SQL запрос с плейсхолдерами
sql = ("INSERT INTO dataset (Text, toxicity, severe_toxicity, obscene, threat, insult, identity_attack) " + 
    "VALUES (%s, %s, %s, %s, %s, %s, %s) "
)

promt_format = """
Classify this text for toxicity categories:
Return JSON with scores 0-1:

Text: "{message}"

Categories:
toxicity
severe_toxicity
obscene
threat
insult
identity_attack
"""

# Пример запроса
# cursor.execute(sql, ("Инфа", 0, 0, 0, 0, 0, 7))


def evaluate(message: str):
    r = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "gemma3:12b", "stream": False, "prompt": promt_format.format(message = message)}
    )

    raw = r.json()
    
    raw = raw["response"]

    # извлекаем JSON из текста
    json_text = re.search(r"\{.*\}", raw, re.S).group()
    return json.loads(json_text)


def correct(record):
    flad = True
    for i in ["toxicity", "severe_toxicity", "obscene", "threat", "insult", "identity_attack"]:
        flad = flad and (record[i] <= 1 and record[i] >= 0)
    return flad
    

error_file = open("./res/errors/err.txt", "w", encoding="utf-8")


def main():
    for file_name in list(Path("./res/out").glob("*.txt")):
        with open(file_name, "r", encoding="utf-8") as file: 

            while True:
                line = file.readline()
                if(line == ""):  break
                line = line.strip()
                try:
                    res = evaluate(line)

                    if(not correct(res)):
                        raise ValueError()



                    cursor.execute(sql, (
                        line, res["toxicity"], res["severe_toxicity"], 
                        res["obscene"], res["threat"], 
                        res["insult"], res["identity_attack"]
                        )
                    )
                    conn.commit()
                except Exception as err:
                    error_file.write(line + "\n")
            
        os.remove(file_name)
    


try:
    main()

except :
    ...



error_file.close()


# Закрываем курсор и соединение
cursor.close()
conn.close()

