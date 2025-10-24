#!/usr/bin/env python3
"""
Rock Paper Scissors GUI Game
A vibrant and fun frontend implementation using tkinter
"""

import tkinter as tk
from tkinter import ttk, messagebox
import random
from enum import Enum
from typing import Optional
import time

class Choice(Enum):
    """Enum for game choices"""
    ROCK = "rock"
    PAPER = "paper"
    SCISSORS = "scissors"

class GameResult(Enum):
    """Enum for game results"""
    WIN = "win"
    LOSE = "lose"
    TIE = "tie"

class RockPaperScissorsGUI:
    """Main GUI class for Rock Paper Scissors"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.player_score = 0
        self.computer_score = 0
        self.rounds_played = 0
        
        # Game rules: what beats what
        self.winning_combinations = {
            Choice.ROCK: Choice.SCISSORS,
            Choice.PAPER: Choice.ROCK,
            Choice.SCISSORS: Choice.PAPER
        }
        
        # Color scheme
        self.colors = {
            'bg_primary': '#2C3E50',
            'bg_secondary': '#34495E',
            'accent_blue': '#3498DB',
            'accent_green': '#2ECC71',
            'accent_red': '#E74C3C',
            'accent_yellow': '#F39C12',
            'accent_purple': '#9B59B6',
            'text_light': '#ECF0F1',
            'text_dark': '#2C3E50',
            'button_hover': '#5DADE2'
        }
        
        self.setup_window()
        self.create_widgets()
        
    def setup_window(self):
        """Configure the main window"""
        self.root.title("🎮 Rock Paper Scissors - Fun Edition!")
        self.root.geometry("800x700")
        self.root.configure(bg=self.colors['bg_primary'])
        self.root.resizable(False, False)
        
        # Center the window
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (800 // 2)
        y = (self.root.winfo_screenheight() // 2) - (700 // 2)
        self.root.geometry(f"800x700+{x}+{y}")
    
    def create_widgets(self):
        """Create all GUI widgets"""
        # Main container
        main_frame = tk.Frame(self.root, bg=self.colors['bg_primary'])
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title
        title_label = tk.Label(
            main_frame,
            text="🎮 ROCK PAPER SCISSORS 🎮",
            font=('Arial', 28, 'bold'),
            fg=self.colors['accent_yellow'],
            bg=self.colors['bg_primary']
        )
        title_label.pack(pady=(0, 20))
        
        # Score frame
        self.create_score_frame(main_frame)
        
        # Game area
        self.create_game_area(main_frame)
        
        # Choice buttons
        self.create_choice_buttons(main_frame)
        
        # Control buttons
        self.create_control_buttons(main_frame)
        
        # Status bar
        self.create_status_bar(main_frame)
    
    def create_score_frame(self, parent):
        """Create the score display frame"""
        score_frame = tk.Frame(parent, bg=self.colors['bg_secondary'], relief='raised', bd=2)
        score_frame.pack(fill='x', pady=(0, 20))
        
        # Player score
        player_frame = tk.Frame(score_frame, bg=self.colors['bg_secondary'])
        player_frame.pack(side='left', fill='both', expand=True, padx=20, pady=15)
        
        tk.Label(
            player_frame,
            text="👤 YOU",
            font=('Arial', 16, 'bold'),
            fg=self.colors['accent_green'],
            bg=self.colors['bg_secondary']
        ).pack()
        
        self.player_score_label = tk.Label(
            player_frame,
            text="0",
            font=('Arial', 36, 'bold'),
            fg=self.colors['text_light'],
            bg=self.colors['bg_secondary']
        )
        self.player_score_label.pack()
        
        # VS separator
        vs_frame = tk.Frame(score_frame, bg=self.colors['bg_secondary'])
        vs_frame.pack(side='left', padx=10, pady=15)
        
        tk.Label(
            vs_frame,
            text="VS",
            font=('Arial', 20, 'bold'),
            fg=self.colors['accent_purple'],
            bg=self.colors['bg_secondary']
        ).pack()
        
        # Computer score
        computer_frame = tk.Frame(score_frame, bg=self.colors['bg_secondary'])
        computer_frame.pack(side='right', fill='both', expand=True, padx=20, pady=15)
        
        tk.Label(
            computer_frame,
            text="🤖 COMPUTER",
            font=('Arial', 16, 'bold'),
            fg=self.colors['accent_red'],
            bg=self.colors['bg_secondary']
        ).pack()
        
        self.computer_score_label = tk.Label(
            computer_frame,
            text="0",
            font=('Arial', 36, 'bold'),
            fg=self.colors['text_light'],
            bg=self.colors['bg_secondary']
        )
        self.computer_score_label.pack()
    
    def create_game_area(self, parent):
        """Create the main game display area"""
        game_frame = tk.Frame(parent, bg=self.colors['bg_secondary'], relief='sunken', bd=3)
        game_frame.pack(fill='both', expand=True, pady=(0, 20))
        
        # Player choice display
        player_choice_frame = tk.Frame(game_frame, bg=self.colors['bg_secondary'])
        player_choice_frame.pack(side='left', fill='both', expand=True, padx=20, pady=20)
        
        tk.Label(
            player_choice_frame,
            text="Your Choice",
            font=('Arial', 14, 'bold'),
            fg=self.colors['accent_green'],
            bg=self.colors['bg_secondary']
        ).pack()
        
        self.player_choice_display = tk.Label(
            player_choice_frame,
            text="❓",
            font=('Arial', 80),
            bg=self.colors['bg_secondary']
        )
        self.player_choice_display.pack(pady=20)
        
        # Result display
        result_frame = tk.Frame(game_frame, bg=self.colors['bg_secondary'])
        result_frame.pack(side='left', padx=20, pady=20)
        
        self.result_label = tk.Label(
            result_frame,
            text="Make your choice!",
            font=('Arial', 16, 'bold'),
            fg=self.colors['accent_yellow'],
            bg=self.colors['bg_secondary'],
            wraplength=150
        )
        self.result_label.pack(pady=40)
        
        # Computer choice display
        computer_choice_frame = tk.Frame(game_frame, bg=self.colors['bg_secondary'])
        computer_choice_frame.pack(side='right', fill='both', expand=True, padx=20, pady=20)
        
        tk.Label(
            computer_choice_frame,
            text="Computer Choice",
            font=('Arial', 14, 'bold'),
            fg=self.colors['accent_red'],
            bg=self.colors['bg_secondary']
        ).pack()
        
        self.computer_choice_display = tk.Label(
            computer_choice_frame,
            text="❓",
            font=('Arial', 80),
            bg=self.colors['bg_secondary']
        )
        self.computer_choice_display.pack(pady=20)
    
    def create_choice_buttons(self, parent):
        """Create the choice buttons"""
        button_frame = tk.Frame(parent, bg=self.colors['bg_primary'])
        button_frame.pack(pady=(0, 20))
        
        tk.Label(
            button_frame,
            text="Choose your weapon:",
            font=('Arial', 16, 'bold'),
            fg=self.colors['text_light'],
            bg=self.colors['bg_primary']
        ).pack(pady=(0, 15))
        
        choices_frame = tk.Frame(button_frame, bg=self.colors['bg_primary'])
        choices_frame.pack()
        
        # Rock button
        rock_btn = tk.Button(
            choices_frame,
            text="🪨\nROCK",
            font=('Arial', 16, 'bold'),
            width=8,
            height=3,
            bg=self.colors['accent_blue'],
            fg=self.colors['text_light'],
            activebackground=self.colors['button_hover'],
            activeforeground=self.colors['text_dark'],
            relief='raised',
            bd=3,
            command=lambda: self.play_round(Choice.ROCK)
        )
        rock_btn.pack(side='left', padx=15)
        
        # Paper button
        paper_btn = tk.Button(
            choices_frame,
            text="📄\nPAPER",
            font=('Arial', 16, 'bold'),
            width=8,
            height=3,
            bg=self.colors['accent_green'],
            fg=self.colors['text_light'],
            activebackground=self.colors['button_hover'],
            activeforeground=self.colors['text_dark'],
            relief='raised',
            bd=3,
            command=lambda: self.play_round(Choice.PAPER)
        )
        paper_btn.pack(side='left', padx=15)
        
        # Scissors button
        scissors_btn = tk.Button(
            choices_frame,
            text="✂️\nSCISSORS",
            font=('Arial', 16, 'bold'),
            width=8,
            height=3,
            bg=self.colors['accent_red'],
            fg=self.colors['text_light'],
            activebackground=self.colors['button_hover'],
            activeforeground=self.colors['text_dark'],
            relief='raised',
            bd=3,
            command=lambda: self.play_round(Choice.SCISSORS)
        )
        scissors_btn.pack(side='left', padx=15)
    
    def create_control_buttons(self, parent):
        """Create control buttons"""
        control_frame = tk.Frame(parent, bg=self.colors['bg_primary'])
        control_frame.pack(pady=(0, 10))
        
        # Stats button
        stats_btn = tk.Button(
            control_frame,
            text="📊 Statistics",
            font=('Arial', 12, 'bold'),
            bg=self.colors['accent_purple'],
            fg=self.colors['text_light'],
            activebackground=self.colors['button_hover'],
            activeforeground=self.colors['text_dark'],
            relief='raised',
            bd=2,
            command=self.show_statistics
        )
        stats_btn.pack(side='left', padx=10)
        
        # Reset button
        reset_btn = tk.Button(
            control_frame,
            text="🔄 Reset Game",
            font=('Arial', 12, 'bold'),
            bg=self.colors['accent_yellow'],
            fg=self.colors['text_dark'],
            activebackground=self.colors['button_hover'],
            activeforeground=self.colors['text_dark'],
            relief='raised',
            bd=2,
            command=self.reset_game
        )
        reset_btn.pack(side='left', padx=10)
        
        # Quit button
        quit_btn = tk.Button(
            control_frame,
            text="❌ Quit",
            font=('Arial', 12, 'bold'),
            bg=self.colors['accent_red'],
            fg=self.colors['text_light'],
            activebackground=self.colors['button_hover'],
            activeforeground=self.colors['text_dark'],
            relief='raised',
            bd=2,
            command=self.quit_game
        )
        quit_btn.pack(side='left', padx=10)
    
    def create_status_bar(self, parent):
        """Create status bar"""
        self.status_label = tk.Label(
            parent,
            text=f"Rounds played: {self.rounds_played} | Ready to play!",
            font=('Arial', 10),
            fg=self.colors['text_light'],
            bg=self.colors['bg_primary'],
            anchor='w'
        )
        self.status_label.pack(fill='x', pady=(10, 0))
    
    def get_choice_emoji(self, choice: Choice) -> str:
        """Get emoji representation of choice"""
        emoji_map = {
            Choice.ROCK: "🪨",
            Choice.PAPER: "📄",
            Choice.SCISSORS: "✂️"
        }
        return emoji_map[choice]
    
    def get_computer_choice(self) -> Choice:
        """Generate random computer choice"""
        return random.choice(list(Choice))
    
    def determine_winner(self, player_choice: Choice, computer_choice: Choice) -> GameResult:
        """Determine the winner of a round"""
        if player_choice == computer_choice:
            return GameResult.TIE
        elif self.winning_combinations[player_choice] == computer_choice:
            return GameResult.WIN
        else:
            return GameResult.LOSE
    
    def play_round(self, player_choice: Choice):
        """Play a single round"""
        # Show player choice immediately
        self.player_choice_display.config(text=self.get_choice_emoji(player_choice))
        self.computer_choice_display.config(text="🎲")
        self.result_label.config(text="Computer is\nthinking...", fg=self.colors['accent_yellow'])
        
        # Update display
        self.root.update()
        
        # Add suspense delay
        self.root.after(1000, lambda: self.complete_round(player_choice))
    
    def complete_round(self, player_choice: Choice):
        """Complete the round after suspense delay"""
        # Generate computer choice
        computer_choice = self.get_computer_choice()
        
        # Show computer choice
        self.computer_choice_display.config(text=self.get_choice_emoji(computer_choice))
        
        # Determine winner
        result = self.determine_winner(player_choice, computer_choice)
        
        # Update scores
        self.rounds_played += 1
        if result == GameResult.WIN:
            self.player_score += 1
            self.result_label.config(text="🎉 YOU WIN! 🎉", fg=self.colors['accent_green'])
        elif result == GameResult.LOSE:
            self.computer_score += 1
            self.result_label.config(text="💔 YOU LOSE! 💔", fg=self.colors['accent_red'])
        else:
            self.result_label.config(text="🤝 IT'S A TIE! 🤝", fg=self.colors['accent_blue'])
        
        # Update score display
        self.player_score_label.config(text=str(self.player_score))
        self.computer_score_label.config(text=str(self.computer_score))
        
        # Update status
        win_rate = (self.player_score / self.rounds_played) * 100 if self.rounds_played > 0 else 0
        self.status_label.config(
            text=f"Rounds: {self.rounds_played} | Wins: {self.player_score} | "
                 f"Losses: {self.computer_score} | Win Rate: {win_rate:.1f}%"
        )
    
    def show_statistics(self):
        """Show detailed statistics in a popup"""
        if self.rounds_played == 0:
            messagebox.showinfo("Statistics", "No games played yet!\nStart playing to see your stats.")
            return
        
        ties = self.rounds_played - self.player_score - self.computer_score
        win_rate = (self.player_score / self.rounds_played) * 100
        
        stats_text = f"""
