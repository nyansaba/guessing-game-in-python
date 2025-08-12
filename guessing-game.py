import random

print("🔠 Welcome to the Word Guessing Game!")
print("You have to guess the secret word, one letter at a time.")
print("Type 'quit' to exit.\n")

# List of words
words = ["python", "giraffe", "computer", "banana", "rocket", "guitar"]
secret_word = random.choice(words)
guessed_letters = []
attempts = 8

while attempts > 0:
    # Show the word with underscores for unguessed letters
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("Word:", display_word.strip())

    # Check if the player has guessed the whole word
    if "_" not in display_word:
        print("🎉 You guessed the word:", secret_word)
        break

    guess = input("Enter a letter: ").lower()
    
    if guess == "quit":
        print("Goodbye! 👋")
        break

    if not guess.isalpha() or len(guess) != 1:
        print("❌ Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("⚠ You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess not in secret_word:
        attempts -= 1
        print(f"❌ Wrong guess! Attempts left: {attempts}")
    else:
        print("✅ Good guess!")

if attempts == 0:
    print(f"💀 Out of attempts! The word was '{secret_word}'.")
