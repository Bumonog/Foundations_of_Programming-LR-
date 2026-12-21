'''Подсчёт частоты слов'''

import re

text = input('Введите текст: ')
cleaned_text = re.sub(r'[^a-zA-Zа-яА-ЯёЁ]', ' ', text).lower().split()

word_freq = {}
for word in cleaned_text:
    word_freq[word] = word_freq.get(word, 0) + 1

most_common = max(word_freq, key=lambda k: word_freq[k])

print(f"Словарь частот: {word_freq}")
print(f"Самое частое слово: {most_common} ({word_freq[most_common]}) раз")