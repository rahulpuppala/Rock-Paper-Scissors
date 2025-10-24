# Rock Paper Scissors Game 🎮

A fun and interactive implementation of the classic Rock Paper Scissors game in Python, available in CLI, desktop GUI, and web GUI versions!

## Features

### CLI Version (rock_paper_scissors.py)
- 🎯 Interactive command-line gameplay
- 📊 Score tracking and statistics
- 🎨 Colorful emojis and clean text interface
- 📈 Win rate calculation
- 🏆 Final results summary
- ❓ Built-in help system

### Web GUI Version (rock_paper_scissors_web.py) - **RECOMMENDED**
- 🌐 Modern web-based interface that works on any device
- 🎨 Stunning gradient backgrounds and vibrant colors
- 📱 Responsive design (mobile and desktop friendly)
- ⚡ Real-time gameplay with suspenseful animations
- 📊 Interactive statistics modal
- 🔄 Game reset functionality
- 🚀 Automatically opens in your browser

### Desktop GUI Version (rock_paper_scissors_gui.py)
- 🎮 Tkinter-based desktop application
- 🌈 Beautiful color scheme and animations
- 🖱️ Click-to-play button interface
- 📊 Real-time score display
- 🎲 Suspenseful computer choice reveal
- 📈 Statistics popup window
- ⚠️ Note: Requires tkinter (may not be available on all systems)

## Game Rules

- **Rock** 🪨 crushes **Scissors** ✂️
- **Paper** 📄 covers **Rock** 🪨
- **Scissors** ✂️ cuts **Paper** 📄

## How to Play

### CLI Version
1. Run the CLI game:
   ```bash
   python3 rock_paper_scissors.py
   ```

2. Enter your choice when prompted:
   - Type `rock`, `paper`, or `scissors` to make your move
   - Type `score` to see the current score
   - Type `stats` to view detailed statistics
   - Type `help` to see available commands
   - Type `quit` or `exit` to end the game

### Web GUI Version (Recommended)
1. Run the web game:
   ```bash
   python3 rock_paper_scissors_web.py
   ```

2. The game will automatically open in your browser at `http://localhost:8000`

3. Use the web interface:
   - Click the vibrant buttons (🪨 ROCK, 📄 PAPER, ✂️ SCISSORS) to make your choice
   - Enjoy the suspenseful computer choice reveal animation
   - View real-time scores and beautiful result displays
   - Click "📊 Statistics" to see detailed stats in a modal
   - Click "🔄 Reset Game" to start over
   - Close the browser tab or press Ctrl+C in terminal to quit

### Desktop GUI Version
1. Run the desktop GUI game:
   ```bash
   python3 rock_paper_scissors_gui.py
   ```

2. Use the desktop interface:
   - Click the colorful buttons to make your choice
   - View real-time scores and game results
   - Click "📊 Statistics" to see detailed stats
   - Click "🔄 Reset Game" to start over
   - Click "❌ Quit" to exit the game

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only standard library)
- Web browser for the web GUI version (recommended)
- tkinter (included with most Python installations) for desktop GUI version

## Installation

1. Clone or download the game files
2. Navigate to the project directory
3. Choose your preferred version:
   - For CLI: `python3 rock_paper_scissors.py`
   - For Web GUI: `python3 rock_paper_scissors_web.py` (recommended)
   - For Desktop GUI: `python3 rock_paper_scissors_gui.py`

## Example Gameplay

```
==================================================
🎮 WELCOME TO ROCK PAPER SCISSORS! 🎮
==================================================

Your choice (rock/paper/scissors): rock

==============================
You chose: ROCK 🪨
Computer chose: SCISSORS ✂️
==============================
🎉 YOU WIN THIS ROUND! 🎉

📊 CURRENT SCORE 📊
You: 1
Computer: 0
Rounds played: 1
```

## Game Files

- `rock_paper_scissors.py` - CLI version with text-based interface
- `rock_paper_scissors_web.py` - Web GUI version with modern interface (recommended)
- `rock_paper_scissors_gui.py` - Desktop GUI version with tkinter
- `requirements.txt` - Dependencies (none required)
- `README.md` - This documentation

## CLI Commands

- `rock`, `paper`, `scissors` - Make your game choice
- `score` - Display current score
- `stats` - Show detailed game statistics
- `help` - Display help information
- `quit`/`exit` - End the game

## GUI Features

### Web Version
- Modern web interface with gradient backgrounds
- Responsive design (works on mobile and desktop)
- Suspenseful animations and transitions
- Interactive statistics modal
- Real-time score tracking
- Automatic browser opening

### Desktop Version
- Native desktop application
- Click buttons to make choices
- Real-time score tracking
- Statistics popup windows
- Game reset functionality

Enjoy playing both versions! 🎉
