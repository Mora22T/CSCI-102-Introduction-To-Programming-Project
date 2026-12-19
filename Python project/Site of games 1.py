import tkinter as tk
from tkinter import messagebox
import random

class GameSite:
    def __init__(self, master):
        self.master = master
        self.master.title("Game Site")
        self.master.geometry("300x350")
        self.master.configure(bg="#f0f4f8")  # light pastel background

        # Title label
        title = tk.Label(self.master, text="Welcome to Game Site", font=("Helvetica", 18, "bold"), fg="#2c3e50", bg="#f0f4f8")
        title.pack(pady=20)

        btn_style = {
            "font": ("Helvetica", 14, "bold"),
            "bg": "#5a9bd4",  # soft blue
            "fg": "white",
            "activebackground": "#4a8ac8",  # darker blue
            "activeforeground": "white",
            "width": 20,
            "height": 2,
            "bd": 0,
            "relief": "ridge",
            "cursor": "hand2"
        }

        self.tic_tac_toe_button = tk.Button(self.master, text="Tic Tac Toe", command=self.play_tic_tac_toe, **btn_style)
        self.tic_tac_toe_button.pack(pady=10)

        self.dice_game_button = tk.Button(self.master, text="Guess the Number", command=self.play_Guess_the_number, **btn_style)
        self.dice_game_button.pack(pady=10)

        self.rock_paper_scissors_button = tk.Button(self.master, text="Rock Paper Scissors", command=self.play_rock_paper_scissors, **btn_style)
        self.rock_paper_scissors_button.pack(pady=10)

    def play_tic_tac_toe(self):
        class TicTacToe:
            def __init__(self, root):
                self.root = root
                self.root.title("Tic Tac Toe")
                self.root.geometry("400x450")
                self.root.configure(bg="#f0f4f8")
                self.current_player = "X"
                self.board = [" "]*9

                self.status_label = tk.Label(self.root, text=f"Current Player: {self.current_player}", font=("Helvetica", 16), fg="#2c3e50", bg="#f0f4f8")
                self.status_label.pack(pady=10)

                self.buttons = []
                grid_frame = tk.Frame(self.root, bg="#f0f4f8")
                grid_frame.pack(pady=20)

                for i in range(3):
                    row = []
                    for j in range(3):
                        button = tk.Button(grid_frame, text=" ", font=("Arial", 30, "bold"), width=4, height=2,
                                           bg="#a8c7e5", fg="#2c3e50",
                                           command=lambda i=i, j=j: self.on_button_click(i, j))
                        button.grid(row=i, column=j, padx=8, pady=8)
                        row.append(button)
                    self.buttons.append(row)

                reset_btn = tk.Button(self.root, text="Reset Game", font=("Helvetica", 12, "bold"), bg="#e57373", fg="white",
                                      activebackground="#d95c5c", command=self.reset_game)
                reset_btn.pack(pady=10)

            def on_button_click(self, i, j):
                if self.board[i*3 + j] == " ":
                    self.board[i*3 + j] = self.current_player
                    # Coral for X, teal for O
                    fg_color = "#e57373" if self.current_player == "X" else "#4db6ac"
                    self.buttons[i][j].config(text=self.current_player, fg=fg_color)
                    if self.check_winner():
                        messagebox.showinfo("Winner", f"Player {self.current_player} wins!")
                        self.reset_game()
                    elif " " not in self.board:
                        messagebox.showinfo("Draw", "It's a draw!")
                        self.reset_game()
                    else:
                        self.current_player = "O" if self.current_player == "X" else "X"
                        self.status_label.config(text=f"Current Player: {self.current_player}")

            def check_winner(self):
                b = self.board
                lines = [
                    [b[0], b[1], b[2]], [b[3], b[4], b[5]], [b[6], b[7], b[8]],
                    [b[0], b[3], b[6]], [b[1], b[4], b[7]], [b[2], b[5], b[8]],
                    [b[0], b[4], b[8]], [b[2], b[4], b[6]]
                ]
                return any(line[0] == line[1] == line[2] != " " for line in lines)

            def reset_game(self):
                self.current_player = "X"
                self.board = [" "]*9
                for i in range(3):
                    for j in range(3):
                        self.buttons[i][j].config(text=" ", fg="#2c3e50")
                self.status_label.config(text=f"Current Player: {self.current_player}")

        root = tk.Toplevel()
        TicTacToe(root)

    def play_Guess_the_number(self):
        class GuessCardGame:
            def __init__(self, master):
                self.master = master
                self.master.title("Guess the Number")
                self.master.geometry("350x200")
                self.master.configure(bg="#f0f4f8")

                self.card_number = random.randint(1, 10)

                label = tk.Label(self.master, text="Guess the number (1-10):", font=("Helvetica", 14), fg="#2c3e50", bg="#f0f4f8")
                label.pack(pady=(20, 5))

                self.entry = tk.Entry(self.master, font=("Helvetica", 14), justify='center')
                self.entry.pack(ipady=5, pady=5)

                self.button = tk.Button(self.master, text="Check", font=("Helvetica", 14, "bold"), bg="#5a9bd4", fg="white",
                                        activebackground="#4a8ac8", activeforeground="white", command=self.check_guess)
                self.button.pack(pady=10)

                self.result_label = tk.Label(self.master, text="", font=("Helvetica", 12), fg="#2c3e50", bg="#f0f4f8")
                self.result_label.pack(pady=10)

            def check_guess(self):
                try:
                    guess = int(self.entry.get())
                    if not (1 <= guess <= 10):
                        self.result_label.config(text="Please enter a number between 1 and 10.", fg="#e57373")
                        return
                except ValueError:
                    self.result_label.config(text="Invalid input! Enter a number.", fg="#e57373")
                    return

                if guess == self.card_number:
                    self.result_label.config(text="🎉 Congratulations! You guessed correctly.", fg="#81c784")
                else:
                    self.result_label.config(text=f"❌ Wrong guess. Try again.", fg="#e57373")

                self.entry.delete(0, tk.END)

        root = tk.Toplevel()
        GuessCardGame(root)

    def play_rock_paper_scissors(self):
        def determine_winner(player_choice, computer_choice):
            if player_choice == computer_choice:
                return "It's a tie!"
            elif (player_choice == "rock" and computer_choice == "scissors") or \
                (player_choice == "paper" and computer_choice == "rock") or \
                (player_choice == "scissors" and computer_choice == "paper"):
                return "You win!"
            else:
                return "Computer wins!"

        def player_choice_handler(choice):
            computer_choices = ["rock", "paper", "scissors"]
            computer_choice = random.choice(computer_choices)
            result = determine_winner(choice, computer_choice)
            messagebox.showinfo("Result", f"Computer chose {computer_choice}.\n{result}")

        root = tk.Toplevel()
        root.title("Rock Paper Scissors")
        root.geometry("300x250")
        root.configure(bg="#f0f4f8")

        label = tk.Label(root, text="Choose your move:", font=("Helvetica", 16), fg="#2c3e50", bg="#f0f4f8")
        label.pack(pady=15)

        btn_cfg = {
            "font": ("Helvetica", 14, "bold"),
            "width": 12,
            "height": 2,
            "bd": 0,
            "relief": "ridge",
            "cursor": "hand2"
        }

        rock_button = tk.Button(root, text="Rock", bg="#81c784", fg="white",
                                activebackground="#6faa6b", activeforeground="white",
                                command=lambda: player_choice_handler("rock"), **btn_cfg)
        rock_button.pack(pady=5)

        paper_button = tk.Button(root, text="Paper", bg="#5a9bd4", fg="white",
                                 activebackground="#4a8ac8", activeforeground="white",
                                 command=lambda: player_choice_handler("paper"), **btn_cfg)
        paper_button.pack(pady=5)

        scissors_button = tk.Button(root, text="Scissors", bg="#e57373", fg="white",
                                    activebackground="#d95c5c", activeforeground="white",
                                    command=lambda: player_choice_handler("scissors"), **btn_cfg)
        scissors_button.pack(pady=5)

if __name__ == "__main__":
    root = tk.Tk()
    game_site = GameSite(root)
    root.mainloop()
