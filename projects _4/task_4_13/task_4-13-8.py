n = int(input("Введите размер массива: "))

if n <= 0:
    print("Ошибка: размер массива должен быть больше 0")
else:
    count_positive = 0
    
    for i in range(n):
        element = float(input(f"Введите A[{i+1}]: "))
        if element > 0:
            count_positive = count_positive + 1
    
    print(f"Количество положительных чисел: {count_positive}")