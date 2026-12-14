import unittest

from game import (
    available_moves,
    best_computer_move,
    create_board,
    get_winner,
    is_draw,
    make_move,
)


class TestTicTacToe(unittest.TestCase):
    def test_new_board_is_empty(self):
        self.assertEqual(create_board(), [" "] * 9)

    def test_valid_and_invalid_moves(self):
        board = create_board()
        self.assertTrue(make_move(board, 0, "X"))
        self.assertFalse(make_move(board, 0, "O"))
        self.assertFalse(make_move(board, 9, "X"))
        self.assertFalse(make_move(board, 1, "Z"))

    def test_detects_winner(self):
        board = ["X", "X", "X", " ", "O", " ", " ", "O", " "]
        self.assertEqual(get_winner(board), "X")

    def test_detects_draw(self):
        board = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
        self.assertTrue(is_draw(board))
        self.assertIsNone(get_winner(board))

    def test_available_moves(self):
        board = ["X", " ", "O", " ", " ", " ", " ", " ", " "]
        self.assertEqual(available_moves(board), [1, 3, 4, 5, 6, 7, 8])

    def test_computer_takes_winning_move(self):
        board = ["O", "O", " ", "X", "X", " ", " ", " ", " "]
        self.assertEqual(best_computer_move(board, "O"), 2)

    def test_computer_blocks_opponent(self):
        board = ["X", "X", " ", " ", "O", " ", " ", " ", " "]
        self.assertEqual(best_computer_move(board, "O"), 2)


if __name__ == "__main__":
    unittest.main()
