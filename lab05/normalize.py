line = input()
normalized = ' '.join(line.split())
words = normalized.split() if normalized else []
print(f"Исходная длина: {len(line)}")
print(f"Новая длина: {len(normalized)}")
print(f"Нормализованный текст: {normalized}")
print(f"Количество слов: {len(words)}")
