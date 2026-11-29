def main():
    total = int(input("Введите общий объём (неотрицательное целое число): "))
    capacity = int(input("Введите вместимость одной единицы (положительное целое число): "))
    full_units = total // capacity
    remainder = total % capacity
    if total == 0:
        min_units = 0
    else:
        min_units = (total + capacity - 1) // capacity
    print("\n--- Результаты ---")
    print(f"Количество полностью заполненных единиц: {full_units}")
    print(f"Остаток: {remainder}")
    print(f"Минимальное число единиц для размещения всего объёма: {min_units}")
if __name__ == "__main__":
    main()
