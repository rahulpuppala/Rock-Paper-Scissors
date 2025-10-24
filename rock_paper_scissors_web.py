#!/usr/bin/env python3
"""
Rock Paper Scissors Web GUI Game
A vibrant web-based implementation using Python HTTP server
"""

import http.server
import socketserver
import json
import urllib.parse
import random
import webbrowser
import threading
import time
from enum import Enum
from typing import Dict, Any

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

class GameState:
    """Game state management"""
    def __init__(self):
        self.player_score = 0
        self.computer_score = 0
        self.rounds_played = 0
        self.last_player_choice = None
        self.last_computer_choice = None
        self.last_result = None
        
        # Game rules: what beats what
        self.winning_combinations = {
            Choice.ROCK: Choice.SCISSORS,
            Choice.PAPER: Choice.ROCK,
            Choice.SCISSORS: Choice.PAPER
        }
    
    def play_round(self, player_choice_str: str) -> Dict[str, Any]:
        """Play a round and return the result"""
        try:
            player_choice = Choice(player_choice_str.lower())
        except ValueError:
            return {"error": "Invalid choice"}
        
        computer_choice = random.choice(list(Choice))
        result = self.determine_winner(player_choice, computer_choice)
        
        # Update game state
        self.rounds_played += 1
        if result == GameResult.WIN:
            self.player_score += 1
        elif result == GameResult.LOSE:
            self.computer_score += 1
        
        self.last_player_choice = player_choice
        self.last_computer_choice = computer_choice
        self.last_result = result
        
        return {
            "player_choice": player_choice.value,
            "computer_choice": computer_choice.value,
            "result": result.value,
            "player_score": self.player_score,
            "computer_score": self.computer_score,
            "rounds_played": self.rounds_played
        }
    
    def determine_winner(self, player_choice: Choice, computer_choice: Choice) -> GameResult:
        """Determine the winner of a round"""
        if player_choice == computer_choice:
            return GameResult.TIE
        elif self.winning_combinations[player_choice] == computer_choice:
            return GameResult.WIN
        else:
            return GameResult.LOSE
    
    def get_stats(self) -> Dict[str, Any]:
        """Get game statistics"""
        ties = self.rounds_played - self.player_score - self.computer_score
        win_rate = (self.player_score / self.rounds_played * 100) if self.rounds_played > 0 else 0
        
        return {
            "rounds_played": self.rounds_played,
            "player_score": self.player_score,
            "computer_score": self.computer_score,
            "ties": ties,
            "win_rate": round(win_rate, 1)
        }
    
    def reset(self):
        """Reset the game state"""
        self.player_score = 0
        self.computer_score = 0
        self.rounds_played = 0
        self.last_player_choice = None
        self.last_computer_choice = None
        self.last_result = None

# Global game state
game_state = GameState()

