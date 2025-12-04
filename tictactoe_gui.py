import tkinter as tk
from tkinter import messagebox
import random

class TicTacToeGUI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Tic-Tac-Toe Game")
        
        self.board = self.new_board()
        self.player_symbol = "X"
        self.ai_symbol = "O"
        self.mode = "pvc"  
        self.current_turn = "player"
        self.buttons = {}
        self.game_active = False
        
        self.symbol_var = tk.StringVar(value="X")
        self.mode_var = tk.StringVar(value="pvc")
        self.start_var = tk.StringVar(value="player")
        
        self.setup_start_screen()
        
    def new_board(self):
        """Create new board using Dictionary"""
        return {i: " " for i in range(1, 10)}
    
    def is_free(self, pos):
        """Check if position is available"""
        return self.board[pos] == " "
    
    def is_winner(self, symbol):
        """Check win situation"""
        wins = [(1,2,3), (4,5,6), (7,8,9),  
                (1,4,7), (2,5,8),(3,6,9),  
                (1,5,9), (3,5,7)]       
        return any(all(self.board[i] == symbol for i in line) for line in wins)
    
    def is_draw(self):
        """Check game draw"""
        return all(v != " " for v in self.board.values())
    
    def ai_move_smart(self):
        """Smart computer move - can't be beaten"""
        free = [i for i, v in self.board.items() if v == " "]
        
        for p in free:
            temp_board = self.board.copy()
            temp_board[p] = self.ai_symbol
            if self.is_winner_for_board(temp_board, self.ai_symbol):
                return p
        
        for p in free:
            temp_board = self.board.copy()
            temp_board[p] = self.player_symbol
            if self.is_winner_for_board(temp_board, self.player_symbol):
                return p
        
        if 5 in free:
            return 5
        
        corners = [p for p in [1, 3, 7, 9] if p in free]
        if corners:
            return random.choice(corners)
        
        return random.choice(free) if free else None
    
    def is_winner_for_board(self, board, symbol):
        """Check winner for specific board (for AI)"""
        wins = [(1,2,3), (4,5,6), (7,8,9), (1,4,7), (2,5,8), (3,6,9), (1,5,9), (3,5,7)]
        return any(all(board[i] == symbol for i in line) for line in wins)
    
    def setup_start_screen(self):
        """Build start screen"""
        self.start_frame = tk.Frame(self.window)
        self.start_frame.pack(fill=tk.BOTH, expand=True)
        
        title = tk.Label(self.start_frame, text="Tic-Tac-Toe", 
                        font=("Arial", 24, "bold"))
        title.pack(pady=20)
        
        mode_frame = tk.LabelFrame(self.start_frame, text="Choose Mode", 
                                   font=("Arial", 12), padx=20, pady=10)
        mode_frame.pack(pady=10, padx=50, fill=tk.X)
        
        tk.Radiobutton(mode_frame, text="Player vs Computer", 
                      variable=self.mode_var, value="pvc",
                      font=("Arial", 10)).pack(anchor=tk.W, pady=3)
        
        tk.Radiobutton(mode_frame, text="Player vs Player", 
                      variable=self.mode_var, value="pvp",
                      font=("Arial", 10)).pack(anchor=tk.W, pady=3)
        
        symbol_frame = tk.LabelFrame(self.start_frame, text="Choose Symbol", 
                                     font=("Arial", 12), padx=20, pady=10)
        symbol_frame.pack(pady=10, padx=50, fill=tk.X)
        
        tk.Radiobutton(symbol_frame, text="X", 
                      variable=self.symbol_var, value="X",
                      font=("Arial", 10)).pack(anchor=tk.W, pady=3)
        
        tk.Radiobutton(symbol_frame, text="O", 
                      variable=self.symbol_var, value="O",
                      font=("Arial", 10)).pack(anchor=tk.W, pady=3)
        
        start_frame = tk.LabelFrame(self.start_frame, text="Who Starts?", 
                                    font=("Arial", 12), padx=20, pady=10)
        start_frame.pack(pady=10, padx=50, fill=tk.X)
        
        tk.Radiobutton(start_frame, text="Player", 
                      variable=self.start_var, value="player",
                      font=("Arial", 10)).pack(anchor=tk.W, pady=3)
        
        tk.Radiobutton(start_frame, text="Computer/Player 2", 
                      variable=self.start_var, value="other",
                      font=("Arial", 10)).pack(anchor=tk.W, pady=3)
        
        start_btn = tk.Button(self.start_frame, text="Start Game", 
                             font=("Arial", 14, "bold"),
                             padx=30, pady=10,
                             command=self.start_game)
        start_btn.pack(pady=20)
    
    def start_game(self):
        """Start the game"""
        self.mode = self.mode_var.get()
        self.player_symbol = self.symbol_var.get()
        self.ai_symbol = "O" if self.player_symbol == "X" else "X"
        self.current_turn = self.start_var.get()
        self.game_active = True
        
        self.start_frame.destroy()
        self.setup_game_screen()
        
        if self.mode == "pvc" and self.current_turn == "other":
            self.window.after(500, self.computer_move)
    
    def setup_game_screen(self):
        """Build game screen"""
        self.game_frame = tk.Frame(self.window)
        self.game_frame.pack(fill=tk.BOTH, expand=True)
        
        info_frame = tk.Frame(self.game_frame)
        info_frame.pack(fill=tk.X, pady=10)
        
        mode_text = "vs Computer" if self.mode == "pvc" else "vs Player"
        self.info_label = tk.Label(info_frame, 
                                   text=f"Mode: {mode_text} | Your Symbol: {self.player_symbol}",
                                   font=("Arial", 12))
        self.info_label.pack()
        
        board_frame = tk.Frame(self.game_frame)
        board_frame.pack(pady=20)
        
        for i in range(1, 10):
            row = (i - 1) // 3
            col = (i - 1) % 3
            
            btn = tk.Button(board_frame, text="", font=("Arial", 28, "bold"),
                           width=5, height=2,
                           command=lambda pos=i: self.on_click(pos))
            btn.grid(row=row, column=col, padx=3, pady=3)
            self.buttons[i] = btn
    
    def on_click(self, pos):
        """Handle button click"""
        if not self.game_active or not self.is_free(pos):
            return
        
        if self.mode == "pvp":
            current_symbol = self.player_symbol if self.current_turn == "player" else self.ai_symbol
        else:
            current_symbol = self.player_symbol
        
        self.board[pos] = current_symbol
        self.buttons[pos].config(text=current_symbol, state=tk.DISABLED)
        
        if self.is_winner(current_symbol):
            self.game_active = False
            if self.mode == "pvp":
                winner = "Player 1" if self.current_turn == "player" else "Player 2"
                messagebox.showinfo("Game Result", f"{winner} ({current_symbol}) wins!")
            else:
                messagebox.showinfo("Game Result", "You win!")
            self.ask_play_again()
            return
        
        if self.is_draw():
            self.game_active = False
            messagebox.showinfo("Game Result", "It's a draw!")
            self.ask_play_again()
            return
        
        if self.mode == "pvp":
            self.current_turn = "other" if self.current_turn == "player" else "player"
        else:
            self.window.after(500, self.computer_move)
    
    def computer_move(self):
        """Computer move"""
        if not self.game_active:
            return
        
        pos = self.ai_move_smart()
        if pos is None:
            return
        
        self.board[pos] = self.ai_symbol
        self.buttons[pos].config(text=self.ai_symbol, state=tk.DISABLED)
        
        if self.is_winner(self.ai_symbol):
            self.game_active = False
            messagebox.showinfo("Game Result", "Computer wins!")
            self.ask_play_again()
            return
        
        if self.is_draw():
            self.game_active = False
            messagebox.showinfo("Game Result", "It's a draw!")
            self.ask_play_again()
    
    def ask_play_again(self):
        """Ask to play again"""
        response = messagebox.askyesno("Play Again?", "Do you want to play again?")
        if response:
            self.reset_game()
        else:
            self.window.quit()
    
    def reset_game(self):
        """Reset the game"""
        self.board = self.new_board()
        self.game_active = False
        
        if hasattr(self, 'game_frame'):
            self.game_frame.destroy()
        
        self.setup_start_screen()
    
    def run(self):
        """Run the program"""
        self.window.mainloop()

if __name__ == "__main__":
    game = TicTacToeGUI()
    game.run()