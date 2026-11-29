value = int(input())
if not (0 <= value <= 100):
    print("Ошибка диапазона")
else:
    if 0 <= value <= 44:
        print("Есть место")
    elif 45 <= value <= 94:
        print("Архив растёт")
    else:
        print("Почти заполнен")
