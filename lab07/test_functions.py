from functions import average, normalize_text, sum_digits, select_numbers
assert sum_digits(0) == 0
assert sum_digits(507) == 12
assert sum_digits(-507) == 12
assert average([]) is None
assert average([2, 4, 6]) == 4
assert normalize_text("  ПРИВЕТ   Мир  ") == "привет мир"
assert normalize_text("   ") == ""
assert abs(average([1, 2]) - 1.5) < 1e-9
assert select_numbers([-5, 0, 2, 5], 2) == []
assert select_numbers([-5, 0, 4, 6, -4, 4], 3) == [-5, 4, -4, 4]
assert select_numbers([2, 4, -4, 3, -3], 2) == [3, -3]
assert select_numbers([-5, 0, 2, 5], 0) == []
assert select_numbers([], 3) == []
assert select_numbers([-2, 1, 2], 1) == []
original = [-5, 0, 4, 6, -4, 4]
snapshot = original.copy()
select_numbers(original, 3)
assert original == snapshot
print("Все проверки пройдены")
