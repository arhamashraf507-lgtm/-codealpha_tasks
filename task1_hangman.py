import random

# ─── Word List ───────────────────────────────────────────────
WORDS = ["python", "hangman", "coding", "laptop", "program"]

# ─── Hangman ASCII Art ───────────────────────────────────────
HANGMAN_STAGES = [
    """
       -----
       |   |
           |
           |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|\  |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|\  |
      /    |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|\  |
      / \  |
           |
    ========="""
]

def play_hangman():
    word = random.choice(WORDS)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 6

    print("\n🎮 Welcome to Hangman!")
    print("─" * 30)

    while wrong_guesses < max_wrong:
        # Display current state
        print(HANGMAN_STAGES[wrong_guesses])
        print(f"\nWord: {' '.join([l if l in guessed_letters else '_' for l in word])}")
        print(f"Wrong guesses left: {max_wrong - wrong_guesses}")
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")

        # Check win condition
        if all(l in guessed_letters for l in word):
            print(f"\n🎉 You WON! The word was: '{word.upper()}'")
            return

        # Get input
        guess = input("\nEnter a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("⚠️  Please enter a single letter!")
            continue

        if guess in guessed_letters:
            print(f"⚠️  You already guessed '{guess}'. Try another!")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(f"✅ '{guess}' is in the word!")
        else:
            wrong_guesses += 1
            print(f"❌ '{guess}' is NOT in the word!")

    # Game over
    print(HANGMAN_STAGES[max_wrong])
    print(f"\n💀 Game Over! The word was: '{word.upper()}'")

if __name__ == "__main__":
    while True:
        play_hangman()
        again = input("\nPlay again? (yes/no): ").lower().strip()
        if again != "yes":
            print("\n👋 Thanks for playing!")
            break
