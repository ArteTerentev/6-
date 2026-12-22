MIN_POCKET = 0
MAX_POCKET = 36

try:
    pocket = int(input("Введите номер кармана (от 0 до 36): "))

    if not (MIN_POCKET <= pocket <= MAX_POCKET):
        print("ошибка ввода")
    elif pocket == 0:
        print("зеленый")
    elif (1 <= pocket <= 10) or (19 <= pocket <= 28):
        # В этих диапазонах нечётные карманы красные, чётные — чёрные
        if pocket % 2 != 0:
            print("красный")
        else:
            print("черный")
    else:
        # В диапазонах 11-18 и 29-36 нечётные карманы чёрные, чётные — красные
        if pocket % 2 != 0:
            print("черный")
        else:
            print("красный")
except ValueError:
    print("ошибка ввода")
