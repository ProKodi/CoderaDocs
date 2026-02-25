



'''
__label__NORMAL - нейтральные комментарии пользователей

__label__INSULT - комментарии, унижающие человека

__label__THREAT - комментарии, содержащие явное намерение причинить вред другому человеку.

__label__OBSCENITY - комментарии, содержащие описание или угрозу сексуального насилия.
'''

tset = '''
__label__NORMAL кто заседать будет ..????
__label__NORMAL,__label__INSULT кто заседать будет ..????
__label__NORMAL,__label__INSULT,__label__THREAT кто заседать будет ..????
__label__NORMAL,__label__INSULT,__label__THREAT,__label__OBSCENITY кто заседать будет ..????

__label__INSULT у нас тоже дождь
__label__INSULT,__label__NORMAL у нас тоже дождь
__label__INSULT,__label__NORMAL,__label__THREAT у нас тоже дождь
__label__INSULT,__label__NORMAL,__label__THREAT,__label__OBSCENITY у нас тоже дождь


__label__THREAT у нас тоже дождь
__label__THREAT,__label__NORMAL у нас тоже дождь
__label__THREAT,__label__NORMAL,__label__INSULT у нас тоже дождь
__label__THREAT,__label__NORMAL,__label__INSULT,__label__OBSCENITY у нас тоже дождь


__label__OBSCENITY у нас тоже дождь
__label__OBSCENITY,__label__NORMAL у нас тоже дождь
__label__OBSCENITY,__label__NORMAL,__label__INSULT у нас тоже дождь
__label__OBSCENITY,__label__NORMAL,__label__INSULT,__label__THREAT у нас тоже дождь

'''

'''
__label__NORMAL|__label__INSULT|__label__THREAT|__label__OBSCENITY

__label__NORMAL?( |,)


__label__NORMAL?( |,)|__label__INSULT?( |,)|__label__THREAT?( |,)|__label__OBSCENITY?( |,)

((__label__NORMAL?( |,))|(__label__INSULT?( |,))|(__label__THREAT?( |,))|(__label__OBSCENITY?( |,)))



[(?:__label__NORMAL)(?:__label__INSULT)] .*

'''

import re

def clear_string(string:str):
    # Создаем регулярку
    pattern = r"__label__NORMAL?( |,)|__label__INSULT?( |,)|__label__THREAT?( |,)|__label__OBSCENITY?( |,)"; 

    return re.sub(pattern, "", string)


file = open("./res/in/dataset.txt", "r", encoding="utf-8", errors="ignore");



def write_in_file(file_to_write):
    for i in range(1000):
        line = file.readline()
    
        if(line == ""): 
            raise ValueError("Записи закончились")

        res = clear_string(line.strip()).strip()
        file_to_write.write(res + "\n") # Запись информации в файл
    
    
    
index_file = 0
while True:
    try:
        # Открытие файла и перемещение его в переменную file
        with open(f"./res/out/dataset_{index_file}.txt", "w", encoding="utf-8") as file_to_write: 
            write_in_file(file_to_write)

        index_file += 1;
    
    except Exception as err:
        break;
        


file.close();


# `re.sub(pattern, repl, string, count=0, flags=0)`  | **Заменяет все совпадения** на `repl`. 

print(clear_string(tset))

