from functions import sum_digits, average, normalize_text
number = int(input("Введите целое число: "))
print(f"Сумма цифр модуля: {sum_digits(number)}")
parts = input("Введите числа через пробел: ")
numbers = []
for part in parts.split():
    try:
        numbers.append(int(part))
    except ValueError:
        continue
result = average(numbers)
if result is None:
    print("Нет данных")
else:
    print(f"Среднее: {result:.2f}")
text = input("Введите текст: ")
print(f"Нормализованный текст: {normalize_text(text)}")
