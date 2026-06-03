n = int(input("Введите размер массива: "))

if n <= 0:
    print("Ошибка: размер массива должен быть больше 0")
else:
    sum_odd = 0
    
    for i in range(n):
        element = int(input(f"Введите A[{i+1}]: "))
        if element % 2 != 0:  # нечётное число
            sum_odd = sum_odd + element
    
    print(f"Сумма нечётных элементов: {sum_odd}")