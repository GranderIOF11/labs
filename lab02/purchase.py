price = int(input("Введите цену одной тетради (в рублях):"))
count = int(input("Введите количество тетрадей:"))
paid = int(input("Введите переданную сумму:"))
if price < 0 or count < 0:
 print("Ошибка: цена и количество должны быть неотрицательными.")
elif paid < price * count:
 print("Ошибка: переданной суммы недостаточно для покупки.")
else:
 total_cost = price * count
 change = paid - total_cost
 print(f"стоимость {total_cost}, сдача {change}")
