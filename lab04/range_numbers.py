a = int(input("a ="))
b = int(input("b ="))
if a < b:
 for num in range(a, b + 1):
  print(num)
elif a > b:
 for num in range(a, b - 1, -1):
  print(num)
else:
 print(a)
