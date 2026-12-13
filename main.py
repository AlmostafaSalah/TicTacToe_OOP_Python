"""
Tic-Tac-Toe (X-O) - OOP Python Project
Run: python main.py
Requires: Python 3.8+ (Tkinter is included with most Python installations)
"""

import tkinter as tk
from tkinter import messagebox
import random


class Board:
    """Stores the 3x3 board and validates moves."""

    WIN_LINES = (
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    )

    def __init__(self):
        self.reset()

    def reset(self):
        self.cells = [""] * 9

    def make_move(self, position, symbol):
        if not 0 <= position < 9 or self.cells[position] != "":
            return False
        self.cells[position] = symbol
        return True

    def available_moves(self):
        return [i for i, value in enumerate(self.cells) if value == ""]

    def winner(self):
        for a, b, c in self.WIN_LINES:
            if self.cells[a] and self.cells[a] == self.cells[b] == self.cells[c]:
                return self.cells[a]
        return None

    def is_draw(self):
        return self.winner() is None and not self.available_moves()

    def is_finished(self):
        return self.winner() is not None or self.is_draw()


class Player:
    """Abstract player: subclasses decide how to choose a move."""

    def __init__(self, symbol, name):
        self.symbol = symbol
        self.name = name

    def choose_move(self, board):
        raise NotImplementedError("Subclasses must implement choose_move().")


class HumanPlayer(Player):
    def choose_move(self, board):
        # The GUI receives human moves from button clicks.
        return None


class RandomStrategy:
    """Easy computer strategy: choose any empty square."""

    def choose(self, board, symbol):
        return random.choice(board.available_moves())


class SmartStrategy:
    """Medium strategy: win if possible, block the opponent, otherwise play randomly."""

    @staticmethod
    def find_winning_move(board, symbol):
        for move in board.available_moves():
            test_board = Board()
            test_board.cells = board.cells.copy()
            test_board.make_move(move, symbol)
            if test_board.winner() == symbol:
                return move
        return None

    def choose(self, board, symbol):
        winning_move = self.find_winning_move(board, symbol)
        if winning_move is not None:
            return winning_move

        opponent = "O" if symbol == "X" else "X"
        blocking_move = self.find_winning_move(board, opponent)
        if blocking_move is not None:
            return blocking_move

        if 4 in board.available_moves():
            return 4
        corners = [i for i in (0, 2, 6, 8) if i in board.available_moves()]
        if corners:
            return random.choice(corners)
        return random.choice(board.available_moves())


class ComputerPlayer(Player):
    def __init__(self, symbol, strategy, name="Computer"):
        super().__init__(symbol, name)
        self.strategy = strategy

    def choose_move(self, board):
        return self.strategy.choose(board, self.symbol)