class GameHandler(http.server.SimpleHTTPRequestHandler):
    """Custom HTTP request handler for the game"""
    
    def do_GET(self):
        """Handle GET requests"""
        if self.path == '/' or self.path == '/index.html':
            self.serve_index()
        elif self.path == '/style.css':
            self.serve_css()
        elif self.path == '/script.js':
            self.serve_js()
        elif self.path.startswith('/api/'):
            self.handle_api_get()
        else:
            self.send_error(404)
    
    def do_POST(self):
        """Handle POST requests"""
        if self.path.startswith('/api/'):
            self.handle_api_post()
        else:
            self.send_error(404)
    
    def serve_index(self):
        """Serve the main HTML page"""
        html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🎮 Rock Paper Scissors - Fun Edition!</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="container">
        <header>
            <h1>🎮 ROCK PAPER SCISSORS 🎮</h1>
            <p class="subtitle">Choose your weapon and battle the computer!</p>
        </header>
        
        <div class="score-board">
            <div class="score-section player">
                <h3>👤 YOU</h3>
                <div class="score" id="player-score">0</div>
            </div>
            <div class="vs">VS</div>
            <div class="score-section computer">
                <h3>🤖 COMPUTER</h3>
                <div class="score" id="computer-score">0</div>
            </div>
        </div>
        
        <div class="game-area">
            <div class="choice-display">
                <div class="player-choice">
                    <h4>Your Choice</h4>
                    <div class="choice-emoji" id="player-choice">❓</div>
                </div>
                <div class="result-display">
                    <div class="result-text" id="result-text">Make your choice!</div>
                </div>
                <div class="computer-choice">
                    <h4>Computer Choice</h4>
                    <div class="choice-emoji" id="computer-choice">❓</div>
                </div>
            </div>
        </div>
        
        <div class="controls">
            <h3>Choose your weapon:</h3>
            <div class="choice-buttons">
                <button class="choice-btn rock" onclick="playRound('rock')">
                    🪨<br>ROCK
                </button>
                <button class="choice-btn paper" onclick="playRound('paper')">
                    📄<br>PAPER
                </button>
                <button class="choice-btn scissors" onclick="playRound('scissors')">
                    ✂️<br>SCISSORS
                </button>
            </div>
        </div>
        
        <div class="action-buttons">
            <button class="action-btn stats" onclick="showStats()">📊 Statistics</button>
            <button class="action-btn reset" onclick="resetGame()">🔄 Reset Game</button>
        </div>
        
        <div class="status-bar">
            <span id="status-text">Rounds played: 0 | Ready to play!</span>
        </div>
    </div>
    
    <div id="stats-modal" class="modal">
        <div class="modal-content">
            <span class="close" onclick="closeStats()">&times;</span>
            <h2>📊 Game Statistics</h2>
            <div id="stats-content"></div>
        </div>
    </div>
    
    <script src="script.js"></script>
</body>
</html>"""
        
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(html_content.encode())
    
    def serve_css(self):
        """Serve the CSS styles"""
        css_content = """* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Arial', sans-serif;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    min-height: 100vh;
    color: #ffffff;
}

.container {
    max-width: 1000px;
    margin: 0 auto;
    padding: 20px;
}

header {
    text-align: center;
    margin-bottom: 30px;
}

header h1 {
    font-size: 3em;
    margin-bottom: 10px;
    text-shadow: 3px 3px 6px rgba(0,0,0,0.8);
    color: #ffffff;
    font-weight: bold;
}

.subtitle {
    font-size: 1.2em;
    color: #f8f9fa;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.7);
    font-weight: 500;
}

.score-board {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: rgba(255,255,255,0.15);
    border-radius: 20px;
    padding: 20px;
    margin-bottom: 30px;
    backdrop-filter: blur(10px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.2);
    border: 1px solid rgba(255,255,255,0.2);
}

.score-section {
    text-align: center;
    flex: 1;
}

.score-section h3 {
    font-size: 1.2em;
    margin-bottom: 10px;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.8);
    font-weight: bold;
}

.score {
    font-size: 3em;
    font-weight: bold;
    text-shadow: 3px 3px 6px rgba(0,0,0,0.8);
}

.player .score {
    color: #2ecc71;
}

.computer .score {
    color: #e74c3c;
}

.vs {
    font-size: 2em;
    font-weight: bold;
    color: #ffd700;
    text-shadow: 3px 3px 6px rgba(0,0,0,0.8);
}

.game-area {
    background: rgba(255,255,255,0.15);
    border-radius: 20px;
    padding: 30px;
    margin-bottom: 30px;
    backdrop-filter: blur(10px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.2);
    border: 1px solid rgba(255,255,255,0.2);
}

.choice-display {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.player-choice, .computer-choice {
    text-align: center;
    flex: 1;
}

.player-choice h4 {
    color: #00ff88;
    margin-bottom: 15px;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.8);
    font-weight: bold;
}

.computer-choice h4 {
    color: #ff4757;
    margin-bottom: 15px;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.8);
    font-weight: bold;
}

.choice-emoji {
    font-size: 5em;
    margin: 20px 0;
}

.result-display {
    flex: 1;
    text-align: center;
    padding: 0 20px;
}

