import random

# List of words
words = ["python", "coding", "apple", "laptop", "india"]

# Select random word
secret_word = random.choice(words)

# Create hidden display
display = []

for letter in secret_word:
    display.append("_")

# Hangman stages
stages = [
'''
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========
''',

'''
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========
''',

'''
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========
''',

'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
''',

'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''',

'''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''',

'''
  +---+
  |   |
      |
      |
      |
      |
=========
'''
]

# Variables
lives = 6
game_over = False
guessed_letters = []

# Welcome Message
print("================================")
print("      WELCOME TO HANGMAN")
print("================================")

print("Hint: First letter is", secret_word[0])

# Main Game Loop
while not game_over:

    print("\nCurrent Word: ", " ".join(display))

    guess = input("Enter a letter: ").lower()

    # Check repeated guess
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    # Correct guess
    if guess in secret_word:

        for position in range(len(secret_word)):

            letter = secret_word[position]

            if letter == guess:
                display[position] = guess

        print("Correct Guess!")

    # Wrong guess
    else:
        lives -= 1
        print("Wrong Guess!")

    # Print hangman stage
    print(stages[lives])

    print("Lives left:", lives)

    # Win condition
    if "_" not in display:
        game_over = True
        print("\n🎉 Congratulations! You Win!")
        print("The word was:", secret_word)

    # Lose condition
    if lives == 0:
        game_over = True
        print("\n❌ Game Over! You Lose!")
        print("The word was:", secret_word)