import tkinter as tk
from tkinter import messagebox
from game_szp import MemoryGameSZP
from cards_szp import CardSZP

class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Memóriajáték 🧠")
        self.root.configure(bg="#e0f7fa")  

        self.buttons = []
        self.first_card = None

        
        self.new_game_button = tk.Button(
            self.root,
            text="Új játék",
            font=("Segoe UI", 16),
            bg="#0288d1",
            fg="white",
            relief="raised",
            bd=4,
            command=self.start_new_game
        )
        self.new_game_button.pack(pady=10)

        
        self.frame = tk.Frame(self.root, bg="#e0f7fa", padx=10, pady=10)
        self.frame.pack()

        self.start_new_game()  

    def start_new_game(self):
        
        self.game = MemoryGameSZP(rows=4, cols=4)
        self.first_card = None

        
        for widget in self.frame.winfo_children():
            widget.destroy()
        self.buttons = []

        
        for r in range(self.game.rows):
            row_buttons = []
            for c in range(self.game.cols):
                btn = tk.Button(
                    self.frame,
                    text="?",
                    width=6,
                    height=3,
                    font=("Segoe UI Emoji", 28),  
                    bg="#f0f0f0",
                    fg="#333333",
                    relief="raised",
                    bd=4,
                    command=lambda r=r, c=c: self.on_card_click(r, c)
                )
                btn.grid(row=r, column=c, padx=6, pady=6, sticky="we") 
                row_buttons.append(btn)
            self.buttons.append(row_buttons)

    def on_card_click(self, r, c):
        card = self.game.board[r][c]
        btn = self.buttons[r][c]

        if card.revealed:
            return

        card.revealed = True
        btn.config(text=card.content, bg="#ffeb3b")  

        if not self.first_card:
            self.first_card = (r, c)
        else:
            r1, c1 = self.first_card
            card1 = self.game.board[r1][c1]

            if card1.content == card.content:
                card1.matched = True
                card.matched = True
                btn.config(bg="#4caf50")            
                self.buttons[r1][c1].config(bg="#4caf50")
            else:
                self.root.after(800, lambda: self.hide_cards(r1, c1, r, c))

            self.first_card = None

            if self.game.check_win():
                messagebox.showinfo("Gratulálok!", "🎉 Nyertél! 🎉")

    def hide_cards(self, r1, c1, r2, c2):
        for (r, c) in [(r1, c1), (r2, c2)]:
            card = self.game.board[r][c]
            card.revealed = False
            self.buttons[r][c].config(text="?", bg="#f0f0f0")

    def run(self):
        self.root.mainloop()
