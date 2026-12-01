"""Проверки files_lab: чтение матрицы и выборочная сумма (вариант 15).

Запуск: python test_files.py
Все проверки выполняются по порядку; в конце — сводка пройдено/не пройдено.
"""
from pathlib import Path
from tempfile import TemporaryDirectory

try:
    from files_lab import read_matrix, selected_sum
except ModuleNotFoundError:
    raise SystemExit(
        "Не найден модуль files_lab.py. Запускайте тест из папки, "
        "где лежат files_lab.py и остальные файлы работы."
    )


def write(base, name, text):
    path = base / name
    path.write_text(text, encoding="utf-8")
    return path


def run_checks(base):
    """Возвращает список пар (название проверки, результат True/False)."""
    results = []

    def check(name, function):
        try:
            function()
        except AssertionError as error:
            results.append((name, f"ПРОВАЛ: {error}"))
        except Exception as error:  # любая другая ошибка — тоже показываем
            results.append((name, f"ПРОВАЛ (не assert): {type(error).__name__}: {error}"))
        else:
            results.append((name, "ок"))

    # --- Чтение корректных файлов ---
    check("базовая проверка из задания (1 2 / 7 -1)",
          lambda: read_matrix(write(base, "ok.txt", "1 2\n7 -1\n")) == [[7, -1]])

    check("пример из задания (2 3 / 1 -2 3 / 4 0 -6)",
          lambda: read_matrix(write(base, "matrix.txt", "2 3\n1 -2 3\n4 0 -6\n"))
          == [[1, -2, 3], [4, 0, -6]])

    check("размер 1 1 и строка 0 -> [[0]]",
          lambda: read_matrix(write(base, "one.txt", "1 1\n0\n")) == [[0]])

    # --- Ошибки формата: ожидается ValueError ---
    def expect_value_error(text, *, line=None):
        try:
            read_matrix(write(base, "bad.txt", text))
        except ValueError as error:
            if line is not None:
                assert f"строка {line}" in str(error).lower(), \
                    f"в сообщении нет строки {line}: {error}"
        else:
            assert False, "ValueError не возник"

    check("пустой файл -> ValueError",
          lambda: expect_value_error(""))
    check("заголовок 0 3 -> ValueError",
          lambda: expect_value_error("0 3\n"))
    check("1 2 и строка с одним числом -> ValueError, строка 2",
          lambda: expect_value_error("1 2\n1\n", line=2))
    check("1 2 и нечисловая ячейка x -> ValueError, строка 2",
          lambda: expect_value_error("1 2\n1 x\n", line=2))
    check("1 1 и две строки данных -> ValueError",
          lambda: expect_value_error("1 1\n5\n6\n"))
    check("лишняя пустая строка в конце -> ValueError",
          lambda: expect_value_error("1 1\n5\n\n"))

    # --- Отсутствующий файл ---
    def expect_file_not_found():
        try:
            read_matrix(base / "missing.txt")
        except FileNotFoundError:
            pass
        else:
            assert False, "FileNotFoundError не возник"

    check("отсутствующий путь -> FileNotFoundError",
          expect_file_not_found)

    # --- selected_sum, вариант 15: чётная сумма индексов строки и столбца ---
    check("matrix.txt: 1 + 3 + 0 = 4",
          lambda: selected_sum([[1, -2, 3], [4, 0, -6]]) == 4)
    check("пустая матрица -> 0",
          lambda: selected_sum([]) == 0)
    check("матрица 1x1 -> единственный элемент (0,0)",
          lambda: selected_sum([[5]]) == 5)
    check("матрица 2x2 -> диагональ 1 + 4 = 5",
          lambda: selected_sum([[1, 2], [3, 4]]) == 1 + 4)

    return results


with TemporaryDirectory() as directory:
    results = run_checks(Path(directory))

passed = 0
for name, outcome in results:
    mark = "PASS" if outcome == "ок" else "FAIL"
    print(f"[{mark}] {name}")
    if outcome != "ок":
        print(f"       {outcome}")
    else:
        passed += 1

total = len(results)
print(f"\nПройдено {passed} из {total}")
if passed != total:
    raise SystemExit(1)
print("Все проверки пройдены")
