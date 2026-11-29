a = int(input().strip())
b = int(input().strip())
c = int(input().strip())
if a <= b and a <= c:
    minimum = a
elif b <= a and b <= c:
    minimum = b
else:
    minimum = c
print(minimum)
