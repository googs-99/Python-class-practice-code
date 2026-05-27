


char = input()
words = input()

thing = 0
for pos, letters in enumerate(words):
    if letters == char:
        thing += 1
print(f'{thing} {char}\'s')