.result-text {
    font-size: 1.5em;
    font-weight: bold;
    padding: 20px;
    border-radius: 15px;
    background: rgba(255,255,255,0.2);
    backdrop-filter: blur(5px);
    color: #ffffff;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.8);
    border: 1px solid rgba(255,255,255,0.3);
}

.controls {
    text-align: center;
    margin-bottom: 30px;
}

.controls h3 {
    margin-bottom: 20px;
    font-size: 1.5em;
    color: #ffffff;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.8);
    font-weight: bold;
}

.choice-buttons {
    display: flex;
    justify-content: center;
    gap: 20px;
    flex-wrap: wrap;
}

.choice-btn {
    font-size: 1.2em;
    font-weight: bold;
    padding: 20px 30px;
    border: none;
    border-radius: 15px;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(0,0,0,0.3);
    color: #ffffff;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.8);
    min-width: 120px;
    border: 2px solid rgba(255,255,255,0.3);
}

.choice-btn:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 25px rgba(0,0,0,0.3);
}

.choice-btn:active {
    transform: translateY(-2px);
}

.choice-btn.rock {
    background: linear-gradient(45deg, #3498db, #2980b9);
}

.choice-btn.paper {
    background: linear-gradient(45deg, #2ecc71, #27ae60);
}

.choice-btn.scissors {
    background: linear-gradient(45deg, #e74c3c, #c0392b);
}

.action-buttons {
    display: flex;
    justify-content: center;
    gap: 15px;
    margin-bottom: 20px;
    flex-wrap: wrap;
}

.action-btn {
    padding: 12px 24px;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(0,0,0,0.3);
    color: #ffffff;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.8);
    border: 2px solid rgba(255,255,255,0.3);
}

.action-btn:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(0,0,0,0.3);
}

.action-btn.stats {
    background: linear-gradient(45deg, #9b59b6, #8e44ad);
}

.action-btn.reset {
    background: linear-gradient(45deg, #f39c12, #e67e22);
}

.status-bar {
    text-align: center;
    background: rgba(255,255,255,0.2);
    padding: 15px;
    border-radius: 10px;
    backdrop-filter: blur(10px);
    color: #ffffff;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.8);
    font-weight: 500;
    border: 1px solid rgba(255,255,255,0.3);
}

.modal {
    display: none;
    position: fixed;
    z-index: 1000;
    left: 0;
    top: 0;
    width: 100%;
    height: 100%;
    background-color: rgba(0,0,0,0.5);
    backdrop-filter: blur(5px);
}

.modal-content {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    margin: 10% auto;
    padding: 30px;
    border-radius: 20px;
    width: 80%;
    max-width: 500px;
    box-shadow: 0 20px 40px rgba(0,0,0,0.3);
    color: white;
    position: relative;
}

.close {
    color: #aaa;
    float: right;
    font-size: 28px;
    font-weight: bold;
    cursor: pointer;
    position: absolute;
    right: 20px;
    top: 15px;
}

.close:hover {
    color: white;
}

#stats-content {
    margin-top: 20px;
    font-size: 1.1em;
    line-height: 1.6;
}

.win { 
    color: #ffffff; 
    text-shadow: 2px 2px 4px rgba(0,0,0,0.8);
    background: linear-gradient(45deg, rgba(46, 204, 113, 0.3), rgba(39, 174, 96, 0.3));
    border-left: 4px solid #00ff88;
}
.lose { 
    color: #ffffff; 
    text-shadow: 2px 2px 4px rgba(0,0,0,0.8);
    background: linear-gradient(45deg, rgba(231, 76, 60, 0.3), rgba(192, 57, 43, 0.3));
    border-left: 4px solid #ff4757;
}
.tie { 
    color: #ffffff; 
    text-shadow: 2px 2px 4px rgba(0,0,0,0.8);
    background: linear-gradient(45deg, rgba(52, 152, 219, 0.3), rgba(41, 128, 185, 0.3));
    border-left: 4px solid #70a1ff;
}

.thinking {
    animation: pulse 1s infinite;
}

@keyframes pulse {
    0% { opacity: 1; }
    50% { opacity: 0.5; }
    100% { opacity: 1; }
}

@media (max-width: 768px) {
    .container {
        padding: 10px;
    }
    
    header h1 {
        font-size: 2em;
    }
    
    .choice-display {
        flex-direction: column;
        gap: 20px;
    }
    
    .choice-buttons {
        flex-direction: column;
        align-items: center;
    }
    
    .choice-btn {
        width: 200px;
    }
}"""
        
        self.send_response(200)
        self.send_header('Content-type', 'text/css')
        self.end_headers()
        self.wfile.write(css_content.encode())
    
    def serve_js(self):
        """Serve the JavaScript code"""
        js_content = """let isPlaying = false;

async function playRound(choice) {
    if (isPlaying) return;
    
    isPlaying = true;
    
    // Show player choice immediately
    const playerChoiceEmoji = {
        'rock': '🪨',
        'paper': '📄',
        'scissors': '✂️'
    };
    
    document.getElementById('player-choice').textContent = playerChoiceEmoji[choice];
    document.getElementById('computer-choice').textContent = '🎲';
    document.getElementById('result-text').textContent = 'Computer is thinking...';
    document.getElementById('result-text').className = 'result-text thinking';
    
    // Add suspense delay
    await new Promise(resolve => setTimeout(resolve, 1500));
    
    try {
        const response = await fetch('/api/play', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ choice: choice })
        });
        
        const result = await response.json();
        
        if (result.error) {
            alert('Error: ' + result.error);
            return;
        }
        
        // Update display
        const computerChoiceEmoji = {
            'rock': '🪨',
            'paper': '📄',
            'scissors': '✂️'
        };
        
        document.getElementById('computer-choice').textContent = computerChoiceEmoji[result.computer_choice];
        
        // Update result text
        const resultText = document.getElementById('result-text');
        resultText.className = 'result-text';
        
        if (result.result === 'win') {
            resultText.textContent = '🎉 YOU WIN! 🎉';
            resultText.classList.add('win');
        } else if (result.result === 'lose') {
            resultText.textContent = '💔 YOU LOSE! 💔';
            resultText.classList.add('lose');
        } else {
            resultText.textContent = '🤝 IT\\'S A TIE! 🤝';
            resultText.classList.add('tie');
        }
        
        // Update scores
        document.getElementById('player-score').textContent = result.player_score;
        document.getElementById('computer-score').textContent = result.computer_score;
        
        // Update status
        const ties = result.rounds_played - result.player_score - result.computer_score;
        const winRate = result.rounds_played > 0 ? (result.player_score / result.rounds_played * 100).toFixed(1) : 0;
        
        document.getElementById('status-text').textContent = 
            `Rounds: ${result.rounds_played} | Wins: ${result.player_score} | Losses: ${result.computer_score} | Win Rate: ${winRate}%`;
        
    } catch (error) {
        console.error('Error:', error);
        alert('Failed to play round. Please try again.');
    }
    
    isPlaying = false;
}

