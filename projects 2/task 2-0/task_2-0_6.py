name = "Юлия Захарова"
age = 18
city = "Санк-Петербург"
occupation = "студент"
hobby = "рисование"
with open("output.txt", "w", encoding="utf-8") as file:
    file.write(f"Имя: {name}\n")
    file.write(f"Возраст: {age}\n")
    file.write(f"Город: {city}\n")
    file.write(f"Род занятий: {occupation}\n")
    file.write(f"Хобби: {hobby}\n")
print("Содержимое файла output.txt:")
print("-" * 30)

with open("output.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)

print("-" * 30)
print("Файл успешно создан и проверен!")