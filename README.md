# Rock Paper Scissors Game 🎮

A fun and interactive implementation of the classic Rock Paper Scissors game, available in CLI (Python), desktop GUI (Python), and web versions (HTML/CSS/JS)!

## Features

### CLI Version (rock_paper_scissors.py)
- 🎯 Interactive command-line gameplay
- 📊 Score tracking and statistics
- 🎨 Colorful emojis and clean text interface
- 📈 Win rate calculation
- 🏆 Final results summary
- ❓ Built-in help system

### Static Web Version (index.html) - **RECOMMENDED FOR DEPLOYMENT**
- 🌐 Pure HTML/CSS/JavaScript - works on any web server
- 🚀 **Netlify-ready** - deploy instantly to the web
- 🎨 Stunning gradient backgrounds and vibrant colors
- 📱 Responsive design (mobile and desktop friendly)
- ⚡ Real-time gameplay with suspenseful animations
- 📊 Interactive statistics modal
- 🔄 Game reset functionality
- 🎮 Welcome modal with game instructions

### Python Web Server Version (rock_paper_scissors_web.py)
- 🌐 Python HTTP server implementation
- 🎨 Same beautiful interface as static version
- 🖥️ Great for local development and testing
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

### Static Web Version (Recommended for Deployment)
1. **For Netlify Deployment:**
   - Push your code to GitHub
   - Connect your GitHub repo to Netlify
   - Deploy automatically! 🚀

2. **For Local Testing:**
   - Open `index.html` in your browser, or
   - Run a local server: `python3 -m http.server 8000`
   - Visit `http://localhost:8000`

3. **Game Features:**
   - Click the vibrant buttons (🪨 ROCK, 📄 PAPER, ✂️ SCISSORS) to make your choice
   - Enjoy the suspenseful computer choice reveal animation
   - View real-time scores and beautiful result displays
   - Click "📊 Statistics" to see detailed stats in a modal
   - Click "🔄 Reset Game" to start over

### Python Web Server Version
1. Run the Python web server:
   ```bash
   python3 rock_paper_scissors_web.py
   ```

2. The game will automatically open in your browser at `http://localhost:8000`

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
- Web browser for the static web version (recommended)
- Python 3.6+ for CLI and Python web server versions
- tkinter (included with most Python installations) for desktop GUI version

## Installation

1. Clone or download the game files
2. Navigate to the project directory
3. Choose your preferred version:
   - For Static Web: Open `index.html` in browser (recommended for deployment)
   - For CLI: `python3 rock_paper_scissors.py`
   - For Python Web Server: `python3 rock_paper_scissors_web.py`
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

### Web Version (Netlify-Ready)
- `index.html` - Main HTML file for static web deployment
- `style.css` - CSS styles for beautiful interface
- `script.js` - JavaScript game logic
- `netlify.toml` - Netlify deployment configuration
- `_redirects` - Netlify redirect rules

### Python Versions
- `rock_paper_scissors.py` - CLI version with text-based interface
- `rock_paper_scissors_web.py` - Python web server version
- `rock_paper_scissors_gui.py` - Desktop GUI version with tkinter

### Documentation
- `requirements.txt` - Dependencies (none required for web version)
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

## 🚀 Netlify Deployment

This project is ready for instant deployment on Netlify:

1. **Push to GitHub** (already done!)
2. **Connect to Netlify:**
   - Go to [netlify.com](https://netlify.com)
   - Click "New site from Git"
   - Connect your GitHub account
   - Select this repository
   - Deploy! (No build settings needed)

3. **Automatic Deployment:**
   - Every push to main branch auto-deploys
   - Get a custom URL like `https://your-rps-game.netlify.app`
   - Share with friends and family!

### Deployment Features
- ✅ Zero configuration needed
- ✅ Automatic HTTPS
- ✅ Global CDN
- ✅ Mobile-friendly
- ✅ Fast loading

Enjoy playing all versions! 🎉
