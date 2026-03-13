import tkinter as tk
from tkinter import messagebox

class GameGUI:
    def __init__(self, root, logic):
        self.root = root
        self.logic = logic
        self.buttons = []
        self.setup_ui()

    def setup_ui(self):
        self.info_frame = tk.Frame(self.root)
        self.info_frame.pack(pady=10)
        
        self.score_label = tk.Label(self.info_frame, text=f"Puan: {self.logic.player.score}", font=("Arial", 12, "bold"))
        self.score_label.grid(row=0, column=0, padx=20)
        
        self.move_label = tk.Label(self.info_frame, text=f"Hamle: {self.logic.player.moves}/{self.logic.max_moves}")
        self.move_label.grid(row=0, column=1, padx=20)

        self.map_frame = tk.Frame(self.root)
        self.map_frame.pack(pady=10)
        self.create_grid()

        self.message_label = tk.Label(self.root, text="Hazine avı başladı! Ok tuşları veya butonlarla hareket et.", fg="blue")
        self.message_label.pack(pady=5)

        self.control_frame = tk.Frame(self.root)
        self.control_frame.pack(pady=10)
        
        directions = [("↑", "yukari", 0, 1), ("←", "sol", 1, 0), ("↓", "asagi", 1, 1), ("→", "sag", 1, 2)]
        for text, cmd, r, c in directions:
            btn = tk.Button(self.control_frame, text=text, width=5, command=lambda d=cmd: self.handle_move(d))
            btn.grid(row=r, column=c, padx=2, pady=2)

        self.root.bind("<Up>", lambda e: self.handle_move("yukari"))
        self.root.bind("<Down>", lambda e: self.handle_move("asagi"))
        self.root.bind("<Left>", lambda e: self.handle_move("sol"))
        self.root.bind("<Right>", lambda e: self.handle_move("sag"))

    def create_grid(self):
        size = self.logic.game_map_size if hasattr(self.logic, 'game_map_size') else len(self.logic.game_map)
        for r in range(size):
            row_btns = []
            for c in range(size):
                btn = tk.Button(self.map_frame, text="?", width=4, height=2, state="disabled", disabledforeground="black")
                btn.grid(row=r, column=c, padx=1, pady=1)
                row_btns.append(btn)
            self.buttons.append(row_btns)
        self.update_grid()

    def update_grid(self):
        curr_r, curr_c = self.logic.player.get_position()
        for r in range(len(self.buttons)):
            for c in range(len(self.buttons[r])):
                if (r, c) == (curr_r, curr_c):
                    self.buttons[r][c].config(text="P", bg="yellow")
                else:
                    self.buttons[r][c].config(text="?", bg="SystemButtonFace")

    def handle_move(self, direction):
        if self.logic.player.move(direction, len(self.logic.game_map)):
            msg = self.logic.check_square()
            self.message_label.config(text=msg)
            self.score_label.config(text=f"Puan: {self.logic.player.score}")
            self.move_label.config(text=f"Hamle: {self.logic.player.moves}/{self.logic.max_moves}")
            self.update_grid()

            ended, end_msg = self.logic.is_game_over()
            if ended:
                messagebox.showinfo("Oyun Bitti", f"{end_msg}\nToplam Puanınız: {self.logic.player.score}") [cite: 86]
                self.root.destroy()