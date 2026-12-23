"""Graphical Tic-Tac-Toe (X O) built with Tkinter.

Run:  python src/tic_tac_toe_gui.py

Play against a friend or the computer (easy / medium / hard).
Hard mode uses the minimax AI from tic_tac_toe.py and never loses.
"""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from tic_tac_toe import TicTacToe, computer_move

BG = "#1e1e2e"
CELL_BG = "#313244"
CELL_HOVER = "#45475a"
X_COLOR = "#89b4fa"
O_COLOR = "#f38ba8"
WIN_BG = "#a6e3a1"
TEXT = "#cdd6f4"


class TicTacToeApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Tic-Tac-Toe (X O)")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        self.game = TicTacToe()
        self.score = {"X": 0, "O": 0, "draw": 0}
        self.mode = tk.StringVar(value="computer")      # computer | friend
        self.difficulty = tk.StringVar(value="hard")    # easy | medium | hard
        self.buttons: list[tk.Button] = []

        self._build_ui()
        self._refresh()

    # ---------- UI construction ----------
    def _build_ui(self) -> None:
        tk.Label(self.root, text="Tic-Tac-Toe", font=("Arial", 24, "bold"),
                 bg=BG, fg=TEXT).grid(row=0, column=0, columnspan=3, pady=(14, 2))

        self.status = tk.Label(self.root, text="", font=("Arial", 14),
                               bg=BG, fg=TEXT)
        self.status.grid(row=1, column=0, columnspan=3, pady=2)

        self.score_label = tk.Label(self.root, text="", font=("Arial", 12),
                                    bg=BG, fg=TEXT)
        self.score_label.grid(row=2, column=0, columnspan=3, pady=(0, 10))

        controls = tk.Frame(self.root, bg=BG)
        controls.grid(row=3, column=0, columnspan=3, pady=(0, 10))
        tk.Label(controls, text="Mode:", bg=BG, fg=TEXT).pack(side="left", padx=4)
        ttk.Combobox(controls, textvariable=self.mode, state="readonly", width=10,
                     values=["computer", "friend"]).pack(side="left", padx=4)
        tk.Label(controls, text="Difficulty:", bg=BG, fg=TEXT).pack(side="left", padx=4)
        ttk.Combobox(controls, textvariable=self.difficulty, state="readonly", width=8,
                     values=["easy", "medium", "hard"]).pack(side="left", padx=4)
        self.mode.trace_add("write", lambda *_: self.new_game())
        self.difficulty.trace_add("write", lambda *_: self.new_game())

        board_frame = tk.Frame(self.root, bg=BG)
        board_frame.grid(row=4, column=0, columnspan=3, padx=14)
        for position in range(9):
            button = tk.Button(
                board_frame, text="", font=("Arial", 36, "bold"),
                width=4, height=2, bg=CELL_BG, fg=TEXT,
                activebackground=CELL_HOVER, relief="flat", cursor="hand2",
                command=lambda pos=position: self.on_click(pos),
            )
            button.grid(row=position // 3, column=position % 3, padx=4, pady=4)
            self.buttons.append(button)

        actions = tk.Frame(self.root, bg=BG)
        actions.grid(row=5, column=0, columnspan=3, pady=14)
        tk.Button(actions, text="New game", font=("Arial", 12), bg=CELL_BG, fg=TEXT,
                  activebackground=CELL_HOVER, relief="flat", padx=14, pady=6,
                  command=self.new_game).pack(side="left", padx=6)
        tk.Button(actions, text="Reset score", font=("Arial", 12), bg=CELL_BG, fg=TEXT,
                  activebackground=CELL_HOVER, relief="flat", padx=14, pady=6,
                  command=self.reset_score).pack(side="left", padx=6)

    # ---------- Game flow ----------
    def on_click(self, position: int) -> None:
        if self.game.is_over():
            return
        if self.mode.get() == "computer" and self.game.current_player == "O":
            return  # wait for the computer
        if not self.game.make_move(position):
            return
        self._after_move()
        if (self.mode.get() == "computer" and not self.game.is_over()
                and self.game.current_player == "O"):
            self.status.config(text="Computer is thinking...")
            self.root.after(450, self._computer_turn)

    def _computer_turn(self) -> None:
        if self.game.is_over():
            return
        move = computer_move(self.game, self.difficulty.get())
        self.game.make_move(move)
        self._after_move()

    def _after_move(self) -> None:
        if self.game.is_over():
            winner = self.game.winner()
            self.score[winner if winner else "draw"] += 1
        self._refresh()

    def new_game(self) -> None:
        self.game = TicTacToe()
        self._refresh()

    def reset_score(self) -> None:
        self.score = {"X": 0, "O": 0, "draw": 0}
        self.new_game()

    # ---------- Rendering ----------
    def _refresh(self) -> None:
        winning = self.game.winning_line() or ()
        for position, button in enumerate(self.buttons):
            mark = self.game.board[position]
            button.config(
                text="" if mark == " " else mark,
                fg=X_COLOR if mark == "X" else O_COLOR,
                disabledforeground=X_COLOR if mark == "X" else O_COLOR,
                bg=WIN_BG if position in winning else CELL_BG,
                state="disabled" if self.game.is_over() or mark != " " else "normal",
            )

        winner = self.game.winner()
        if winner:
            self.status.config(text=f"{winner} wins! 🎉")
        elif self.game.is_draw():
            self.status.config(text="It's a draw!")
        elif self.mode.get() == "computer":
            self.status.config(text="Your turn (X)" if self.game.current_player == "X"
                               else "Computer's turn (O)")
        else:
            self.status.config(text=f"Player {self.game.current_player}'s turn")

        self.score_label.config(
            text=f"X: {self.score['X']}    O: {self.score['O']}    Draws: {self.score['draw']}"
        )


def main() -> None:
    root = tk.Tk()
    TicTacToeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
