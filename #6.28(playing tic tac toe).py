#6.28 from PYTHON FOR EVERYONE
def draw_board(board):
    print("\n   1   2   3")
    for row_idx, row in enumerate(board, start=1):
        print(f"{row_idx}  " + " | ".join(row))
        if row_idx < 3:
            print("  ---+---+---")
    print()


def check_winner(board, player):
    # Check rows
    for row in board:
        if all(cell == player for cell in row):
            return True

    # Check columns
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True

    # Check main diagonal and anti-diagonal
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True

    return False


def is_board_full(board):
    return all(cell != " " for row in board for cell in row)


def play_tic_tac_toe():
    board = [[" " for _ in range(3)] for _ in range(3)]
    current_player = "O"  # First player uses circle ('O'), second uses cross ('X')[span_1](start_span)[span_1](end_span)

    while True:
        draw_board(board)
        player_label = "Player 1 (O)" if current_player == "O" else "Player 2 (X)"
        print(f"{player_label}'s turn.")

        try:
            row = int(input("Enter row (1-3): ")) - 1
            col = int(input("Enter column (1-3): ")) - 1
        except ValueError:
            print("Invalid input. Please enter numbers between 1 and 3.")
            continue

        if not (0 <= row < 3 and 0 <= col < 3):
            print("Coordinates out of range. Please choose row and column from 1 to 3.")
            continue

        if board[row][col] != " ":
            print("That spot is already taken. Try another one.")
            continue

        # Place the mark
        board[row][col] = current_player

        # Check for a winner
        if check_winner(board, current_player):
            draw_board(board)
            print(f"Congratulations! {player_label} wins!")
            break

        # Check for a tie
        if is_board_full(board):
            draw_board(board)
            print("It's a tie! The board is full.")
            break

        # Switch players after a successful move[span_2](start_span)[span_2](end_span)
        current_player = "X" if current_player == "O" else "O"


if __name__ == "__main__":
    play_tic_tac_toe()