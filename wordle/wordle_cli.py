import random
import os
from colorama import init, Fore, Back, Style

# Initialize colorama for cross-platform colored output
init(autoreset=True)

class WordleCLI:
    def __init__(self):
        self.WORD_LENGTH = 5
        self.MAX_ATTEMPTS = 6
        self.attempts = 0
        self.game_over = False
        
        # Word list - you can expand this with more 5-letter words
        self.words = [
            'APPLE', 'BEACH', 'CHAIR', 'DREAM', 'EARTH', 'FLAME', 'GRAPE', 'HEART',
            'IMAGE', 'JUICE', 'KNIFE', 'LEMON', 'MUSIC', 'NIGHT', 'OCEAN', 'PEACE',
            'QUEEN', 'RADIO', 'SMILE', 'TABLE', 'UNITY', 'VOICE', 'WATER', 'YOUTH',
            'ZEBRA', 'BRAIN', 'CLOUD', 'DANCE', 'EAGLE', 'FROST', 'GHOST', 'HAPPY',
            'IVORY', 'JOKER', 'KARMA', 'LIGHT', 'MAGIC', 'NORTH', 'OPERA', 'PIANO',
            'QUIET', 'RIVER', 'SPACE', 'TIGER', 'URBAN', 'VITAL', 'WINDY', 'YELLOW'
        ]
        
        self.target_word = self.get_random_word()
        self.guesses = []
        self.keyboard_status = {}
        
        # Initialize keyboard status
        for letter in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
            self.keyboard_status[letter] = 'unused'
    
    def get_random_word(self):
        """Get a random word from the word list."""
        return random.choice(self.words)
    
    def clear_screen(self):
        """Clear the terminal screen."""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_header(self):
        """Display the game header."""
        print(f"{Fore.CYAN}{'='*50}")
        print(f"{Fore.CYAN}{'WORDLE GAME':^50}")
        print(f"{Fore.CYAN}{'='*50}")
        print(f"{Fore.YELLOW}Guess the 5-letter word in {self.MAX_ATTEMPTS} attempts!")
        print(f"{Fore.YELLOW}Attempts: {self.attempts}/{self.MAX_ATTEMPTS}")
        print()
    
    def display_guesses(self):
        """Display all previous guesses with color coding."""
        for i in range(self.MAX_ATTEMPTS):
            if i < len(self.guesses):
                self.display_guess(self.guesses[i])
            else:
                self.display_empty_row()
            print()
    
    def display_guess(self, guess_result):
        """Display a single guess with color coding."""
        guess, result = guess_result
        for i, (letter, status) in enumerate(zip(guess, result)):
            if status == 'correct':
                print(f"{Back.GREEN}{Fore.WHITE} {letter} ", end="")
            elif status == 'present':
                print(f"{Back.YELLOW}{Fore.BLACK} {letter} ", end="")
            else:  # absent
                print(f"{Back.WHITE}{Fore.BLACK} {letter} ", end="")
        print(f"{Style.RESET_ALL}")
    
    def display_empty_row(self):
        """Display an empty row for future guesses."""
        for _ in range(self.WORD_LENGTH):
            print(f"{Back.WHITE}{Fore.BLACK} _ ", end="")
        print(f"{Style.RESET_ALL}")
    
    def display_keyboard(self):
        """Display the virtual keyboard with color coding."""
        print(f"{Fore.CYAN}Keyboard Status:")
        keyboard_layout = [
            'QWERTYUIOP',
            'ASDFGHJKL',
            'ZXCVBNM'
        ]
        
        for row in keyboard_layout:
            for letter in row:
                if self.keyboard_status[letter] == 'correct':
                    print(f"{Back.GREEN}{Fore.WHITE} {letter} ", end="")
                elif self.keyboard_status[letter] == 'present':
                    print(f"{Back.YELLOW}{Fore.BLACK} {letter} ", end="")
                elif self.keyboard_status[letter] == 'absent':
                    print(f"{Back.WHITE}{Fore.BLACK} {letter} ", end="")
                else:
                    print(f"{Back.LIGHTBLACK_EX}{Fore.WHITE} {letter} ", end="")
            print(f"{Style.RESET_ALL}")
        print()
    
    def get_user_guess(self):
        """Get a valid guess from the user."""
        while True:
            guess = input(f"{Fore.GREEN}Enter your guess (5 letters): ").upper().strip()
            
            if len(guess) != self.WORD_LENGTH:
                print(f"{Fore.RED}Error: Guess must be exactly {self.WORD_LENGTH} letters!")
                continue
            
            if not guess.isalpha():
                print(f"{Fore.RED}Error: Guess must contain only letters!")
                continue
            
            if guess not in self.words:
                print(f"{Fore.RED}Error: '{guess}' is not in the word list!")
                continue
            
            return guess
    
    def evaluate_guess(self, guess):
        """Evaluate a guess and return the result."""
        target_list = list(self.target_word)
        guess_list = list(guess)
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
    
    def update_keyboard_status(self, guess, result):
        """Update the keyboard status based on the guess result."""
        for letter, status in zip(guess, result):
            if status == 'correct':
                self.keyboard_status[letter] = 'correct'
            elif status == 'present' and self.keyboard_status[letter] != 'correct':
                self.keyboard_status[letter] = 'present'
            elif status == 'absent' and self.keyboard_status[letter] not in ['correct', 'present']:
                self.keyboard_status[letter] = 'absent'
    
    def play_game(self):
        """Main game loop."""
        while not self.game_over and self.attempts < self.MAX_ATTEMPTS:
            self.clear_screen()
            self.display_header()
            self.display_guesses()
            self.display_keyboard()
            
            guess = self.get_user_guess()
            result = self.evaluate_guess(guess)
            
            self.guesses.append((guess, result))
            self.update_keyboard_status(guess, result)
            self.attempts += 1
            
            if guess == self.target_word:
                self.game_over = True
                self.clear_screen()
                self.display_header()
                self.display_guesses()
                print(f"{Fore.GREEN}🎉 Congratulations! You won in {self.attempts} attempts!")
                break
        
        if not self.game_over:
            self.clear_screen()
            self.display_header()
            self.display_guesses()
            print(f"{Fore.RED}😔 Game Over! The word was: {self.target_word}")
    
    def play_again(self):
        """Ask if the player wants to play again."""
        while True:
            choice = input(f"{Fore.CYAN}Play again? (y/n): ").lower().strip()
            if choice in ['y', 'yes']:
                return True
            elif choice in ['n', 'no']:
                return False
            else:
                print(f"{Fore.RED}Please enter 'y' or 'n'")

def main():
    """Main function to run the game."""
    print(f"{Fore.CYAN}Welcome to Wordle CLI!")
    print(f"{Fore.YELLOW}Make sure you have colorama installed: pip install colorama")
    print()
    
    while True:
        game = WordleCLI()
        game.play_game()
        
        if not game.play_again():
            print(f"{Fore.CYAN}Thanks for playing! Goodbye! 👋")
            break

if __name__ == "__main__":
    main()
