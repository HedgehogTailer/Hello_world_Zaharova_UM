N = int(input("Введите N (N >= 0): "))

fact = 1
i = 1

while i <= N:
    fact = fact * i
    i = i + 1

print(f"{N}! = {fact}")