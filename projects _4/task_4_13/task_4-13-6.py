N = int(input("Введите N (N >= 0): "))

S = 0
i = 1

while i <= N:
    S = S + i * i
    i = i + 1

print(f"Сумма квадратов от 1² до {N}² = {S}")