async function showStats() {
    try {
        const response = await fetch('/api/stats');
        const stats = await response.json();
        
        if (stats.rounds_played === 0) {
            alert('No games played yet!\\nStart playing to see your stats.');
            return;
        }
        
        const statsContent = document.getElementById('stats-content');
        let statusMessage = '';
        
        if (stats.player_score > stats.computer_score) {
            statusMessage = '🏆 You\\'re ahead! Keep it up!';
        } else if (stats.computer_score > stats.player_score) {
            statusMessage = '📉 Computer is ahead! Time for a comeback!';
        } else {
            statusMessage = '⚖️ It\\'s tied! Next round is crucial!';
        }
        
        statsContent.innerHTML = `
            <p><strong>Total Rounds:</strong> ${stats.rounds_played}</p>
            <p><strong>Wins:</strong> ${stats.player_score}</p>
            <p><strong>Losses:</strong> ${stats.computer_score}</p>
            <p><strong>Ties:</strong> ${stats.ties}</p>
            <p><strong>Win Rate:</strong> ${stats.win_rate}%</p>
            <br>
            <p style="font-size: 1.2em; text-align: center;">${statusMessage}</p>
        `;
        
        document.getElementById('stats-modal').style.display = 'block';
        
    } catch (error) {
        console.error('Error:', error);
        alert('Failed to load statistics.');
    }
}

