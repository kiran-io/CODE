import random

def word_guessing_game():
    words = ["apple", "banana", "python", "computer", "keyboard", "gaming"]
    secret_word = random.choice(words)
    guessed_letters = []
    attempts = 6
    
    print("Welcome to the Word Guessing Game!")
    print(f"Hint: The word has {len(secret_word)} letters.")
    
    while attempts > 0:
        # Display current progress
        display = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display += letter
            else:
                display += "_"
        print(f"\nWord: {display}")
        print(f"Attempts left: {attempts}")
        
        if "_" not in display:
            print("\nCongratulations! You guessed the word!")
            return
        
        guess = input("Guess a letter: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter!")
            continue
        
        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue
        
        guessed_letters.append(guess)
        
        if guess not in secret_word:
            attempts -= 1
            print("Wrong guess!")
    
    print(f"\nGame over! The word was: {secret_word}")

# Start the game
word_guessing_game()
