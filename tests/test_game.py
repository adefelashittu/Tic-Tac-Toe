import tkinter as tk
import unittest
from unittest import mock

import main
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


class TurnTests(unittest.TestCase):
    """The window's turn handling, with the computer's delay and the pop-up under our control."""

    def setUp(self):
        try:
            self.root = tk.Tk()
        except tk.TclError:
            self.skipTest("no display")
        self.addCleanup(self.root.destroy)
        popup = mock.patch.object(main.messagebox, "showinfo")
        self.showinfo = popup.start()
        self.addCleanup(popup.stop)
        self.game = main.TicTacToe(self.root)

    def test_second_click_is_ignored_while_the_computer_thinks(self):
        self.game.start_game("single")
        self.game.on_click(0)
        self.game.on_click(1)
        self.assertEqual(self.game.board, board("X........"))
        self.game.computer_move()
        self.assertEqual(self.game.board, board("X...O...."))

    def test_winning_round_scores_once_and_leaves_no_computer_move(self):
        self.game.start_game("single")
        self.game.board = board("XX.OO....")
        self.game.on_click(2)
        self.showinfo.assert_called_once_with("Game Over", "You win!")
        self.assertEqual(self.game.scores, {"X": 1, "O": 0, "Tie": 0})
        self.assertEqual(self.game.board, board("........."))
        self.assertIsNone(self.game.pending)

    def test_changing_mode_cancels_the_computer_move(self):
        self.game.COMPUTER_DELAY_MS = 1
        self.game.start_game("single")
        self.game.on_click(0)
        self.game.create_mode_selector()
        self.game.start_game("two")
        self.root.after(50, self.root.quit)
        self.root.mainloop()  # long enough for a leftover move to land
        self.assertEqual(self.game.board, board("........."))

    def test_two_players_alternate(self):
        self.game.start_game("two")
        for square in (0, 4, 8):
            self.game.on_click(square)
        self.assertEqual(self.game.board, board("X...O...X"))


if __name__ == "__main__":
    unittest.main()
