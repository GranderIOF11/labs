n = int(input("n ="))
count = 0
total = 0
for _ in range(n):
    x = int(input())
    if abs(x) % 10 == 2:
        count += 1
        total += x
print(count, total)
