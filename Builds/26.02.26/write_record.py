



# pip install mysql-connector-python
import mysql.connector

# Настройки подключения
config = {
    'user': 'your_username',
    'password': 'your_password',
    'host': 'localhost',      # или IP сервера
    'database': 'your_dbname',
    'port': 3306              # стандартный порт MySQL
}

# Подключение
conn = mysql.connector.connect(**config)

# Создаем курсор для выполнения запросов
cursor = conn.cursor()

# Пример запроса
cursor.execute("SELECT * FROM your_table LIMIT 5")

# Получение результатов
for row in cursor.fetchall():
    print(row)

# Закрываем курсор и соединение
cursor.close()
conn.close()