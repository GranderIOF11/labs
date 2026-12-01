text = input()
cleaned = text.replace(" ", "").lower()
if not cleaned:
    print("Нет текста")
else:
    if cleaned == cleaned[::-1]:
        print("Палиндром")
    else:
        print("Не палиндром")
