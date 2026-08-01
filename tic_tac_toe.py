import tkinter as tk
import math
import random

BG = "#1e1e2f"
BTN = "#2d2d44"
X_COLOR = "#4cc9f0"
O_COLOR = "#f72585"
WIN_COLOR = "#90ee90"

class Game:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Tic Tac Toe")
        self.root.geometry("400x620")
        self.root.configure(bg=BG)

        self.mode = None
        self.human = 'X'
        self.ai = 'O'

        # 🏆 Score
        self.score = {"X": 0, "O": 0, "Draw": 0}

        # 🎚️ مستوى الصعوبة (غيّره براحتك)
        # 0 = سهل | 1 = متوسط | 2 = صعب
        self.difficulty = 1

        self.start_screen()

    def start_screen(self):
        self.clear()

        tk.Label(self.root, text="Tic Tac Toe", font=("Arial", 26, "bold"),
                 bg=BG, fg="white").pack(pady=20)

        tk.Button(self.root, text="Play vs AI", width=18, height=2,
                  bg=BTN, fg="white", command=self.choose_symbol).pack(pady=10)

        tk.Button(self.root, text="2 Players", width=18, height=2,
                  bg=BTN, fg="white", command=lambda: self.start("PVP")).pack(pady=10)

    def choose_symbol(self):
        self.clear()

        tk.Label(self.root, text="Choose X or O", font=("Arial", 18),
                 bg=BG, fg="white").pack(pady=20)

        tk.Button(self.root, text="X", width=10, bg=X_COLOR,
                  command=lambda: self.set_symbol('X')).pack(pady=10)

        tk.Button(self.root, text="O", width=10, bg=O_COLOR,
                  command=lambda: self.set_symbol('O')).pack(pady=10)

    def set_symbol(self, s):
        self.human = s
        self.ai = 'O' if s == 'X' else 'X'
        self.start("AI")

    def start(self, mode):
        self.mode = mode
        self.board = [' '] * 9
        self.current = 'X'

        self.clear()

        # 🏆 Score UI
        self.score_label = tk.Label(self.root,
            text=f"X: {self.score['X']}   O: {self.score['O']}   Draw: {self.score['Draw']}",
            font=("Arial", 14, "bold"), bg=BG, fg="white")
        self.score_label.pack(pady=5)

        self.turn = tk.Label(self.root, text="Turn: X",
                             font=("Arial", 16, "bold"), bg=BG, fg="white")
        self.turn.pack(pady=10)

        self.frame = tk.Frame(self.root, bg=BG)
        self.frame.pack(pady=20)

        self.buttons = []
        for i in range(9):
            b = tk.Button(
                self.frame,
                text='',
                font=("Arial", 32, "bold"),
                width=4,
                height=2,
                bg=BTN,
                fg="white",
                activebackground=BTN,
                activeforeground="white",
                command=lambda i=i: self.move(i)
            )
            b.grid(row=i//3, column=i%3, padx=8, pady=8)
            self.buttons.append(b)

        tk.Button(self.root, text="Restart", bg="#444", fg="white",
                  command=self.reset).pack(pady=10)

        if self.mode == "AI" and self.ai == 'X':
            self.root.after(300, self.ai_move)

    def move(self, i):
        if self.board[i] != ' ':
            return
        if self.mode == "AI" and self.current != self.human:
            return

        self.place(i, self.current)

        if self.check_end():
            return

        if self.mode == "AI":
            self.current = self.ai
            self.update_turn()
            self.root.after(200, self.ai_move)
        else:
            self.current = 'O' if self.current == 'X' else 'X'
            self.update_turn()

    def place(self, i, p):
        self.board[i] = p
        color = X_COLOR if p == 'X' else O_COLOR

        self.buttons[i].config(
            text=p,
            fg=color,
            activeforeground=color,
            disabledforeground=color,
            font=("Arial", 32, "bold"),
            state="disabled"
        )

    def ai_move(self):
        moves = [i for i in range(9) if self.board[i] == ' ']
        if not moves:
            return

        # 🟢 Easy
        if self.difficulty == 0:
            move = random.choice(moves)

        # 🟡 Medium
        elif self.difficulty == 1 and random.random() < 0.5:
            move = random.choice(moves)

        # 🔴 Hard (Minimax محدود)
        else:
            best = -math.inf
            move = -1

            for i in moves:
                self.board[i] = self.ai
                score = self.minimax(False, 0)
                self.board[i] = ' '
                if score > best:
                    best = score
                    move = i

            if move == -1:
                move = random.choice(moves)

        self.place(move, self.ai)

        if not self.check_end():
            self.current = self.human
            self.update_turn()

    def minimax(self, is_max, depth):
        if self.check_win_logic(self.ai): return 1
        if self.check_win_logic(self.human): return -1
        if ' ' not in self.board: return 0

        # 👇 يقلل الذكاء شوية
        if depth == 3:
            return 0

        if is_max:
            best = -math.inf
            for i in range(9):
                if self.board[i] == ' ':
                    self.board[i] = self.ai
                    best = max(best, self.minimax(False, depth+1))
                    self.board[i] = ' '
            return best
        else:
            best = math.inf
            for i in range(9):
                if self.board[i] == ' ':
                    self.board[i] = self.human
                    best = min(best, self.minimax(True, depth+1))
                    self.board[i] = ' '
            return best

    def check_win_logic(self, p):
        combos = [[0,1,2],[3,4,5],[6,7,8],
                  [0,3,6],[1,4,7],[2,5,8],
                  [0,4,8],[2,4,6]]
        for c in combos:
            if all(self.board[i] == p for i in c):
                return c
        return None

    def highlight(self, combo):
        for i in combo:
            self.buttons[i].config(bg=WIN_COLOR)

    def check_end(self):
        win_line = self.check_win_logic('X')
        if win_line:
            self.score['X'] += 1
            self.update_score()
            self.highlight(win_line)
            self.show_result("X Wins!")
            return True

        win_line = self.check_win_logic('O')
        if win_line:
            self.score['O'] += 1
            self.update_score()
            self.highlight(win_line)
            self.show_result("O Wins!")
            return True

        if ' ' not in self.board:
            self.score['Draw'] += 1
            self.update_score()
            self.show_result("Draw!")
            return True

        return False

    def update_score(self):
        self.score_label.config(
            text=f"X: {self.score['X']}   O: {self.score['O']}   Draw: {self.score['Draw']}"
        )

    def show_result(self, text):
        popup = tk.Toplevel(self.root)
        popup.geometry("260x160")
        popup.configure(bg=BG)

        tk.Label(popup, text=text, font=("Arial", 18, "bold"),
                 bg=BG, fg="white").pack(pady=20)

        tk.Button(popup, text="Play Again", bg=BTN, fg="white",
                  command=lambda: [popup.destroy(), self.reset()]).pack()

    def update_turn(self):
        self.turn.config(text=f"Turn: {self.current}")

    def reset(self):
        self.board = [' '] * 9
        self.current = 'X'

        for b in self.buttons:
            b.config(text='', state="normal", bg=BTN, fg="white")

        self.update_turn()

        if self.mode == "AI" and self.ai == 'X':
            self.root.after(300, self.ai_move)

    def clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    Game().run()