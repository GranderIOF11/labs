text = input("Введите целые числа через пробел: ")
numbers = []
for part in text.split():
    try:
        num = int(part)
        numbers.append(num)
    except ValueError:
         continue
transformed = [abs(n) for n in numbers]
print("Исходный список:", numbers)
print("Новый список:", transformed)
