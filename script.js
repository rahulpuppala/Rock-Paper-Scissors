// Game state
let gameState = {
    playerScore: 0,
    computerScore: 0,
    roundsPlayed: 0,
    lastPlayerChoice: null,
    lastComputerChoice: null,
    lastResult: null
};

// Game choices
const choices = ['rock', 'paper', 'scissors'];

// Choice emojis
const choiceEmojis = {
    'rock': '🪨',
    'paper': '📄',
    'scissors': '✂️'
};

// Game rules: what beats what
const winningCombinations = {
    'rock': 'scissors',
    'paper': 'rock',
    'scissors': 'paper'
};

let isPlaying = false;

// Initialize game
function initGame() {
    updateDisplay();
    showWelcome();
}

// Show welcome modal
function showWelcome() {
    document.getElementById('welcome-modal').style.display = 'block';
}

// Close welcome modal
function closeWelcome() {
    document.getElementById('welcome-modal').style.display = 'none';
}

// Play a round
async function playRound(playerChoice) {
    if (isPlaying) return;
    
    isPlaying = true;
    
    // Show player choice immediately
    document.getElementById('player-choice').textContent = choiceEmojis[playerChoice];
    document.getElementById('computer-choice').textContent = '🎲';
    document.getElementById('result-text').textContent = 'Computer is thinking...';
    document.getElementById('result-text').className = 'result-text thinking';
    
    // Add suspense delay
    await new Promise(resolve => setTimeout(resolve, 1500));
    
    // Generate computer choice
    const computerChoice = choices[Math.floor(Math.random() * choices.length)];
    
    // Determine winner
    const result = determineWinner(playerChoice, computerChoice);
    
    // Update game state
    gameState.roundsPlayed++;
    gameState.lastPlayerChoice = playerChoice;
    gameState.lastComputerChoice = computerChoice;
    gameState.lastResult = result;
    
    if (result === 'win') {
        gameState.playerScore++;
    } else if (result === 'lose') {
        gameState.computerScore++;
    }
    
    // Update display
    displayResult(computerChoice, result);
    updateDisplay();
    
    isPlaying = false;
}

// Determine winner
function determineWinner(playerChoice, computerChoice) {
    if (playerChoice === computerChoice) {
        return 'tie';
    } else if (winningCombinations[playerChoice] === computerChoice) {
        return 'win';
    } else {
        return 'lose';
    }
}

// Display round result
function displayResult(computerChoice, result) {
    // Show computer choice
    document.getElementById('computer-choice').textContent = choiceEmojis[computerChoice];
    
    // Update result text
    const resultText = document.getElementById('result-text');
    resultText.className = 'result-text';
    
    if (result === 'win') {
        resultText.textContent = '🎉 YOU WIN! 🎉';
        resultText.classList.add('win');
    } else if (result === 'lose') {
        resultText.textContent = '💔 YOU LOSE! 💔';
        resultText.classList.add('lose');
    } else {
        resultText.textContent = '🤝 IT\'S A TIE! 🤝';
        resultText.classList.add('tie');
    }
}

// Update display
function updateDisplay() {
    // Update scores
    document.getElementById('player-score').textContent = gameState.playerScore;
    document.getElementById('computer-score').textContent = gameState.computerScore;
    
    // Update status
    const ties = gameState.roundsPlayed - gameState.playerScore - gameState.computerScore;
    const winRate = gameState.roundsPlayed > 0 ? (gameState.playerScore / gameState.roundsPlayed * 100).toFixed(1) : 0;
    
    document.getElementById('status-text').textContent = 
        `Rounds: ${gameState.roundsPlayed} | Wins: ${gameState.playerScore} | Losses: ${gameState.computerScore} | Win Rate: ${winRate}%`;
}

// Show statistics
function showStats() {
    if (gameState.roundsPlayed === 0) {
        alert('No games played yet!\nStart playing to see your stats.');
        return;
    }
    
    const ties = gameState.roundsPlayed - gameState.playerScore - gameState.computerScore;
    const winRate = (gameState.playerScore / gameState.roundsPlayed * 100).toFixed(1);
    
    let statusMessage = '';
    if (gameState.playerScore > gameState.computerScore) {
        statusMessage = '🏆 You\'re ahead! Keep it up!';
    } else if (gameState.computerScore > gameState.playerScore) {
        statusMessage = '📉 Computer is ahead! Time for a comeback!';
    } else {
        statusMessage = '⚖️ It\'s tied! Next round is crucial!';
    }
    
    const statsContent = document.getElementById('stats-content');
    statsContent.innerHTML = `
        <p><strong>Total Rounds:</strong> ${gameState.roundsPlayed}</p>
        <p><strong>Wins:</strong> ${gameState.playerScore}</p>
        <p><strong>Losses:</strong> ${gameState.computerScore}</p>
        <p><strong>Ties:</strong> ${ties}</p>
        <p><strong>Win Rate:</strong> ${winRate}%</p>
        <br>
        <p style="font-size: 1.2em; text-align: center;">${statusMessage}</p>
    `;
    
    document.getElementById('stats-modal').style.display = 'block';
}

// Close statistics modal
function closeStats() {
    document.getElementById('stats-modal').style.display = 'none';
}

// Reset game
function resetGame() {
    if (gameState.roundsPlayed > 0) {
        const confirmed = confirm('Are you sure you want to reset the game?\nAll progress will be lost!');
        if (!confirmed) return;
    }
    
    // Reset game state
    gameState = {
        playerScore: 0,
        computerScore: 0,
        roundsPlayed: 0,
        lastPlayerChoice: null,
        lastComputerChoice: null,
        lastResult: null
    };
    
    // Reset display
    document.getElementById('player-choice').textContent = '❓';
    document.getElementById('computer-choice').textContent = '❓';
    document.getElementById('result-text').textContent = 'Make your choice!';
    document.getElementById('result-text').className = 'result-text';
    
    updateDisplay();
    
    alert('🎮 Game has been reset! Good luck!');
}

// Close modal when clicking outside of it
window.onclick = function(event) {
    const statsModal = document.getElementById('stats-modal');
    const welcomeModal = document.getElementById('welcome-modal');
    
    if (event.target === statsModal) {
        statsModal.style.display = 'none';
    }
    if (event.target === welcomeModal) {
        welcomeModal.style.display = 'none';
    }
}

// Initialize game when page loads
window.onload = function() {
    initGame();
};
