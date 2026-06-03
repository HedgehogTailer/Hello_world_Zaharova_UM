N = int(input("Введите количество чисел N: "))

if N <= 0:
    print("Ошибка: N должно быть больше 0")
else:
    max_value = float(input("Введите число 1: "))
    
    i = 2
    while i <= N:
        num = float(input(f"Введите число {i}: "))
        if num > max_value:
            max_value = num
        i = i + 1
    
    print(f"Максимальное число: {max_value}")