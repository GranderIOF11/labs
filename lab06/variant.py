text = input("Введите целые числа одной строкой: ")
numbers = []
for part in text.split():
    try:
        numbers.append(int(part))
    except ValueError:
        continue 
selected = [x for x in numbers if str(abs(x)).endswith("2")]
print(selected)
print(f"Количество: {len(selected)}")
print(f"Сумма: {sum(selected)}")
print(f"Сортированная копия: {sorted(selected)}")
