# Create the board
board = [" " for _ in range(9)]

# Function to print the board
def print_board():
    print()
    for i in range(3):
        print(" | ".join(board[i*3:(i+1)*3]))
        if i < 2:
            print("---------")
    print()

# Function to check for a win
def check_winner(player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]              # diagonals
    ]
    for condition in win_conditions:
        if all(board[i] == player for i in condition):
            return True
    return False

# Function to check for a tie
def check_tie():
    return " " not in board

# Main game loop
def play_game():
    current_player = "X"
    print("🎯 Welcome to Tic-Tac-Toe!")
    print_board()

    while True:
        try:
            move = int(input(f"Player {current_player}, choose a position (1-9): ")) - 1
            if board[move] != " ":
                print("That spot is already taken. Try again.")
                continue
        except (ValueError, IndexError):
            print("Invalid input. Choose a number from 1 to 9.")
            continue

        board[move] = current_player
        print_board()

        if check_winner(current_player):
            print(f"🎉 Player {current_player} wins!")
            break
        elif check_tie():
            print("It's a tie!")
            break

        # Switch player
        current_player = "O" if current_player == "X" else "X"

play_game()