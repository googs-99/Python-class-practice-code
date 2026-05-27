from bruhcolor import bruhcolored


import random

WORD_LIST = ["apple", "grape", "peach", "mango", "banjo", "lemon"]

rand_word = random.choice(WORD_LIST)

guess = input()

guess_list = list(guess)
rand_word_list = list(rand_word)
for char, pos in enumerate(guess_list):
    guess_word_char = char
    guess_word_pos = pos
    print(char)
    print(pos)
for char2, pos2 in enumerate(rand_word_list):
    rand_word_char = char2
    rand_word_pos = pos2

if guess_word_pos and guess_word_char == rand_word_char and rand_word_pos:
    
    print("BOTH")

   