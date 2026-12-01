"""files_lab: чтение матрицы из файла и выборочная сумма (вариант 15)."""
def read_matrix(path):
    """Читает матрицу из текстового файла в кодировке UTF-8.

    Формат файла:
      первая строка — два положительных целых числа: количество строк
      и количество столбцов;
      далее ровно указанное количество строк, в каждой ровно указанное
      количество целых чисел.
    Лишние и пустые строки считаются ошибкой. Один обычный перевод строки
    после последней строки данных допустим.
    При ошибке формата выбрасывается ValueError с пояснением
    и номером строки файла, если он применим (нумерация с 1).
    Отсутствующий файл даёт FileNotFoundError.
    """
    with open(path, encoding="utf-8") as file:
        text = file.read()
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()  
        if lines and lines[-1] == "":
            raise ValueError("Лишние пустые строки в конце файла")
    if not lines:
        raise ValueError("Файл пуст")
    header = lines[0].split()
    if len(header) != 2:
        raise ValueError("Заголовок: должно быть два числа, строка 1")
    try:
        rows, cols = int(header[0]), int(header[1])
    except ValueError:
        raise ValueError(
            "Заголовок: должны быть целые числа, строка 1") from None
    if rows < 1 or cols < 1:
        raise ValueError(
            "Заголовок: размеры должны быть больше нуля, строка 1")
    if len(lines) != rows + 1:
        raise ValueError(
            f"Ожидалось {rows} строк данных, найдено {len(lines) - 1}")
    matrix = []
    for index, line in enumerate(lines[1:], start=2):
        cells = line.split()
        if len(cells) != cols:
            raise ValueError(
                f"Строка {index}: ожидается {cols} чисел, "
                f"найдено {len(cells)}")
        row = []
        for cell in cells:
            try:
                row.append(int(cell))
            except ValueError:
                raise ValueError(
                    f"Строка {index}: нецелое значение «{cell}»") from None
        matrix.append(row)
    return matrix
def selected_sum(matrix):
    """Вариант 15: сумма элементов с чётной суммой индексов строки и столбца.
    Индексы начинаются с нуля; при отсутствии подходящих элементов
    результат 0.
    """
    total = 0
    for i, row in enumerate(matrix):
        for j, value in enumerate(row):
            if (i + j) % 2 == 0:
                total += value
    return total
