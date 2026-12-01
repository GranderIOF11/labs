text = input("Введите целые числа через пробел: ")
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
    maximum = numbers[0]
    for n in numbers[1:]:
        if n > maximum:
            maximum = n
    indices = [i for i, value in enumerate(numbers) if value == maximum]
    print(indices)
