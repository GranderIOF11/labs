text = input("Введите строку: ")
words = []
for token in text.split():
    word = token.strip(".,!?;:").lower()
    if word:  
        words.append(word)
matches = []
for word in words:
    if word[0] in "аеёиоуыэюя": 
        matches.append(word)
if matches:
    for w in matches:
     print(w)
    print(f"Количество: {len(matches)}")
else:
     print("Нет совпадений")
     print("Количество: 0")
