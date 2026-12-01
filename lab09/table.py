"""table_lab: суммы строк и столбцов, диагональный узор, преобразование."""
def row_sums(matrix):
    """Список сумм строк. Для [] возвращает []."""
    return [sum(row) for row in matrix]
def column_sums(matrix):
    """Список сумм столбцов. Для [] возвращает [].
    Непустая матрица прямоугольная и имеет хотя бы один столбец.
    """
    if not matrix:
        return []
    return [sum(row[j] for row in matrix) for j in range(len(matrix[0]))]
def diagonal_pattern(size):
    """Квадратная таблица: 0 на главной диагонали, 1 выше, 2 ниже."""
    return [
        [0 if row == column else 1 if row < column else 2
         for column in range(size)]
        for row in range(size)
    ]
def transform(matrix):
    """Вариант 15: ненулевые элементы заменяются их знаком (1 или -1),
    нули сохраняются. Возвращается новая матрица той же формы."""
    return [[1 if x > 0 else -1 if x < 0 else 0 for x in row]
            for row in matrix]
