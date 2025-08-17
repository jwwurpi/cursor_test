# Wordle Game

A complete implementation of the popular Wordle word-guessing game built with HTML, CSS, and JavaScript.

## Features

- **Classic Wordle Gameplay**: Guess a 5-letter word in 6 attempts
- **Visual Feedback**: Color-coded tiles show correct, present, and absent letters
- **Interactive Keyboard**: On-screen keyboard with visual feedback
- **Responsive Design**: Works on desktop and mobile devices
- **Game State Management**: Track attempts and handle win/lose conditions
- **Smooth Animations**: Shake animation for invalid guesses
- **Word Validation**: Ensures guesses are valid 5-letter words

## How to Play

1. **Objective**: Guess the hidden 5-letter word in 6 attempts
2. **Input**: Type letters using your keyboard or click the on-screen keyboard
3. **Submit**: Press Enter or click the ENTER button to submit your guess
4. **Feedback**: 
   - 🟩 **Green**: Letter is correct and in the right position
   - 🟨 **Yellow**: Letter is in the word but wrong position
   - ⬛ **Gray**: Letter is not in the word
5. **Win**: Guess the word correctly
6. **Lose**: Run out of attempts (6 tries)

## Controls

- **Keyboard**: Type letters, press Enter to submit, Backspace to delete
- **Mouse**: Click on-screen keyboard buttons
- **New Game**: Click "New Game" button to start over

## File Structure

```
wordle/
├── index.html      # Main HTML structure
├── style.css       # Styling and animations
├── script.js       # Game logic and functionality
└── README.md       # This file
```

## Game Rules

- Each guess must be a valid 5-letter word
- Letters can be used multiple times if they appear multiple times in the target word
- The game provides feedback after each guess
- You have 6 attempts to guess the correct word
- The target word is randomly selected from a predefined list

## Word List

The game includes 48 common 5-letter words including:
- APPLE, BEACH, CHAIR, DREAM, EARTH, FLAME, GRAPE, HEART
- IMAGE, JUICE, KNIFE, LEMON, MUSIC, NIGHT, OCEAN, PEACE
- And many more...

## Customization

You can easily customize the game by:

1. **Adding More Words**: Edit the `words` array in `script.js`
2. **Changing Colors**: Modify the CSS variables in `style.css`
3. **Adjusting Game Settings**: Change `WORD_LENGTH` or `MAX_ATTEMPTS` in the constructor

## Browser Compatibility

- Chrome (recommended)
- Firefox
- Safari
- Edge

## Running the Game

1. Open `index.html` in your web browser
2. Start playing immediately!
3. No installation or setup required

## Future Enhancements

- Statistics tracking
- Share results functionality
- Dark mode toggle
- Sound effects
- Daily word synchronization
- Hard mode option

Enjoy playing Wordle! 🎮
