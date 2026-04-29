import random

def play_hangman():
    #list of possible words
    words = ["aqib", "daneen", "raha", "esha"]
    chosen_word = random.choice(words).lower()

    #initialize game variables
    lives = 6
    display = ["_"] * len(chosen_word)
    guessed_letters = set()

    print("Welcome to Hangman")
    print(" ".join(display))

    #MAIN GAME LOOP
    while lives > 0 and "_" in display:
        guess = input("\nGuess a letter: ").lower()

        #Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input!")
            continue
        if guess in guessed_letters:
            print("Already guessed")
            continue

        guessed_letters.add(guess)

        #Check guess
        if guess in chosen_word:
            for i, letter in enumerate(chosen_word):
                if letter == guess:
                    display[i]= guess
        else:
            lives -= 1
            print(f"Incorrect! Lives left: {lives}")

        print(" ".join(display))

    #End game
    if "_" not in display:
        print(f"You win! Word: {chosen_word}")
    else:
        print(f"Game over! Word: {chosen_word}")

if __name__ == "__main__":
    play_hangman()