n = int(input("Введите размер массива: "))

if n <= 0:
    print("Ошибка: размер массива должен быть больше 0")
else:
    sum_even_index = 0
    count_even_index = 0
    
    for i in range(1, n + 1):  # i - это индекс (начинается с 1)
        element = float(input(f"Введите A[{i}]: "))
        if i % 2 == 0:  # чётный индекс
            sum_even_index = sum_even_index + element
            count_even_index = count_even_index + 1
    
    if count_even_index > 0:
        average = sum_even_index / count_even_index
        print(f"Среднее арифметическое элементов с чётными индексами: {average}")
    else:
        print("Нет элементов с чётными индексами")