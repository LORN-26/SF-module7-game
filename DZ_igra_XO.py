# Создание игрового поля
table = [[' ' for _ in range(3)] for _ in range(3)]

def table_print(table):
    """Функция для визуализации игрового поля"""
    print("\n    0   1   2")
    for i in range(3):
        row = f"{i} | {table[i][0]} | {table[i][1]} | {table[i][2]} |"
        print(row)

def valid_step(table, row, column):
    """Функция проверяет корректность хода."""
    if not (0 <= row <= 2) or not (0 <= column <= 2):
        print("Строки и столбцы должны иметь значения от 0 до 2.")
        return False
    if table[row][column] != ' ':
        print("Клетка уже занята")
        return False
    return True

def check_winner(table, player):
    """Функция проверяет, победил ли игрок."""
    for i in range(3):
        if table[i][0] == table[i][1] == table[i][2] == player:
            return True
    for j in range(3):
        if table[0][j] == table[1][j] == table[2][j] == player:
            return True
    if table[0][0] == table[1][1] == table[2][2] == player:
        return True
    if table[0][2] == table[1][1] == table[2][0] == player:
        return True
    return False


def has_empty_cells(table):
    """Функция проверяет, есть ли на поле пустые клетки. Возвращает True, если есть пустые клетки."""
    for i in range(3):
        for j in range(3):
            if table[i][j] == ' ':
                return True
    return False


def status_game(table, player):
    """Функция определяет статус игры и возвращает "победа" или "ничья" или "продолжать"."""
    if check_winner(table, player):
        return "победа"
    if not has_empty_cells(table):
        return "ничья"
    return "продолжать"


def start_game():
    print("Начинаем игру Крестики‑нолики")
    table_print(table)
    player = 'X'
    while True:
        print(f"Ход игрока {player}")
        try:
            row = int(input(f"Игрок {player}, введите номер строки (0–2): "))
            column = int(input(f"Игрок {player}, введите номер столбца (0–2): "))

            if valid_step(table, row, column):
                table[row][column] = player
                table_print(table)
                status = status_game(table, player)

                if status == 'победа':
                    table_print(table)
                    print(f"Игрок {player} победил! Поздравляем!")
                    break
                elif status == 'ничья':
                    table_print(table)
                    print("Ничья! Поле полностью заполнено.")
                    break
                else:
                    print("Ход сделан. Переход хода.")
                    player = 'O' if player == 'X' else 'X'

        except ValueError:
            print("Ошибка ввода. Введите значение 0, 1 или 2.")

start_game()