order_name = input("Название заказа:")
customer_name = input("Имя заказчика:")
item1_name = input("Название первой позиции (например, фонарик):")
item1_count = int(input("Количество первой позиции:"))
item1_price = float(input("Цена единицы первой позиции (руб):"))
item2_name = input("Название второй позиции (например, компас):")
item2_count = int(input("Количество второй позиции:"))
item2_price = float(input("Цена единицы второй позиции (руб):"))
delivery_cost = float(input("Стоимость доставки (руб):"))
paid_amount = float(input("Внесённая сумма (руб):"))
cost1 = item1_count * item1_price
cost2 = item2_count * item2_price
total_goods = cost1 + cost2
total_sum = total_goods + delivery_cost
total_units = item1_count + item2_count
change = paid_amount - total_sum
print("\n" + "=" * 50)
print(f"{order_name} – ЗАКАЗ")
print("=" * 50)
print(f"Заказчик: {customer_name}")
print("-" * 50)
print(f"{item1_name} | {item1_count} | {item1_price:.2f} | {cost1:.2f}")
print(f"{item2_name} | {item2_count} | {item2_price:.2f} | {cost2:.2f}")
print("-" * 50)
print(f"Стоимость товаров без доставки: {total_goods:.2f} руб.")
print(f"Доставка: {delivery_cost:.2f} руб.")
print(f"Общая сумма к оплате: {total_sum:.2f} руб.")
print(f"Общее количество единиц: {total_units}")
print(f"Внесённая сумма: {paid_amount:.2f} руб.")
print(f"Сдача: {change:.2f} руб.")
print("=" * 50)
