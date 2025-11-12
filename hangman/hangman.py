import random

word_list = [
    "python", "programming", "computer", "keyboard", "elephant",
    "hangman", "developer", "algorithm", "javascript", "debugging"
]

HANGMAN_PICS = [
    """
      +---+
          |
          |
          |
         ===
    """,
    """
      +---+
      O   |
          |
          |
         ===
    """,
    """
      +---+
      O   |
      |   |
          |
         ===
    """,
    """
      +---+
      O   |
     /|   |
          |
         ===
    """,
    """
      +---+
      O   |
     /|\  |
          |
         ===
    """,
    """
      +---+
      O   |
     /|\  |
     /    |
         ===
    """,
    """
      +---+
      O   |
     /|\  |
     / \  |
         ===
    """
]

def display_hangman(lives):
    print(HANGMAN_PICS[6 - lives])

def display_game_state(display, lives, guessed):
    print("\n" + " ".join(display))
    print(f"Lives left: {lives}")
    if guessed:
        print(f"Guessed: {', '.join(guessed)}")

def play_hangman():
    secret_word = random.choice(word_list)
    display = ["_" for _ in secret_word]
    lives = 6
    guessed_letters = []

    print("=== H A N G M A N ===\n")

    while lives > 0 and "_" in display:
        display_hangman(lives)
        display_game_state(display, lives, guessed_letters)

        guess = input("\nGuess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("⚠️  Please enter a single letter!")
            continue
        if guess in guessed_letters:
            print("⚠️  You already guessed that!")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("✅ Correct!")
            for i in range(len(secret_word)):
                if secret_word[i] == guess:
                    display[i] = guess
        else:
            print("❌ Wrong!")
            lives -= 1

    # Game over
    display_hangman(lives)
    print("\n" + "="*30)
    if "_" not in display:
        print("🎉 CONGRATULATIONS! YOU WIN! 🎉")
    else:
        print("💀 GAME OVER! YOU LOSE! 💀")
    print(f"The word was: {secret_word.upper()}")

def main():
    print("Welcome to Hangman!")
    while True:
        play_hangman()
        again = input("\nPlay again? (y/n): ").lower().strip()
        if again != 'y':
            print("Thanks for playing! Goodbye! 👋")
            break

if __name__ == "__main__":
    main()