🎮 GAME STATISTICS 🎮

Total Rounds: {self.rounds_played}
Wins: {self.player_score}
Losses: {self.computer_score}
Ties: {ties}
Win Rate: {win_rate:.1f}%

"""
        
        if self.player_score > self.computer_score:
            stats_text += "🏆 You're ahead! Keep it up!"
        elif self.computer_score > self.player_score:
            stats_text += "📉 Computer is ahead! Time for a comeback!"
        else:
            stats_text += "⚖️ It's tied! Next round is crucial!"
        
        messagebox.showinfo("Statistics", stats_text)
    
    def reset_game(self):
        """Reset the game to initial state"""
        if self.rounds_played > 0:
            response = messagebox.askyesno(
                "Reset Game", 
                "Are you sure you want to reset the game?\nAll progress will be lost!"
            )
            if not response:
                return
        
        self.player_score = 0
        self.computer_score = 0
        self.rounds_played = 0
        
        # Reset displays
        self.player_score_label.config(text="0")
        self.computer_score_label.config(text="0")
        self.player_choice_display.config(text="❓")
        self.computer_choice_display.config(text="❓")
        self.result_label.config(text="Make your choice!", fg=self.colors['accent_yellow'])
        self.status_label.config(text="Rounds played: 0 | Ready to play!")
        
        messagebox.showinfo("Game Reset", "🎮 Game has been reset! Good luck!")
    
    def quit_game(self):
        """Quit the game with confirmation"""
        if self.rounds_played > 0:
            # Show final stats before quitting
            ties = self.rounds_played - self.player_score - self.computer_score
            win_rate = (self.player_score / self.rounds_played) * 100
            
            final_message = f"""
🎯 FINAL RESULTS 🎯

Rounds Played: {self.rounds_played}
Wins: {self.player_score}
Losses: {self.computer_score}
Ties: {ties}
Final Win Rate: {win_rate:.1f}%

Thanks for playing! 👋
"""
            messagebox.showinfo("Final Results", final_message)
        
        self.root.quit()
    
    def run(self):
        """Start the GUI application"""
        # Show welcome message
        messagebox.showinfo(
            "Welcome!", 
            "🎮 Welcome to Rock Paper Scissors!\n\n"
            "🪨 Rock crushes Scissors\n"
            "📄 Paper covers Rock\n"
            "✂️ Scissors cuts Paper\n\n"
            "Click the buttons to make your choice!\n"
            "Good luck and have fun! 🎉"
        )
        
        self.root.mainloop()

def main():
    """Entry point for the GUI game"""
    try:
        game = RockPaperScissorsGUI()
        game.run()
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")

if __name__ == "__main__":
    main()
