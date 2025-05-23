from words_list import words_list
import random

word_as_array = []
guessed_word_feedback = []
man_to_hanged = ["O", "|", "/", "\\", "/", "\\"]
wrong_guesses = len(man_to_hanged)


def get_random_word():
    return random.choice(words_list)


def turn_array_into_string(array):
    return "".join(array)


for letter in get_random_word():
    word_as_array.append(letter)
    guessed_word_feedback.append("_")

print(word_as_array)
print(guessed_word_feedback)

while not turn_array_into_string(guessed_word_feedback) == turn_array_into_string(
    word_as_array
):
    print(
        "*********************** you have {} attemps before the man die ***********************".format(
            wrong_guesses
        )
    )
    if wrong_guesses == 0:
        print("The man died, it's your fount!")
        break
    print("\n")
    print("Word to guess: ", turn_array_into_string(guessed_word_feedback))
    guess = input("Guess a letter: ").lower()
    if guess in word_as_array:
        for index, letter in enumerate(word_as_array):
            if letter == guess:
                guessed_word_feedback[index] = guess
        print(guessed_word_feedback)
    else:
        print("Wrong guess.")
        print(guessed_word_feedback)
        wrong_guesses -= 1
        h, b, ra, la, rl, ll = " ", " ", " ", " ", " ", " "
        man_being_hanged = ""
        if wrong_guesses == 5:
            h = man_to_hanged[0]
        elif wrong_guesses == 4:
            b = man_to_hanged[1]
        elif wrong_guesses == 3:
            ra = man_to_hanged[2]
        elif wrong_guesses == 2:
            la = man_to_hanged[3]
        elif wrong_guesses == 1:
            rl = man_to_hanged[4]
        elif wrong_guesses == 0:
            ll = man_to_hanged[5]
        man_being_hanged = f"""
              +---+
              |   |
              |   {h}
              |  {la}{b}{ra}
              |  {ll} {rl}
              |
             ---------
              
              """
        print(man_being_hanged)
    print("\n")

# AI version
""" while True:
    guess = input("Guess a letter: ")
    if guess in word_as_array:
        for index, letter in enumerate(word_as_array):
            if letter == guess:
                guessed_word_feedback[index] = guess
        print(guessed_word_feedback)
    else:
        print("Wrong guess.")
        print(guessed_word_feedback)
    if "_" not in guessed_word_feedback:
        print("You won!")
        break """
