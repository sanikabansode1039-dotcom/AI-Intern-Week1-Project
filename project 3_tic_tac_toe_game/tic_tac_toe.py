import math

HUMAN = "X"
COMPUTER = "O"
EMPTY = " "

board = [EMPTY] * 9


def display_board():
    print()
    for row in range(3):
        start = row * 3
        cells = board[start:start + 3]
        print(" " + " | ".join(
            str(start + i + 1) if cell == EMPTY else cell
            for i, cell in enumerate(cells)
        ))
        if row < 2:
            print("---+---+---")
    print()


def check_winner(state):
    winning_lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in winning_lines:
        if state[a] == state[b] == state[c] != EMPTY:
            return state[a]

    if EMPTY not in state:
        return "Draw"

    return None


def minimax(state, is_maximizing):
    result = check_winner(state)

    if result == COMPUTER:
        return 1
    if result == HUMAN:
        return -1
    if result == "Draw":
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if state[i] == EMPTY:
                state[i] = COMPUTER
                score = minimax(state, False)
                state[i] = EMPTY
                best_score = max(best_score, score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if state[i] == EMPTY:
                state[i] = HUMAN
                score = minimax(state, True)
                state[i] = EMPTY
                best_score = min(best_score, score)

        return best_score


def computer_move():
    best_score = -math.inf
    best_move = None

    for i in range(9):
        if board[i] == EMPTY:
            board[i] = COMPUTER
            score = minimax(board, False)
            board[i] = EMPTY

            if score > best_score:
                best_score = score
                best_move = i

    if best_move is not None:
        board[best_move] = COMPUTER
        print("Computer selected position:", best_move + 1)


def play_game():
    print("=" * 35)
    print("       AI TIC-TAC-TOE GAME")
    print("=" * 35)
    print("You are X. The computer is O.")
    print("Choose a position from 1 to 9.")

    while True:
        display_board()

        try:
            move = int(input("Enter your position (1-9): ")) - 1
        except ValueError:
            print("Please enter a valid number.")
            continue

        if move < 0 or move > 8 or board[move] != EMPTY:
            print("Invalid or occupied position. Try again.")
            continue

        board[move] = HUMAN

        result = check_winner(board)
        if result:
            break

        computer_move()

        result = check_winner(board)
        if result:
            break

    display_board()

    if result == HUMAN:
        print("Congratulations! You won!")
    elif result == COMPUTER:
        print("Computer wins!")
    else:
        print("The game is a draw!")

    print("Game over.")


if __name__ == "__main__":
    play_game()