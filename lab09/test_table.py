"""Проверки table_lab."""
from table import row_sums, column_sums, diagonal_pattern, transform
matrix = [[1, 2, 3], [4, 5, 6]]
assert row_sums(matrix) == [6, 15]
assert column_sums(matrix) == [5, 7, 9]
assert row_sums([[7]]) == [7]
assert column_sums([[7]]) == [7]
assert diagonal_pattern(1) == [[0]]
assert row_sums([[1], [-1], [0]]) == [1, -1, 0]
assert column_sums([[1], [-1], [0]]) == [0]
assert row_sums([]) == []
assert column_sums([]) == []
assert transform([]) == []
assert diagonal_pattern(3) == [[0, 1, 1],
                               [2, 0, 1],
                               [2, 2, 0]]
control = [[-2, 0, 3], [4, -5, 6]]
assert transform(control) == [[-1, 0, 1], [1, -1, 1]]
assert transform([[0, 0], [0, 0]]) == [[0, 0], [0, 0]]          
assert transform([[10, -10], [1, -1]]) == [[1, -1], [1, -1]]    
assert transform([[-7]]) == [[-1]]                              
snapshot = [row.copy() for row in control]
result = transform(control)
result[0][0] = 999  
assert control == snapshot
assert row_sums(control) == [1, 5]
assert column_sums(control) == [2, -5, 9]
assert control == snapshot
print("Все проверки пройдены")
