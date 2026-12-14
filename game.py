"""Tic-Tac-Toe game logic and terminal interface."""

from typing import List, Optional, Tuple

Board = List[str]
WINNING_LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
)


def create_board() -> Board:
    """Return a fresh, empty board."""
    return [" "] * 9


def get_winner(board: Board) -> Optional[str]:
    """Return 'X' or 'O' if there is a winner; otherwise None."""
    for a, b, c in WINNING_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_draw(board: Board) -> bool:
    """Return True when the board is full and nobody has won."""
    return get_winner(board) is None and " " not in board


def make_move(board: Board, position: int, player: str) -> bool:
    """Place a player's mark at a zero-based position. Return whether it worked."""
    if player not in ("X", "O") or not 0 <= position < 9 or board[position] != " ":
        return False
    board[position] = player
    return True


def available_moves(board: Board) -> List[int]:
    return [i for i, cell in enumerate(board) if cell == " "]


def best_computer_move(board: Board, computer: str = "O") -> int:
    """Choose an optimal move using minimax. The computer never loses."""
    if computer not in ("X", "O"):
        raise ValueError("computer must be 'X' or 'O'")
    if not available_moves(board):
        raise ValueError("No moves are available")

    human = "O" if computer == "X" else "X"

    def minimax(turn: str) -> Tuple[int, Optional[int]]:
        winner = get_winner(board)
        if winner == computer:
            return 1, None
        if winner == human:
            return -1, None
        if is_draw(board):
            return 0, None

        scored_moves = []
        for move in available_moves(board):
            board[move] = turn
            score, _ = minimax(human if turn == computer else computer)
            board[move] = " "
            scored_moves.append((score, move))

        if turn == computer:
            return max(scored_moves, key=lambda item: item[0])
        return min(scored_moves, key=lambda item: item[0])

    _, move = minimax(computer)
    assert move is not None
    return move


def display_board(board: Board) -> None:
    """Print the board with position numbers in empty squares."""
    cells = [str(i + 1) if value == " " else value for i, value in enumerate(board)]
    print()
    for row in range(3):
        start = row * 3
        print(f" {cells[start]} | {cells[start + 1]} | {cells[start + 2]} ")
        if row < 2:
            print("---+---+---")
    print()


def _get_position(board: Board, player: str) -> int:
    while True:
        choice = input(f"Player {player}, choose a square (1-9): ").strip()
        if not choice.isdigit() or not 1 <= int(choice) <= 9:
            print("Please enter a number from 1 to 9.")
            continue
        position = int(choice) - 1
        if board[position] != " ":
            print("That square is already taken. Try again.")
            continue
        return position


def play() -> None:
    """Run the interactive terminal game."""
    print("=" * 31)
    print("          TIC-TAC-TOE")
    print("=" * 31)

    while True:
        mode = input("Choose mode: (1) Two players  (2) Play vs computer: ").strip()
        if mode in ("1", "2"):
            break
        print("Please choose 1 or 2.")

    board = create_board()
    current = "X"
    computer = mode == "2"

    while True:
        display_board(board)
        if computer and current == "O":
            position = best_computer_move(board, "O")
            print(f"Computer chooses square {position + 1}.")
            make_move(board, position, "O")
        else:
            make_move(board, _get_position(board, current), current)

        winner = get_winner(board)
        if winner:
            display_board(board)
            print("You win!" if computer and winner == "X" else
                  "Computer wins!" if computer else f"Player {winner} wins!")
            break
        if is_draw(board):
            display_board(board)
            print("It's a draw!")
            break
        current = "O" if current == "X" else "X"

    again = input("Play again? (y/n): ").strip().lower()
    if again == "y":
        print()
        play()
    else:
        print("Thanks for playing!")


if __name__ == "__main__":
    play()
