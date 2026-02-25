


# pip uninstall torch torchvision torchaudio -y
# pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
# bash: nvidia-smi
import torch
from detoxify import Detoxify




def test_mashine():
    print(torch.cuda.is_available())
    print(torch.version.cuda)
    print(torch.cuda.get_device_name(0))
    '''
        True
        12.1
        NVIDIA GeForce RTX 4060 Laptop GPU
    '''


model = Detoxify('multilingual', device = "cuda")



print( model.predict("Пошел нахуй") )

print( model.predict("Привет") )

print( model.predict("Привет тупое уёбище") )

print( model.predict("Как сосать хуй?") )




def correct(comment: str, threshold=0.1):
    '''
    words = comment.split()  # простой сплит по пробелам
    clean_words = []

    for word in words:
        # анализируем слово отдельно
        scores = model.predict(word)

        if (scores["toxicity"] >= threshold) or (scores["insult"] >= threshold) or (scores["threat"] >= threshold):
            word = "*" * len(word)
        
        clean_words.append(word)

    return " ".join(clean_words)
    '''
    import re
    words = re.findall(r"\w+|[^\w\s]", comment, re.UNICODE)

    # batch prediction
    scores = model.predict(words)  # возвращает словарь с листами
    clean_words = []
    for i, word in enumerate(words):
        toxic = scores["toxicity"][i]
        severe_toxicity = scores["severe_toxicity"][i] * 2
        obscene = scores["obscene"][i]
        threat = scores["threat"][i]
        insult = scores["insult"][i]
        identity_attack = scores["identity_attack"][i]
        

        if ((toxic >= threshold) or 
            (severe_toxicity >= threshold) or 
            (obscene >= threshold) or 
            (insult >= threshold) or 
            (threat >= threshold) or 
            (identity_attack >= threshold)
        ):
            word = "*" * len(word)

        clean_words.append(word)

    return "".join([w+" " if re.match(r"\w", w) else w for w in clean_words]).strip()




print( correct("Пошел нахуй") )
print( correct("Привет") )
print( correct("Привет тупое уёбище") )
print( correct("Сдохни тварь") )
print( correct("Как сосать хуй ?") )
print( correct("Пидоры тупые пидорасы") )
print( correct("Привет, я не умею программировать потому что я дурак") )
print( correct("Побрей очко") )
print( correct("Говно, кишки, распидорасило. Мы все умрем") )



'''
2. Значение каждого поля:

1) toxicity - Насколько сообщение в целом токсичное / агрессивное.
| Текст             | Значение |
| ----------------- | -------- |
| "Спасибо"         | ~0.01    |
| "Ты идиот"        | ~0.9     |
| "Я тебя ненавижу" | ~0.8     |


2) severe_toxicity - Очень сильная токсичность.

"Сдохни тварь"
→ severe_toxicity ≈ 0.7–0.9
Обычно почти всегда: severe_toxicity < toxicity

3) obscene - Нецензурная лексика.

4) threat - Угрозы.
Срабатывает на:
    "убью"
    "сломаю"
    "найду тебя"

5) insult - Оскорбления личности.

6) identity_attack - Атака на группу людей.

Детектирует:
    расизм
    сексизм
    hate speech

'''