N = int(input("Введите N (N >= 0): "))

S = 0
i = 1

while i <= N:
    S = S + i
    i = i + 1

print(f"Сумма чисел от 1 до {N} = {S}")