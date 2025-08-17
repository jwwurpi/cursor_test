from flask import Flask, render_template, request, jsonify, session
import random
import json

app = Flask(__name__)
app.secret_key = 'wordle_secret_key_2024'

class WordleGame:
    def __init__(self):
        self.WORD_LENGTH = 5
        self.MAX_ATTEMPTS = 6
        
        # Word list - you can expand this with more 5-letter words
        self.words = [
            'APPLE', 'BEACH', 'CHAIR', 'DREAM', 'EARTH', 'FLAME', 'GRAPE', 'HEART',
            'IMAGE', 'JUICE', 'KNIFE', 'LEMON', 'MUSIC', 'NIGHT', 'OCEAN', 'PEACE',
            'QUEEN', 'RADIO', 'SMILE', 'TABLE', 'UNITY', 'VOICE', 'WATER', 'YOUTH',
            'ZEBRA', 'BRAIN', 'CLOUD', 'DANCE', 'EAGLE', 'FROST', 'GHOST', 'HAPPY',
            'IVORY', 'JOKER', 'KARMA', 'LIGHT', 'MAGIC', 'NORTH', 'OPERA', 'PIANO',
            'QUIET', 'RIVER', 'SPACE', 'TIGER', 'URBAN', 'VITAL', 'WINDY', 'YELLOW'
        ]
    
    def get_random_word(self):
        """Get a random word from the word list."""
        return random.choice(self.words)
    
    def is_valid_word(self, word):
        """Check if a word is valid."""
        return word.upper() in self.words
    
    def evaluate_guess(self, guess, target):
        """Evaluate a guess and return the result."""
        target_list = list(target)
        guess_list = list(guess.upper())
        result = ['absent'] * self.WORD_LENGTH
        
        # First pass: mark correct letters
        for i in range(self.WORD_LENGTH):
            if guess_list[i] == target_list[i]:
                result[i] = 'correct'
                target_list[i] = None  # Mark as used
        
        # Second pass: mark present letters
        for i in range(self.WORD_LENGTH):
            if result[i] == 'correct':
                continue
            
            try:
                target_index = target_list.index(guess_list[i])
                result[i] = 'present'
                target_list[target_index] = None  # Mark as used
            except ValueError:
                pass  # Letter not found
        
        return result

# Initialize the game
wordle_game = WordleGame()

@app.route('/')
def index():
    """Main game page."""
    # Initialize or reset game session
    if 'target_word' not in session:
        session['target_word'] = wordle_game.get_random_word()
        session['attempts'] = 0
        session['game_over'] = False
        session['guesses'] = []
    
    return render_template('wordle.html')

@app.route('/api/guess', methods=['POST'])
def submit_guess():
    """API endpoint to submit a guess."""
    data = request.get_json()
    guess = data.get('guess', '').strip()
    
    # Validate input
    if len(guess) != wordle_game.WORD_LENGTH:
        return jsonify({'error': f'Guess must be exactly {wordle_game.WORD_LENGTH} letters'}), 400
    
    if not guess.isalpha():
        return jsonify({'error': 'Guess must contain only letters'}), 400
    
    if not wordle_game.is_valid_word(guess):
        return jsonify({'error': f"'{guess}' is not in the word list"}), 400
    
    # Get game state from session
    target_word = session.get('target_word')
    attempts = session.get('attempts', 0)
    game_over = session.get('game_over', False)
    guesses = session.get('guesses', [])
    
    if game_over:
        return jsonify({'error': 'Game is already over'}), 400
    
    if attempts >= wordle_game.MAX_ATTEMPTS:
        return jsonify({'error': 'Maximum attempts reached'}), 400
    
    # Evaluate the guess
    result = wordle_game.evaluate_guess(guess, target_word)
    attempts += 1
    
    # Update session
    session['attempts'] = attempts
    session['guesses'] = guesses + [(guess.upper(), result)]
    
    # Check win condition
    won = guess.upper() == target_word
    game_over = won or attempts >= wordle_game.MAX_ATTEMPTS
    session['game_over'] = game_over
    
    return jsonify({
        'result': result,
        'attempts': attempts,
        'game_over': game_over,
        'won': won,
        'target_word': target_word if game_over else None
    })

@app.route('/api/new-game', methods=['POST'])
def new_game():
    """API endpoint to start a new game."""
    session['target_word'] = wordle_game.get_random_word()
    session['attempts'] = 0
    session['game_over'] = False
    session['guesses'] = []
    
    return jsonify({'message': 'New game started'})

@app.route('/api/game-state')
def get_game_state():
    """API endpoint to get current game state."""
    return jsonify({
        'target_word': session.get('target_word'),
        'attempts': session.get('attempts', 0),
        'game_over': session.get('game_over', False),
        'guesses': session.get('guesses', [])
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
