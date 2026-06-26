import random
word_list = ["python", "hangman", "keyboard", "jungle", "wizard"]

# Pick one random word from the list
secret_word = random.choice(word_list)

# --- Starting Values ---
lives = 6                # player gets 6 chances
wrong_letters = []       # stores wrong guesses
correct_letters = []     # stores correct guesses

print("Welcome to Hangman!")
print("Guess the word letter by letter.")
print("You have", lives, "lives.\n")

# --- Game Loop ---
# Keep playing until lives run out OR word is complete
while lives > 0:

    # Show the word with blanks  e.g.  _ _ t _ o n
    print("Word: ", end="")
    all_found = True
    for letter in secret_word:
        if letter in correct_letters:
            print(letter, end=" ")  # show letter if guessed
        else:
            print("_", end=" ")     # show blank if not guessed yet
            all_found = False
    print()  # new line

    # Check if player has found all letters
    if all_found:
        print("\nYou won! The word was:", secret_word)
        break  # stop the loop — game over, player wins

    # Show lives and wrong guesses
    print("Lives left:", lives)
    if wrong_letters:
        print("Wrong guesses:", ", ".join(wrong_letters))

    # Ask player for a letter
    guess = input("Enter a letter: ").lower()

    # Check if input is valid (only one letter allowed)
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter!\n")
        continue  # skip and ask again

    # Check if already guessed
    if guess in correct_letters or guess in wrong_letters:
        print("You already guessed that letter!\n")
        continue  # skip and ask again

    # Check if guess is correct or wrong
    if guess in secret_word:
        correct_letters.append(guess)  # add to correct list
        print("Good guess!\n")
    else:
        wrong_letters.append(guess)    # add to wrong list
        lives = lives - 1              # lose one life
        print("Wrong! Lives left:", lives, "\n")

    # If lives reach 0, player loses
    if lives == 0:
        print("Game Over! The word was:", secret_word)