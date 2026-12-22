MIN_COORD = 1
MAX_COORD = 8

try:
    col1 = int(input("Введите столбец первой клетки (1-8): "))
    row1 = int(input("Введите строку первой клетки (1-8): "))
    col2 = int(input("Введите столбец второй клетки (1-8): "))
    row2 = int(input("Введите строку второй клетки (1-8): "))

    if (
        MIN_COORD <= col1 <= MAX_COORD and MIN_COORD <= row1 <= MAX_COORD
        and MIN_COORD <= col2 <= MAX_COORD and MIN_COORD <= row2 <= MAX_COORD
    ):
        is_same_cell = (col1 == col2 and row1 == row2)
        # Ферзь объединяет ходы ладьи (одна линия) и слона (одна диагональ)
        is_rook_move = (col1 == col2 or row1 == row2)
        is_bishop_move = (abs(col1 - col2) == abs(row1 - row2))

        if not is_same_cell and (is_rook_move or is_bishop_move):
            print("YES")
        else:
            print("NO")
    else:
        print("Ошибка: координаты должны быть от 1 до 8.")
except ValueError:
    print("Ошибка: введите целые числа.")
