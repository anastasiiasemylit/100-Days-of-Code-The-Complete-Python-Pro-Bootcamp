import random

stages = [r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
''', r'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''', r'''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''', r'''
  +---+
  |   |
      |
      |
      |
      |
=========
''']


word_list = ["aardvard", "baboon", "camel"]
word = random.choice(word_list)
place_holder = ""
for i in word:
    place_holder += "_"
lives = 6
game = True

display = []
letters_from_guess = []
for _ in word:
    display.append("_")
print("Welcome to Hangman!")
print(stages[lives])
print("Word to guess: ", place_holder)
while "_" in display and game:
    letter = input("Guess a letter: ").lower().strip()
    for position in range(len(word)):
        if word[position] == letter:
            display[position] = letter
    if letter in letters_from_guess:
        print("You already tried that letter!")
    elif letter in word:
        print("You guessed the letter!")
    else:
        print("You didn`t guess the letter :(")
        lives -= 1
        print(stages[lives])
    print("Word to guess: ", "".join(display))
    if lives == 0:
        game = False
    letters_from_guess.append(letter)

if "_" not in display:
    print("You win!")
else:
    print("You don`t have any more lives :( \nYou lose!")