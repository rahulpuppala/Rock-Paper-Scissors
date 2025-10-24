#!/usr/bin/env python3
"""
Rock Paper Scissors CLI Game
A fun text-based implementation of the classic game
"""

import random
import sys
from enum import Enum
from typing import Optional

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

class RockPaperScissorsGame:
    """Main game class for Rock Paper Scissors"""
    
    def __init__(self):
        self.player_score = 0
        self.computer_score = 0
        self.rounds_played = 0
        
        # Game rules: what beats what
        self.winning_combinations = {
            Choice.ROCK: Choice.SCISSORS,
            Choice.PAPER: Choice.ROCK,
            Choice.SCISSORS: Choice.PAPER
        }
    
    def display_welcome(self):
        """Display welcome message and game rules"""
        print("=" * 50)
        print("🎮 WELCOME TO ROCK PAPER SCISSORS! 🎮")
        print("=" * 50)
        print("\nGame Rules:")
        print("• Rock crushes Scissors")
        print("• Paper covers Rock")
        print("• Scissors cuts Paper")
        print("\nCommands:")
        print("• Type 'rock', 'paper', or 'scissors' to play")
        print("• Type 'score' to see current score")
        print("• Type 'stats' to see game statistics")
        print("• Type 'quit' or 'exit' to end the game")
        print("=" * 50)
    
    def get_player_choice(self) -> Optional[Choice]:
        """Get and validate player's choice"""
        while True:
            user_input = input("\nYour choice (rock/paper/scissors): ").lower().strip()
            
            # Handle special commands
            if user_input in ['quit', 'exit', 'q']:
                return None
            elif user_input == 'score':
                self.display_score()
                continue
            elif user_input == 'stats':
                self.display_stats()
                continue
            elif user_input in ['help', 'h']:
                self.display_help()
                continue
            
            # Validate game choice
            try:
                return Choice(user_input)
            except ValueError:
                print(f"❌ Invalid choice: '{user_input}'")
                print("Please choose: rock, paper, or scissors")
    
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
    
    def display_round_result(self, player_choice: Choice, computer_choice: Choice, result: GameResult):
        """Display the result of a single round"""
        print(f"\n{'='*30}")
        print(f"You chose: {player_choice.value.upper()} {self.get_emoji(player_choice)}")
        print(f"Computer chose: {computer_choice.value.upper()} {self.get_emoji(computer_choice)}")
        print(f"{'='*30}")
        
        if result == GameResult.WIN:
            print("🎉 YOU WIN THIS ROUND! 🎉")
        elif result == GameResult.LOSE:
            print("💔 YOU LOSE THIS ROUND! 💔")
        else:
            print("🤝 IT'S A TIE! 🤝")
    
    def get_emoji(self, choice: Choice) -> str:
        """Get emoji representation of choice"""
        emoji_map = {
            Choice.ROCK: "🪨",
            Choice.PAPER: "📄",
            Choice.SCISSORS: "✂️"
        }
        return emoji_map[choice]
    
    def update_score(self, result: GameResult):
        """Update game scores"""
        self.rounds_played += 1
        if result == GameResult.WIN:
            self.player_score += 1
        elif result == GameResult.LOSE:
            self.computer_score += 1
    
    def display_score(self):
        """Display current score"""
        print(f"\n📊 CURRENT SCORE 📊")
        print(f"You: {self.player_score}")
        print(f"Computer: {self.computer_score}")
        print(f"Rounds played: {self.rounds_played}")
    
    def display_stats(self):
        """Display detailed game statistics"""
        if self.rounds_played == 0:
            print("\n📈 No games played yet!")
            return
        
        win_rate = (self.player_score / self.rounds_played) * 100
        tie_count = self.rounds_played - self.player_score - self.computer_score
        
        print(f"\n📈 GAME STATISTICS 📈")
        print(f"Total rounds: {self.rounds_played}")
        print(f"Wins: {self.player_score}")
        print(f"Losses: {self.computer_score}")
        print(f"Ties: {tie_count}")
        print(f"Win rate: {win_rate:.1f}%")
        
        if self.player_score > self.computer_score:
            print("🏆 You're ahead!")
        elif self.computer_score > self.player_score:
            print("📉 Computer is ahead!")
        else:
            print("⚖️ It's tied!")
    
    def display_help(self):
        """Display help information"""
        print(f"\n❓ HELP ❓")
        print("Available commands:")
        print("• rock, paper, scissors - Make your choice")
        print("• score - Show current score")
        print("• stats - Show detailed statistics")
        print("• help - Show this help message")
        print("• quit/exit - End the game")
    
    def display_final_results(self):
        """Display final game results"""
        print(f"\n{'='*40}")
        print("🎯 FINAL RESULTS 🎯")
        print(f"{'='*40}")
        self.display_stats()
        
        if self.player_score > self.computer_score:
            print("\n🎊 CONGRATULATIONS! YOU WON OVERALL! 🎊")
        elif self.computer_score > self.player_score:
            print("\n🤖 Computer wins overall! Better luck next time!")
        else:
            print("\n🤝 Overall tie! Great game!")
        
        print("\nThanks for playing Rock Paper Scissors!")
        print("Come back anytime for another round! 👋")
    
    def play(self):
        """Main game loop"""
        self.display_welcome()
        
        try:
            while True:
                player_choice = self.get_player_choice()
                
                # Check if player wants to quit
                if player_choice is None:
                    break
                
                # Generate computer choice
                computer_choice = self.get_computer_choice()
                
                # Determine winner
                result = self.determine_winner(player_choice, computer_choice)
                
                # Display results
                self.display_round_result(player_choice, computer_choice, result)
                
                # Update scores
                self.update_score(result)
                
                # Show current score after each round
                self.display_score()
        
        except KeyboardInterrupt:
            print("\n\n👋 Game interrupted by user!")
        
        finally:
            if self.rounds_played > 0:
                self.display_final_results()
            else:
                print("\n👋 Thanks for checking out Rock Paper Scissors!")

def main():
    """Entry point for the game"""
    game = RockPaperScissorsGame()
    game.play()

if __name__ == "__main__":
    main()
