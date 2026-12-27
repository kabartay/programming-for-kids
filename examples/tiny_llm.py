import random

text = """кот сидит на окне . кот смотрит на птицу . птица сидит на ветке .
кот любит рыбу . птица любит зерно . кот спит на диване ."""

# 1. «Обучение»: для каждого слова запоминаем, какие слова шли после него
words = text.split()
next_words = {}
for current, following in zip(words, words[1:]):
    next_words.setdefault(current, []).append(following)

print("После слова «кот» бывает:", next_words["кот"])

# 2. «Генерация»: много раз подряд выбираем следующее слово
word = "кот"
result = [word]
while word != "." and len(result) < 12:
    word = random.choice(next_words[word])
    result.append(word)

print(" ".join(result))
