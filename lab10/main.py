"""Лабораторная работа: файлы и отчёт (вариант 15)."""
from files_lab import read_matrix, selected_sum
from table import row_sums, column_sums
def read_positive_integer():
    """Повторяет ввод, пока не получено целое число больше нуля."""
    while True:
        text = input("Введите целое число больше нуля: ")
        try:
            value = int(text)
        except ValueError:
            print("Ошибка: это не целое число.")
            continue
        if value <= 0:
            print("Ошибка: число должно быть больше нуля.")
            continue
        return value
def process(matrix_path="matrix.txt", report_path="report.txt"):
    """Читает матрицу и только после успешной проверки всех данных
    пишет отчёт. При ошибке чтения или проверки входа существующий
    отчёт остаётся без изменений. Возвращает True при успехе."""
    try:
        matrix = read_matrix(matrix_path)
    except FileNotFoundError:
        print(f"Ошибка: файл {matrix_path} не найден.")
        return False
    except UnicodeDecodeError:
        print(f"Ошибка: файл {matrix_path} не в кодировке UTF-8.")
        return False
    except ValueError as error:
        print(f"Ошибка формата: {error}")
        return False
    except OSError as error:
        print(f"Ошибка файлового доступа: {error}")
        return False
    print(f"Матрица: {matrix}")
    print(f"Суммы строк: {row_sums(matrix)}")
    print(f"Суммы столбцов: {column_sums(matrix)}")
    lines = [
        "Суммы строк: " + " ".join(str(v) for v in row_sums(matrix)),
        "Суммы столбцов: " + " ".join(str(v) for v in column_sums(matrix)),
        f"Результат варианта: {selected_sum(matrix)}",
    ]
    try:
        with open(report_path, "w", encoding="utf-8") as file:
            file.write("\n".join(lines) + "\n")
    except OSError as error:
        print(f"Ошибка записи отчёта: {error}")
        return False
    print(f"Отчёт записан в {report_path}")
    return True
if __name__ == "__main__":
    read_positive_integer()
    process()
