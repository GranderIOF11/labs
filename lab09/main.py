"""Интерактивная демонстрация table_lab."""
from table import row_sums, column_sums, diagonal_pattern, transform
rows = int(input("Введите количество строк: "))
matrix = []
for i in range(rows):
    while True:
        parts = input(f"Строка {i + 1} (числа через пробел): ").split()
        row = []
        valid = True
        for part in parts:
            try:
                row.append(int(part))
            except ValueError:
                print("Ошибка: нужны целые числа через пробел.")
                valid = False
                break
        if valid:
            if matrix and len(row) != len(matrix[0]):
                print(f"Ошибка: все строки должны быть длины {len(matrix[0])}.")
                continue
            if not row:
                print("Ошибка: строка не может быть пустой.")
                continue
            matrix.append(row)
            break
print(f"Матрица: {matrix}")
print(f"Суммы строк: {row_sums(matrix)}")
print(f"Суммы столбцов: {column_sums(matrix)}")
size = int(input("Введите положительный размер узора: "))
if size < 1:
    print("Размер должен быть не меньше 1.")
else:
    print("Узор:")
    for row in diagonal_pattern(size):
        print(" ".join(str(value) for value in row))
new_matrix = transform(matrix)
print(f"Исходная матрица: {matrix}")
print(f"После преобразования: {new_matrix}")
