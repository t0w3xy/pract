import os
import random
from datetime import datetime

stats_dir = "game_stats"
stats_file = os.path.join(stats_dir, "statistics.txt")

if not os.path.exists(stats_dir):
    os.makedirs(stats_dir)
while True:
    print("Главное меню")
    print("1. Начать новую игру")
    print("2. Показать статистику")
    print("3. Выйти")
    
    choice = input("Выберите пункт (1-3): ").strip()
    
    if choice == '1':
        while True:
            try:
                size = int(input("Введите размер поля (3-9): "))
                if 3 <= size <= 9:
                    break
                else:
                    print("Неверный размер, попробуйте снова")
            except ValueError:
                print("Неверный ввод, пожалуйста введите число")
        
        board = [['.' for _ in range(size)] for _ in range(size)]
        
        current_player = 'X' if random.choice([True, False]) else 'O'
        moves_count = 0
        
        print(f"Первым ходит: {current_player}")
        
        print("  " + " ".join(str(i+1) for i in range(size)))
        for i in range(size):
            print(f"{i+1} " + " ".join(board[i]))
        print()
        
        game_running = True
        while game_running:
            try:
                move = input(f"Ход {current_player}. Введите строку и столбец (например 1 2): ")
                row, col = map(int, move.split())
                row -= 1
                col -= 1
                
                if 0 <= row < size and 0 <= col < size and board[row][col] == '.':
                    board[row][col] = current_player
                    moves_count += 1
                    
                    print("  " + " ".join(str(i+1) for i in range(size)))
                    for i in range(size):
                        print(f"{i+1} " + " ".join(board[i]))
                    print()
                    
                    winner_found = False
                    for row_check in board:
                        if all(cell == current_player for cell in row_check):
                            print(f"{current_player} побеждает!")
                            winner_found = True
                            break
                    
                    if not winner_found:
                        for col_check in range(size):
                            if all(board[row_check][col_check] == current_player for row_check in range(size)):
                                print(f"{current_player} побеждает!")
                                winner_found = True
                                break
                    
                    if not winner_found:
                        if all(board[i][i] == current_player for i in range(size)):
                            print(f"{current_player} побеждает!")
                            winner_found = True
                    
                    if not winner_found:
                        if all(board[i][size-1-i] == current_player for i in range(size)):
                            print(f"{current_player} побеждает!")
                            winner_found = True
                    
                    if winner_found:
                        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        with open(stats_file, "a", encoding="utf-8") as f:
                            f.write(f"Время игры: {timestamp}")
                            f.write(f"Размер поля: {size}x{size}")
                            f.write(f"Победитель: {current_player}")
                            f.write(f"Всего ходов: {moves_count}")
                        game_running = False
                        continue
                    
                    board_full = True
                    for row_check in board:
                        for cell in row_check:
                            if cell == '.':
                                board_full = False
                                break
                        if not board_full:
                            break
                    
                    if board_full:
                        print("Ничья!")
                        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        with open(stats_file, "a", encoding="utf-8") as f:
                            f.write(f"Время игры: {timestamp}\n")
                            f.write(f"Размер поля: {size}x{size}\n")
                            f.write(f"Победитель: Ничья\n")
                            f.write(f"Всего ходов: {moves_count}\n")
                        game_running = False
                        continue
                    
                    current_player = 'O' if current_player == 'X' else 'X'
                    
                else:
                    print("Неверный ход! Пожалуйста, попробуйте снова.")
                    
            except (ValueError, IndexError):
                print("Неверный ввод! Пожалуйста, введите строку и столбец как два числа (например '1 2')")
    
    elif choice == '2':
        if os.path.exists(stats_file):
            print("Статистика игр")
            with open(stats_file, "r", encoding="utf-8") as f:
                print(f.read())
        else:
            print("Статистика пока недоступна.")
    
    elif choice == '3':
        print("Спасибо за игру! До свидания!")
        break
    
    else:
        print("Неверный выбор! Пожалуйста, введите 1, 2 или 3.")