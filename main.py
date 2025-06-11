import tkinter as tk
from tkinter import messagebox
import random

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")

        self.player_scores = {"X": 0, "O": 0, "Tie": 0}
        self.current_player = "X"
        self.board = [""] * 9
        self.buttons = []
        self.mode = None
        self.human = "X"
        self.computer = "O"

        self.mode_frame = tk.Frame(root)
        self.game_frame = tk.Frame(root)
        self.control_frame = tk.Frame(root)

        self.create_mode_selector()

    def create_mode_selector(self):
        self.clear_frames()
        self.mode_frame.pack()

        tk.Label(self.mode_frame, text="Choose Game Mode", font=("Arial", 18)).pack(pady=10)
        tk.Button(self.mode_frame, text="Single Player", width=20, command=lambda: self.start_game("single")).pack(pady=5)
        tk.Button(self.mode_frame, text="Two Player", width=20, command=lambda: self.start_game("two")).pack(pady=5)

    def start_game(self, mode):
        self.mode = mode
        self.current_player = "X"
        self.board = [""] * 9
        self.clear_frames()

        self.game_frame.pack()
        self.control_frame.pack(pady=10)

        self.create_game_board()
        self.create_controls()

    def create_game_board(self):
        self.buttons = []
        for i in range(9):
            btn = tk.Button(self.game_frame, text="", font=("Arial", 24), width=5, height=2,
                            command=lambda i=i: self.on_click(i))
            btn.grid(row=i//3, column=i%3)
            self.buttons.append(btn)

    def create_controls(self):
        tk.Button(self.control_frame, text="Reset Game", command=self.reset_game).grid(row=0, column=0, padx=10)
        tk.Button(self.control_frame, text="Show Scores", command=self.show_scores).grid(row=0, column=1, padx=10)
        tk.Button(self.control_frame, text="Back to Mode Selection", command=self.create_mode_selector).grid(row=0, column=2, padx=10)

    def on_click(self, index):
        if self.board[index] != "":
            return

        if self.mode == "single" and self.current_player != self.human:
            return  # Prevent user from playing during computer's turn

        self.make_move(index)

        if self.mode == "single" and not self.is_game_over():
            self.root.after(500, self.computer_move)

    def make_move(self, index):
        self.board[index] = self.current_player
        self.buttons[index].config(text=self.current_player)

        if self.check_winner(self.current_player):
            self.player_scores[self.current_player] += 1
            messagebox.showinfo("Game Over", f"Player {self.current_player} wins!")
            self.reset_game()
        elif "" not in self.board:
            self.player_scores["Tie"] += 1
            messagebox.showinfo("Game Over", "It's a tie!")
            self.reset_game()
        else:
            if self.mode == "single":
                # Always return to human's turn after computer
                self.current_player = self.human
            else:
                self.current_player = "O" if self.current_player == "X" else "X"

    def computer_move(self):
        empty_indices = [i for i, val in enumerate(self.board) if val == ""]
        if empty_indices:
            self.current_player = self.computer
            move = random.choice(empty_indices)
            self.make_move(move)

    def check_winner(self, player):
        combos = [
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]
        return any(all(self.board[i] == player for i in combo) for combo in combos)

    def is_game_over(self):
        return self.check_winner("X") or self.check_winner("O") or "" not in self.board

    def reset_game(self):
        self.board = [""] * 9
        self.current_player = "X"
        for btn in self.buttons:
            btn.config(text="")

    def show_scores(self):
        msg = (
            f"Player X Wins: {self.player_scores['X']}\n"
            f"Player O Wins: {self.player_scores['O']}\n"
            f"Ties: {self.player_scores['Tie']}"
        )
        messagebox.showinfo("Scores", msg)

    def clear_frames(self):
        for frame in [self.mode_frame, self.game_frame, self.control_frame]:
            for widget in frame.winfo_children():
                widget.destroy()
            frame.pack_forget()

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToe(root)
    root.mainloop()
