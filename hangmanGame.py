import random
def play_hangman():
    word_bank = ["python", "developer", "puzzle", "creative", "achieve"]
    
    secret_word = random.choice(word_bank)
    
    guessed_letters = set()
    
    incorrect_guesses_left = 6
    
    print("Welcome to Hangman!")
    print("Can you the secret word?")
    
    while incorrect_guesses_left > 0:
        print("\n" + "-"*30)
        
        displayed_word = []
        for letter in secret_word:
            if letter in guessed_letters:
                displayed_word.append(letter)
            else:
                displayed_word.append("_")
                
        print(f"Word to guess: {' '.join(displayed_word)}")
        print(f"Incorrect guesses remaining: {incorrect_guesses_left}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        
        if "_" not in displayed_word:
            print(f"\n Congratulations! Your guess the word: {secret_word}")
        guess = input("Guess a letter: ").lower().strip()
        
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single alphabetical letter.")
            continue
        if guess in guessed_letters:
            print(f"You alredy guessed '{guess}'. Try a different letter.")
            continue
        
        guessed_letters.add(guess)
        
        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.")
        else:
            print(f"Oops! '{guess}' is not in the word.")
            incorrect_guesses_left -= 1
            
    else:
        print("\n" + "_"*30)
        print(f"Game Over! You ran out of guesses. The word was: {secret_word}")

if __name__ == "__main__":
    play_hangman()