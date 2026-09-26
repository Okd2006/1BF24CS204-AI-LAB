import random

board = [" "] * 9
player = "X"
bot = "O"

def print_board():
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()

def check_winner(b):
    win_patterns = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    for a, b1, c in win_patterns:
        if b[a] != " " and b[a] == b[b1] == b[c]:
            return b[a]
    return None

def available_moves(b):
    return [i for i, x in enumerate(b) if x == " "]

def bot_move(b):
    # Try to win
    for i in available_moves(b):
        temp = b[:]
        temp[i] = "O"
        if check_winner(temp) == "O":
            return i

    # Block player
    for i in available_moves(b):
        temp = b[:]
        temp[i] = "X"
        if check_winner(temp) == "X":
            return i

    # Take center if free
    if b[4] == " ":
        return 4

    # Take a corner
    corners = [0, 2, 6, 8]
    for i in corners:
        if b[i] == " ":
            return i

    # Otherwise choose a random empty spot
    return random.choice(available_moves(b))

def play():
    global board
    board = [" "] * 9
    print("Tic-Tac-Toe: Human vs Bot")
    print("You are X. The bot is O.")
    print_board()

    while True:
        # Human move
        move = input("Enter your move (0-8): ")
        if not move.isdigit():
            print("Please enter a number from 0 to 8.")
            continue

        move = int(move)
        if move < 0 or move > 8 or board[move] != " ":
            print("Invalid move. Try again.")
            continue

        board[move] = "X"
        print_board()

        winner = check_winner(board)
        if winner == "X":
            print("You win!")
            break
        if " " not in board:
            print("It's a draw!")
            break

        # Bot move
        bot_choice = bot_move(board)
        board[bot_choice] = "O"
        print("Bot plays at position:", bot_choice)
        print_board()

        winner = check_winner(board)
        if winner == "O":
            print("Bot wins!")
            break
        if " " not in board:
            print("It's a draw!")
            break

    again = input("Play again? (y/n): ").lower()
    if again == "y":
        play()
    else:
        print("Thanks for playing!")

play()