num = int(input())
attempts = 0
while num <= 0:
    attempts += 1  
    num = int(input())  
print(num ** 2, attempts)
