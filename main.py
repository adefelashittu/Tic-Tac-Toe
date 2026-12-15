import random
import tkinter as tk
from tkinter import messagebox

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]


def winning_line(board):
    """Return the winning line (three indices) or None."""
    for line in WIN_LINES:
        a, b, c = line
        if board[a] and board[a] == board[b] == board[c]:
            return line
    return None


def winner(board):
    line = winning_line(board)
    return board[line[0]] if line else None


def is_full(board):
    return "" not in board


def best_move(board, me, opponent):
    """Pick the computer's move: win, block, centre, corner, then side."""
    empty = [i for i, v in enumerate(board) if v == ""]
    for player in (me, opponent):  # take a win first, otherwise block one
        for i in empty:
            trial = board[:]
            trial[i] = player
            if winner(trial) == player:
                return i
    if 4 in empty:
        return 4
    corners = [i for i in (0, 2, 6, 8) if i in empty]
    if corners:
        return random.choice(corners)
    return random.choice(empty) if empty else None


class TicTacToe:
    HUMAN, COMPUTER = "X", "O"
    COMPUTER_DELAY_MS = 400

    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.resizable(False, False)

        self.scores = {"X": 0, "O": 0, "Tie": 0}
        self.board = [""] * 9
        self.buttons = []
        self.mode = None
        self.current_player = "X"
        self.locked = False
        self.pending = None

        self.mode_frame = tk.Frame(root)
        self.game_frame = tk.Frame(root)
        self.control_frame = tk.Frame(root)
        self.status = tk.StringVar()
        self.score_text = tk.StringVar()

        self.create_mode_selector()

    # Screens

    def create_mode_selector(self):
        self.cancel_pending()
        self.clear_frames()
        self.mode_frame.pack(padx=20, pady=20)
        tk.Label(self.mode_frame, text="Choose Game Mode", font=("Arial", 18)).pack(pady=10)
        tk.Button(self.mode_frame, text="Single Player (vs computer)", width=24,
                  command=lambda: self.start_game("single")).pack(pady=5)
        tk.Button(self.mode_frame, text="Two Player", width=24,
                  command=lambda: self.start_game("two")).pack(pady=5)

    def start_game(self, mode):
        if mode != self.mode:
            self.scores = {"X": 0, "O": 0, "Tie": 0}
        self.mode = mode
        self.clear_frames()

        tk.Label(self.game_frame, textvariable=self.status, font=("Arial", 14)).grid(
            row=0, column=0, columnspan=3, pady=(10, 0))
        tk.Label(self.game_frame, textvariable=self.score_text, font=("Arial", 11)).grid(
            row=1, column=0, columnspan=3, pady=(0, 8))
        self.buttons = []
        for i in range(9):
            btn = tk.Button(self.game_frame, text="", font=("Arial", 24), width=5, height=2,
                            command=lambda i=i: self.on_click(i))
            btn.grid(row=2 + i // 3, column=i % 3)
            self.buttons.append(btn)
        self.default_bg = self.buttons[0].cget("background")

        tk.Button(self.control_frame, text="New Round", command=self.reset_game).grid(row=0, column=0, padx=10)
        tk.Button(self.control_frame, text="Change Mode", command=self.create_mode_selector).grid(row=0, column=1, padx=10)

        self.game_frame.pack(padx=20)
        self.control_frame.pack(pady=10)
        self.reset_game()

    # Game flow

    def on_click(self, index):
        if self.locked or self.board[index]:
            return
        round_over = self.play(index)
        if self.mode == "single" and not round_over:
            self.locked = True  # no clicks while the computer is "thinking"
            self.update_status()
            self.pending = self.root.after(self.COMPUTER_DELAY_MS, self.computer_move)

    def computer_move(self):
        self.pending = None
        move = best_move(self.board, self.COMPUTER, self.HUMAN)
        if move is not None:
            self.locked = False
            self.play(move)

    def play(self, index):
        """Place the current player's mark. Returns True if the round ended."""
        self.board[index] = self.current_player
        self.buttons[index].config(text=self.current_player)

        line = winning_line(self.board)
        if line:
            who = self.label(self.current_player)
            self.end_round("You win!" if who == "You" else f"{who} wins!", self.current_player, line)
            return True
        if is_full(self.board):
            self.end_round("It's a tie!", "Tie")
            return True
        self.current_player = "O" if self.current_player == "X" else "X"
        self.update_status()
        return False

    def end_round(self, message, result, line=()):
        self.locked = True
        self.scores[result] += 1
        for i in line:
            self.buttons[i].config(background="#9be79b", highlightbackground="#9be79b")
        self.update_status(message)
        messagebox.showinfo("Game Over", message)
        self.reset_game()

    def reset_game(self):
        self.cancel_pending()
        self.board = [""] * 9
        self.current_player = "X"
        self.locked = False
        for btn in self.buttons:
            btn.config(text="", background=self.default_bg, highlightbackground=self.default_bg)
        self.update_status()

    # Helpers

    def label(self, player):
        if self.mode == "single":
            return "You" if player == self.HUMAN else "Computer"
        return f"Player {player}"

    def update_status(self, message=None):
        if message is None:
            if self.mode == "single" and self.current_player == self.COMPUTER:
                message = "Computer is thinking..."
            elif self.mode == "single":
                message = "Your turn (X)"
            else:
                message = f"Player {self.current_player}'s turn"
        self.status.set(message)
        x, o = (("You", "Computer") if self.mode == "single" else ("X", "O"))
        self.score_text.set(f"{x}: {self.scores['X']}   {o}: {self.scores['O']}   Ties: {self.scores['Tie']}")

    def cancel_pending(self):
        if self.pending is not None:
            self.root.after_cancel(self.pending)
            self.pending = None

    def clear_frames(self):
        for frame in (self.mode_frame, self.game_frame, self.control_frame):
            for widget in frame.winfo_children():
                widget.destroy()
            frame.pack_forget()


if __name__ == "__main__":
    root = tk.Tk()
    TicTacToe(root)
    root.mainloop()
