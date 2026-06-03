ph = float(input("Введите значение pH (от 0 до 14): "))
if ph < 0 or ph > 14:
    print(f"Ошибка: значение pH {ph} находится вне допустимого диапазона (0-14)")
else:
    if ph < 7.0:
        if ph < 3.0:
            print(f"pH = {ph} -- это сильно кислая среда")
        elif ph < 5.0:
            print(f"pH = {ph} -- это умеренно кислая среда")
        else:
            print(f"pH = {ph} -- это слабокислая среда")
    elif ph > 7.0:
        if ph > 11.0:
            print(f"pH = {ph} -- это сильно щелочная среда")
        elif ph > 9.0:
            print(f"pH = {ph} -- это умеренно щелочная среда")
        else:
            print(f"pH = {ph} -- это слабощелочная среда")
    else:
        print(f"pH = {ph} -- это нейтральная среда")