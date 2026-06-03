n = int(input("Введите размер массива: "))

if n <= 0:
    print("Ошибка: размер массива должен быть больше 0")
else:
    sum_elements = 0
    
    for i in range(n):
        element = float(input(f"Введите A[{i+1}]: "))
        sum_elements = sum_elements + element
    
    average = sum_elements / n
    print(f"Среднее арифметическое: {average}")