import unittest

from main import best_move, is_full, winner, winning_line


def board(s):
    """Build a board from a 9-character string, '.' for empty."""
    return ["" if c == "." else c for c in s]


class WinnerTests(unittest.TestCase):
    def test_rows_columns_and_diagonals(self):
        self.assertEqual(winner(board("XXX......")), "X")
        self.assertEqual(winner(board("O..O..O..")), "O")
        self.assertEqual(winner(board("..X.X.X..")), "X")
        self.assertEqual(winning_line(board("O...O...O")), (0, 4, 8))

    def test_no_winner(self):
        self.assertIsNone(winner(board(".........")))
        self.assertIsNone(winner(board("XOXXOOOXX")))
        self.assertTrue(is_full(board("XOXXOOOXX")))


class ComputerMoveTests(unittest.TestCase):
    def test_takes_a_win(self):
        self.assertEqual(best_move(board("OO.XX...."), "O", "X"), 2)

    def test_blocks_a_win(self):
        self.assertEqual(best_move(board("XX..O...."), "O", "X"), 2)

    def test_prefers_win_over_block(self):
        self.assertEqual(best_move(board("XX.OO...."), "O", "X"), 5)

    def test_takes_centre_then_corner(self):
        self.assertEqual(best_move(board("X........"), "O", "X"), 4)
        self.assertIn(best_move(board("....X...."), "O", "X"), (0, 2, 6, 8))

    def test_full_board(self):
        self.assertIsNone(best_move(board("XOXXOOOXX"), "O", "X"))


if __name__ == "__main__":
    unittest.main()