class TicTacToeApp:
    """Tkinter interface and game controller."""

    BG = "#101827"
    PANEL = "#1b2940"
    CELL = "#263852"
    CELL_HOVER = "#344b6b"
    TEXT = "#f3f6fb"
    MUTED = "#a9b8cc"
    X_COLOR = "#58c4f6"
    O_COLOR = "#ffb86b"
    ACCENT = "#69d5a5"

    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe | OOP Python")
        self.root.geometry("520x690")
        self.root.minsize(460, 640)
        self.root.configure(bg=self.BG)

        self.board = Board()
        self.mode = tk.StringVar(value="computer")
        self.difficulty = tk.StringVar(value="Medium")
        self.current_symbol = "X"
        self.game_over = False
        self.scores = {"X": 0, "O": 0, "Draw": 0}
        self.buttons = []

        self._build_ui()
        self._new_game()

    def _build_ui(self):
        outer = tk.Frame(self.root, bg=self.BG, padx=24, pady=20)
        outer.pack(fill="both", expand=True)

        tk.Label(
            outer, text="TIC TAC TOE", bg=self.BG, fg=self.TEXT,
            font=("Segoe UI", 25, "bold")
        ).pack()
        tk.Label(
            outer, text="A classic game built with Object-Oriented Python",
            bg=self.BG, fg=self.MUTED, font=("Segoe UI", 9)
        ).pack(pady=(3, 18))

        settings = tk.Frame(outer, bg=self.PANEL, padx=14, pady=12)
        settings.pack(fill="x")

        tk.Label(settings, text="GAME MODE", bg=self.PANEL, fg=self.MUTED,
                 font=("Segoe UI", 8, "bold")).grid(row=0, column=0, sticky="w")
        mode_menu = tk.OptionMenu(settings, self.mode, "computer", "two players",
                                  command=lambda _value: self._new_game())
        mode_menu.config(bg=self.CELL, fg=self.TEXT, activebackground=self.CELL_HOVER,
                         activeforeground=self.TEXT, relief="flat", highlightthickness=0,
                         font=("Segoe UI", 10), width=14)
        mode_menu["menu"].config(bg=self.CELL, fg=self.TEXT)
        mode_menu.grid(row=1, column=0, sticky="w", pady=(5, 0))

        tk.Label(settings, text="COMPUTER LEVEL", bg=self.PANEL, fg=self.MUTED,
                 font=("Segoe UI", 8, "bold")).grid(row=0, column=1, sticky="w", padx=(15, 0))
        self.level_menu = tk.OptionMenu(settings, self.difficulty, "Easy", "Medium",
                                        command=lambda _value: self._new_game())
        self.level_menu.config(bg=self.CELL, fg=self.TEXT, activebackground=self.CELL_HOVER,
                               activeforeground=self.TEXT, relief="flat", highlightthickness=0,
                               font=("Segoe UI", 10), width=12)
        self.level_menu["menu"].config(bg=self.CELL, fg=self.TEXT)
        self.level_menu.grid(row=1, column=1, sticky="w", padx=(15, 0), pady=(5, 0))

        self.status = tk.Label(outer, text="", bg=self.BG, fg=self.ACCENT,
                               font=("Segoe UI", 13, "bold"))
        self.status.pack(pady=(22, 14))

        grid = tk.Frame(outer, bg=self.BG)
        grid.pack()
        for i in range(9):
            button = tk.Button(
                grid, text="", width=5, height=2, bg=self.CELL, fg=self.TEXT,
                activebackground=self.CELL_HOVER, activeforeground=self.TEXT,
                relief="flat", bd=0, font=("Segoe UI", 29, "bold"),
                cursor="hand2", command=lambda position=i: self._human_move(position)
            )
            button.grid(row=i // 3, column=i % 3, padx=5, pady=5, ipadx=8, ipady=8)
            self.buttons.append(button)

        score_panel = tk.Frame(outer, bg=self.PANEL, padx=12, pady=12)
        score_panel.pack(fill="x", pady=(22, 15))
        self.score_labels = {}
        for col, (key, label) in enumerate((("X", "PLAYER X"), ("O", "PLAYER O"), ("Draw", "DRAWS"))):
            block = tk.Frame(score_panel, bg=self.PANEL)
            block.grid(row=0, column=col, sticky="ew", padx=8)
            score_panel.grid_columnconfigure(col, weight=1)
            tk.Label(block, text=label, bg=self.PANEL, fg=self.MUTED,
                     font=("Segoe UI", 8, "bold")).pack()
            score = tk.Label(block, text="0", bg=self.PANEL, fg=self.TEXT,
                             font=("Segoe UI", 19, "bold"))
            score.pack(pady=(3, 0))
            self.score_labels[key] = score

        actions = tk.Frame(outer, bg=self.BG)
        actions.pack(fill="x")
        tk.Button(actions, text="NEW GAME", command=self._new_game,
                  bg=self.ACCENT, fg="#10251e", activebackground="#83e5b9",
                  relief="flat", font=("Segoe UI", 10, "bold"), pady=11,
                  cursor="hand2").pack(side="left", fill="x", expand=True, padx=(0, 6))
        tk.Button(actions, text="RESET SCORES", command=self._reset_scores,
                  bg=self.CELL, fg=self.TEXT, activebackground=self.CELL_HOVER,
                  relief="flat", font=("Segoe UI", 10, "bold"), pady=11,
                  cursor="hand2").pack(side="left", fill="x", expand=True, padx=(6, 0))

        tk.Label(outer, text="X starts first  •  Choose a square to play",
                 bg=self.BG, fg=self.MUTED, font=("Segoe UI", 9)).pack(pady=(15, 0))

    def _make_players(self):
        self.player_x = HumanPlayer("X", "Player X")
        if self.mode.get() == "two players":
            self.player_o = HumanPlayer("O", "Player O")
            self.level_menu.config(state="disabled")
        else:
            strategy = RandomStrategy() if self.difficulty.get() == "Easy" else SmartStrategy()
            self.player_o = ComputerPlayer("O", strategy)
            self.level_menu.config(state="normal")

    def _new_game(self):
        self.board.reset()
        self.current_symbol = "X"
        self.game_over = False
        self._make_players()
        self._refresh_board()
        self.status.config(text="Player X's turn  •  X")
        self._set_controls()

    def _set_controls(self):
        state = "disabled" if self.game_over else "normal"
        for i, button in enumerate(self.buttons):
            button.config(state=state if self.board.cells[i] == "" else "disabled")

    def _refresh_board(self):
        for i, button in enumerate(self.buttons):
            symbol = self.board.cells[i]
            color = self.X_COLOR if symbol == "X" else self.O_COLOR if symbol == "O" else self.TEXT
            button.config(text=symbol, fg=color,
                          state="disabled" if symbol or self.game_over else "normal")

    def _human_move(self, position):
        if self.game_over or self.board.cells[position]:
            return
        player = self.player_x if self.current_symbol == "X" else self.player_o
        if isinstance(player, ComputerPlayer):
            return
        self._play(position)

        if not self.game_over and isinstance(self.player_o, ComputerPlayer) and self.current_symbol == "O":
            self.root.after(420, self._computer_turn)

    def _computer_turn(self):
        if self.game_over or self.current_symbol != "O":
            return
        move = self.player_o.choose_move(self.board)
        if move is not None:
            self._play(move)

    def _play(self, position):
        if not self.board.make_move(position, self.current_symbol):
            return
        self._refresh_board()

        winner = self.board.winner()
        if winner:
            self.game_over = True
            self.scores[winner] += 1
            self.status.config(text=f"Player {winner} wins!")
            self._update_scores()
            self._highlight_winning_line(winner)
            self._set_controls()
            return
        if self.board.is_draw():
            self.game_over = True
            self.scores["Draw"] += 1
            self.status.config(text="It's a draw!")
            self._update_scores()
            self._set_controls()
            return

        self.current_symbol = "O" if self.current_symbol == "X" else "X"
        if isinstance(self.player_o, ComputerPlayer) and self.current_symbol == "O":
            self.status.config(text="Computer is thinking...")
        else:
            self.status.config(text=f"Player {self.current_symbol}'s turn  •  {self.current_symbol}")
        self._set_controls()

    def _highlight_winning_line(self, winner):
        for line in Board.WIN_LINES:
            if all(self.board.cells[i] == winner for i in line):
                for i in line:
                    self.buttons[i].config(bg="#315b50")
                break

    def _update_scores(self):
        for key, label in self.score_labels.items():
            label.config(text=str(self.scores[key]))

    def _reset_scores(self):
        self.scores = {"X": 0, "O": 0, "Draw": 0}
        self._update_scores()
        self._new_game()


def main():
    root = tk.Tk()
    TicTacToeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
