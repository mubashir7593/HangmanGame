
import random

# List of five predefined words
words = ["python", "computer", "program", "developer", "coding"]

# Computer randomly selects one word
secret_word = random.choice(words)

# Create hidden word using underscores
guessed_word = ["_"] * len(secret_word)

# Store letters guessed by the player
guessed_letters = []

# Maximum incorrect guesses
attempts = 6

print("==============================")
print("       HANGMAN GAME")
print("==============================")

# Game loop
while attempts > 0 and "_" in guessed_word:

    print("\nWord:", " ".join(guessed_word))
    print("Remaining attempts:", attempts)

    # Take input from player
    guess = input("Guess a letter: ").lower().strip()

    # Check whether input is valid
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter!")
        continue

    # Check whether letter was already guessed
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    # Store guessed letter
    guessed_letters.append(guess)

    # Check whether guessed letter is in secret word
    if guess in secret_word:

        print("Correct guess!")

        # Reveal matching letters
        for index in range(len(secret_word)):
            if secret_word[index] == guess:
                guessed_word[index] = guess

    else:
        print("Wrong guess!")
        attempts -= 1

# Check the final result
print("\n==============================")

if "_" not in guessed_word:
    print("Congratulations! You won!")
    print("The word was:", secret_word)
else:
    print("Game Over! You lost!")
    print("The correct word was:", secret_word)

print("==============================")
