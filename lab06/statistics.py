text = input("Введите целые числа одной строкой: ")
numbers = []
for part in text.split():
    try:
        num = int(part)
        numbers.append(num)
    except ValueError:
        continue
if not numbers:
    print("Нет данных")
else:
    count = len(numbers)
    total = sum(numbers)
    minimum = numbers[0]
    maximum = numbers[0]
    for n in numbers[1:]:
        if n < minimum:
            minimum = n
        if n > maximum:
            maximum = n
    average = total / count
    print(f"Количество: {count}")
    print(f"Сумма: {total}")
    print(f"Минимум: {minimum}")
    print(f"Максимум: {maximum}")
    print(f"Среднее: {average:.2f}")
