import random

def play_hangman():

    word_list = ["Elephant", "Horse", "Zebra", "Hippo", "Ant", "Chair", "Mango", "Sunflower", "Rose"]

    secret_word = random.choice(word_list).lower()

    guessed_letters = []
    incorrect_guesses = 0
    max_incorrect = 5

    print("Welcome to Hangman!")

    while incorrect_guesses < max_incorrect:

        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word.strip())
        print("Wrong guesses left:", max_incorrect - incorrect_guesses)

        if "_" not in display_word:
            print("Congratulations! You guessed the word!")
            return

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Good guess!")
        else:
            print("Oops! That letter is not in the word.")
            incorrect_guesses += 1

    print("\nGame Over! The word was:", secret_word)


if __name__ == "__main__":
    play_hangman()