function closeStats() {
    document.getElementById('stats-modal').style.display = 'none';
}

async function resetGame() {
    const confirmed = confirm('Are you sure you want to reset the game?\\nAll progress will be lost!');
    if (!confirmed) return;
    
    try {
        const response = await fetch('/api/reset', { method: 'POST' });
        const result = await response.json();
        
        if (result.success) {
            // Reset display
            document.getElementById('player-score').textContent = '0';
            document.getElementById('computer-score').textContent = '0';
            document.getElementById('player-choice').textContent = '❓';
            document.getElementById('computer-choice').textContent = '❓';
            document.getElementById('result-text').textContent = 'Make your choice!';
            document.getElementById('result-text').className = 'result-text';
            document.getElementById('status-text').textContent = 'Rounds played: 0 | Ready to play!';
            
            alert('🎮 Game has been reset! Good luck!');
        }
        
    } catch (error) {
        console.error('Error:', error);
        alert('Failed to reset game.');
    }
}

// Close modal when clicking outside of it
window.onclick = function(event) {
    const modal = document.getElementById('stats-modal');
    if (event.target === modal) {
        modal.style.display = 'none';
    }
}

// Show welcome message when page loads
window.onload = function() {
    alert('🎮 Welcome to Rock Paper Scissors!\\n\\n🪨 Rock crushes Scissors\\n📄 Paper covers Rock\\n✂️ Scissors cuts Paper\\n\\nClick the buttons to make your choice!\\nGood luck and have fun! 🎉');
};"""
        
        self.send_response(200)
        self.send_header('Content-type', 'application/javascript')
        self.end_headers()
        self.wfile.write(js_content.encode())
    
    def handle_api_get(self):
        """Handle API GET requests"""
        if self.path == '/api/stats':
            stats = game_state.get_stats()
            self.send_json_response(stats)
        else:
            self.send_error(404)
    
    def handle_api_post(self):
        """Handle API POST requests"""
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        
        try:
            data = json.loads(post_data.decode('utf-8'))
        except json.JSONDecodeError:
            self.send_error(400)
            return
        
        if self.path == '/api/play':
            if 'choice' not in data:
                self.send_json_response({"error": "Missing choice"})
                return
            
            result = game_state.play_round(data['choice'])
            self.send_json_response(result)
            
        elif self.path == '/api/reset':
            game_state.reset()
            self.send_json_response({"success": True})
            
        else:
            self.send_error(404)
    
    def send_json_response(self, data):
        """Send a JSON response"""
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

def start_server(port=8000):
    """Start the HTTP server"""
    handler = GameHandler
    
    try:
        with socketserver.TCPServer(("", port), handler) as httpd:
            print(f"🎮 Rock Paper Scissors Web Game Server")
            print(f"🌐 Server running at: http://localhost:{port}")
            print(f"🚀 Opening game in your browser...")
            print(f"📝 Press Ctrl+C to stop the server")
            
            # Open browser after a short delay
            def open_browser():
                time.sleep(1)
                webbrowser.open(f'http://localhost:{port}')
            
            browser_thread = threading.Thread(target=open_browser)
            browser_thread.daemon = True
            browser_thread.start()
            
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print(f"\n👋 Server stopped. Thanks for playing!")
    except OSError as e:
        if e.errno == 48:  # Address already in use
            print(f"❌ Port {port} is already in use. Trying port {port + 1}...")
            start_server(port + 1)
        else:
            print(f"❌ Error starting server: {e}")

def main():
    """Entry point for the web game"""
    start_server()

if __name__ == "__main__":
    main()
