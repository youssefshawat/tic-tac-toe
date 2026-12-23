import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from tic_tac_toe import TicTacToe, best_move


def board_with(marks):
    game = TicTacToe()
    for position, mark in marks.items():
        game.board[position] = mark
    return game


class TestTicTacToe(unittest.TestCase):
    def test_row_winner(self):
        self.assertEqual(board_with({0: "X", 1: "X", 2: "X"}).winner(), "X")

    def test_diagonal_winner(self):
        self.assertEqual(board_with({0: "O", 4: "O", 8: "O"}).winner(), "O")

    def test_winning_line(self):
        game = board_with({2: "X", 4: "X", 6: "X"})
        self.assertEqual(game.winning_line(), (2, 4, 6))
        self.assertIsNone(TicTacToe().winning_line())

    def test_draw(self):
        game = board_with({0: "X", 1: "O", 2: "X", 3: "X", 4: "O",
                           5: "O", 6: "O", 7: "X", 8: "X"})
        self.assertTrue(game.is_draw())

    def test_invalid_move_rejected(self):
        game = TicTacToe()
        self.assertTrue(game.make_move(0))
        self.assertFalse(game.make_move(0))
        self.assertFalse(game.make_move(99))

    def test_ai_takes_winning_move(self):
        game = board_with({0: "O", 1: "O", 3: "X", 4: "X"})
        self.assertEqual(best_move(game, "O"), 2)

    def test_ai_blocks_human(self):
        game = board_with({0: "X", 1: "X", 4: "O"})
        self.assertEqual(best_move(game, "O"), 2)


if __name__ == "__main__":
    unittest.main()
