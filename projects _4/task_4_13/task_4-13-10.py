n = int(input("Введите размер массива: "))

if n <= 0:
    print("Ошибка: размер массива должен быть больше 0")
else:
    sum_odd_index = 0
    
    for i in range(1, n + 1):  # i - это индекс (начинается с 1)
        element = float(input(f"Введите A[{i}]: "))
        if i % 2 != 0:  # нечётный индекс
            sum_odd_index = sum_odd_index + element
    
    print(f"Сумма элементов с нечётными индексами: {sum_odd_index}")