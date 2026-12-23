"""Tic-Tac-Toe (X O) with an unbeatable minimax AI.

Play against a friend, or against the computer on easy / medium / hard.
Hard mode uses minimax, so the computer never loses.
"""
from __future__ import annotations

import random

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),             # diagonals
]


class TicTacToe:
    def __init__(self) -> None:
        self.board: list[str] = [" "] * 9
        self.current_player = "X"

    def available_moves(self) -> list[int]:
        return [i for i, cell in enumerate(self.board) if cell == " "]

    def make_move(self, position: int) -> bool:
        """Place the current player's mark. Positions are 0-8."""
        if position not in range(9) or self.board[position] != " ":
            return False
        self.board[position] = self.current_player
        self.current_player = "O" if self.current_player == "X" else "X"
        return True

    def winning_line(self) -> tuple[int, int, int] | None:
        """The three cell indexes that form a win, or None."""
        for a, b, c in WIN_LINES:
            if self.board[a] != " " and self.board[a] == self.board[b] == self.board[c]:
                return (a, b, c)
        return None

    def winner(self) -> str | None:
        line = self.winning_line()
        return self.board[line[0]] if line else None

    def is_draw(self) -> bool:
        return self.winner() is None and not self.available_moves()

    def is_over(self) -> bool:
        return self.winner() is not None or self.is_draw()

    def render(self) -> str:
        rows = []
        for r in range(3):
            cells = []
            for c in range(3):
                i = r * 3 + c
                cells.append(self.board[i] if self.board[i] != " " else str(i + 1))
            rows.append(" | ".join(cells))
        return "\n--+---+--\n".join(rows)


def _minimax(board: list[str], is_maximizing: bool, ai: str, human: str) -> int:
    game = TicTacToe()
    game.board = board[:]
    winner = game.winner()
    if winner == ai:
        return 1
    if winner == human:
        return -1
    if game.is_draw():
        return 0

    if is_maximizing:
        best = -10
        for move in game.available_moves():
            board[move] = ai
            best = max(best, _minimax(board, False, ai, human))
            board[move] = " "
        return best
    best = 10
    for move in game.available_moves():
        board[move] = human
        best = min(best, _minimax(board, True, ai, human))
        board[move] = " "
    return best


def best_move(game: TicTacToe, ai: str = "O") -> int:
    """The optimal move for `ai` according to minimax."""
    human = "X" if ai == "O" else "O"
    best_score, chosen = -10, game.available_moves()[0]
    for move in game.available_moves():
        game.board[move] = ai
        score = _minimax(game.board, False, ai, human)
        game.board[move] = " "
        if score > best_score:
            best_score, chosen = score, move
    return chosen


def computer_move(game: TicTacToe, difficulty: str = "hard", ai: str = "O") -> int:
    moves = game.available_moves()
    if difficulty == "easy":
        return random.choice(moves)
    if difficulty == "medium" and random.random() < 0.5:
        return random.choice(moves)
    return best_move(game, ai)


def play() -> None:
    print("=== Tic-Tac-Toe (X O) ===")
    mode = input("Play vs [c]omputer or [f]riend? ").strip().lower()
    difficulty = "hard"
    if mode != "f":
        difficulty = input("Difficulty: easy / medium / hard [hard]: ").strip().lower() or "hard"
        if difficulty not in {"easy", "medium", "hard"}:
            difficulty = "hard"

    score = {"X": 0, "O": 0, "draw": 0}
    while True:
        game = TicTacToe()
        print("\n" + game.render())
        while not game.is_over():
            if mode != "f" and game.current_player == "O":
                move = computer_move(game, difficulty)
                print(f"Computer (O) plays {move + 1}")
                game.make_move(move)
            else:
                raw = input(f"Player {game.current_player}, choose a cell (1-9): ").strip()
                if not raw.isdigit() or not game.make_move(int(raw) - 1):
                    print("Invalid move, try again.")
                    continue
            print("\n" + game.render())

        winner = game.winner()
        if winner:
            score[winner] += 1
            print(f"\n{winner} wins!")
        else:
            score["draw"] += 1
            print("\nIt's a draw!")
        print(f"Score -> X: {score['X']} | O: {score['O']} | Draws: {score['draw']}")

        if input("Play again? [y/n]: ").strip().lower() != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    play()
