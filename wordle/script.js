class WordleGame {
    constructor() {
        this.WORD_LENGTH = 5;
        this.MAX_ATTEMPTS = 6;
        this.currentRow = 0;
        this.currentCol = 0;
        this.gameOver = false;
        this.attempts = 0;
        
        // Word list - you can expand this with more 5-letter words
        this.words = [
            'APPLE', 'BEACH', 'CHAIR', 'DREAM', 'EARTH', 'FLAME', 'GRAPE', 'HEART',
            'IMAGE', 'JUICE', 'KNIFE', 'LEMON', 'MUSIC', 'NIGHT', 'OCEAN', 'PEACE',
            'QUEEN', 'RADIO', 'SMILE', 'TABLE', 'UNITY', 'VOICE', 'WATER', 'YOUTH',
            'ZEBRA', 'BRAIN', 'CLOUD', 'DANCE', 'EAGLE', 'FROST', 'GHOST', 'HAPPY',
            'IVORY', 'JOKER', 'KARMA', 'LIGHT', 'MAGIC', 'NORTH', 'OPERA', 'PIANO',
            'QUIET', 'RIVER', 'SPACE', 'TIGER', 'URBAN', 'VITAL', 'WINDY', 'YELLOW'
        ];
        
        this.targetWord = this.getRandomWord();
        this.gameBoard = [];
        this.keyboard = {};
        
        this.init();
    }
    
    init() {
        this.createGameBoard();
        this.createKeyboard();
        this.setupEventListeners();
        this.updateAttempts();
    }
    
    getRandomWord() {
        return this.words[Math.floor(Math.random() * this.words.length)];
    }
    
    createGameBoard() {
        const gameBoard = document.getElementById('game-board');
        gameBoard.innerHTML = '';
        
        for (let row = 0; row < this.MAX_ATTEMPTS; row++) {
            this.gameBoard[row] = [];
            for (let col = 0; col < this.WORD_LENGTH; col++) {
                const tile = document.createElement('div');
                tile.className = 'tile';
                tile.dataset.row = row;
                tile.dataset.col = col;
                gameBoard.appendChild(tile);
                this.gameBoard[row][col] = tile;
            }
        }
    }
    
    createKeyboard() {
        const keyboard = document.getElementById('keyboard');
        keyboard.innerHTML = '';
        
        const keyLayout = [
            ['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P'],
            ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L'],
            ['ENTER', 'Z', 'X', 'C', 'V', 'B', 'N', 'M', 'BACKSPACE']
        ];
        
        keyLayout.forEach(row => {
            const keyboardRow = document.createElement('div');
            keyboardRow.className = 'keyboard-row';
            
            row.forEach(key => {
                const keyElement = document.createElement('button');
                keyElement.className = 'key';
                keyElement.textContent = key;
                
                if (key === 'ENTER' || key === 'BACKSPACE') {
                    keyElement.classList.add('wide');
                }
                
                keyElement.addEventListener('click', () => this.handleKeyPress(key));
                keyboardRow.appendChild(keyElement);
                this.keyboard[key] = keyElement;
            });
            
            keyboard.appendChild(keyboardRow);
        });
    }
    
    setupEventListeners() {
        document.addEventListener('keydown', (e) => {
            if (this.gameOver) return;
            
            const key = e.key.toUpperCase();
            
            if (key === 'ENTER') {
                this.submitGuess();
            } else if (key === 'BACKSPACE' || key === 'DELETE') {
                this.deleteLetter();
            } else if (/^[A-Z]$/.test(key)) {
                this.addLetter(key);
            }
        });
        
        document.getElementById('new-game-btn').addEventListener('click', () => {
            this.newGame();
        });
        
        document.getElementById('play-again-btn').addEventListener('click', () => {
            this.newGame();
        });
    }
    
    addLetter(letter) {
        if (this.currentCol < this.WORD_LENGTH) {
            const tile = this.gameBoard[this.currentRow][this.currentCol];
            tile.textContent = letter;
            tile.classList.add('filled');
            this.currentCol++;
        }
    }
    
    deleteLetter() {
        if (this.currentCol > 0) {
            this.currentCol--;
            const tile = this.gameBoard[this.currentRow][this.currentCol];
            tile.textContent = '';
            tile.classList.remove('filled');
        }
    }
    
    submitGuess() {
        if (this.currentCol !== this.WORD_LENGTH) {
            this.showMessage('Not enough letters!', 'error');
            this.shakeRow();
            return;
        }
        
        const guess = this.getCurrentGuess();
        
        if (!this.isValidWord(guess)) {
            this.showMessage('Not in word list!', 'error');
            this.shakeRow();
            return;
        }
        
        this.evaluateGuess(guess);
        this.attempts++;
        this.updateAttempts();
        
        if (guess === this.targetWord) {
            this.gameWon();
        } else if (this.attempts >= this.MAX_ATTEMPTS) {
            this.gameLost();
        } else {
            this.currentRow++;
            this.currentCol = 0;
        }
    }
    
    getCurrentGuess() {
        let guess = '';
        for (let col = 0; col < this.WORD_LENGTH; col++) {
            guess += this.gameBoard[this.currentRow][col].textContent;
        }
        return guess;
    }
    
    isValidWord(word) {
        return this.words.includes(word);
    }
    
    evaluateGuess(guess) {
        const targetArray = this.targetWord.split('');
        const guessArray = guess.split('');
        const result = new Array(this.WORD_LENGTH).fill('absent');
        
        // First pass: mark correct letters
        for (let i = 0; i < this.WORD_LENGTH; i++) {
            if (guessArray[i] === targetArray[i]) {
                result[i] = 'correct';
                targetArray[i] = null; // Mark as used
            }
        }
        
        // Second pass: mark present letters
        for (let i = 0; i < this.WORD_LENGTH; i++) {
            if (result[i] === 'correct') continue;
            
            const targetIndex = targetArray.indexOf(guessArray[i]);
            if (targetIndex !== -1) {
                result[i] = 'present';
                targetArray[targetIndex] = null; // Mark as used
            }
        }
        
        // Update tiles and keyboard
        for (let i = 0; i < this.WORD_LENGTH; i++) {
            const tile = this.gameBoard[this.currentRow][i];
            tile.classList.add(result[i]);
            
            const key = this.keyboard[guessArray[i]];
            if (key) {
                if (result[i] === 'correct') {
                    key.classList.add('correct');
                } else if (result[i] === 'present' && !key.classList.contains('correct')) {
                    key.classList.add('present');
                } else if (result[i] === 'absent' && !key.classList.contains('correct') && !key.classList.contains('present')) {
                    key.classList.add('absent');
                }
            }
        }
    }
    
    shakeRow() {
        for (let col = 0; col < this.WORD_LENGTH; col++) {
            const tile = this.gameBoard[this.currentRow][col];
            tile.classList.add('shake');
            setTimeout(() => {
                tile.classList.remove('shake');
            }, 500);
        }
    }
    
    gameWon() {
        this.gameOver = true;
        this.showGameOver('Congratulations! You won!', true);
    }
    
    gameLost() {
        this.gameOver = true;
        this.showGameOver(`Game Over! The word was: ${this.targetWord}`, false);
    }
    
    showGameOver(message, won) {
        const gameOver = document.getElementById('game-over');
        const gameResult = document.getElementById('game-result');
        const wordReveal = document.getElementById('word-reveal');
        
        gameResult.textContent = won ? 'You Won!' : 'You Lost!';
        wordReveal.textContent = message;
        
        gameOver.style.display = 'flex';
    }
    
    showMessage(message, type = '') {
        const messageElement = document.getElementById('message');
        messageElement.textContent = message;
        messageElement.className = `message ${type}`;
        
        setTimeout(() => {
            messageElement.textContent = '';
            messageElement.className = 'message';
        }, 3000);
    }
    
    updateAttempts() {
        document.getElementById('attempts').textContent = `Attempts: ${this.attempts}/${this.MAX_ATTEMPTS}`;
    }
    
    newGame() {
        this.targetWord = this.getRandomWord();
        this.currentRow = 0;
        this.currentCol = 0;
        this.gameOver = false;
        this.attempts = 0;
        
        // Reset game board
        for (let row = 0; row < this.MAX_ATTEMPTS; row++) {
            for (let col = 0; col < this.WORD_LENGTH; col++) {
                const tile = this.gameBoard[row][col];
                tile.textContent = '';
                tile.className = 'tile';
            }
        }
        
        // Reset keyboard
        Object.values(this.keyboard).forEach(key => {
            key.className = 'key';
            if (key.textContent === 'ENTER' || key.textContent === 'BACKSPACE') {
                key.classList.add('wide');
            }
        });
        
        // Hide game over screen
        document.getElementById('game-over').style.display = 'none';
        
        // Clear message
        this.showMessage('');
        
        this.updateAttempts();
    }
    
    handleKeyPress(key) {
        if (this.gameOver) return;
        
        if (key === 'ENTER') {
            this.submitGuess();
        } else if (key === 'BACKSPACE') {
            this.deleteLetter();
        } else if (/^[A-Z]$/.test(key)) {
            this.addLetter(key);
        }
    }
}

// Initialize the game when the page loads
document.addEventListener('DOMContentLoaded', () => {
    new WordleGame();
});
