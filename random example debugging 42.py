input1 = input().split()
#print(input1)

my_char = input1[0]
my_words = input1[1:]
counter = 0

for things in my_words:
    for char in things:
        if str(char) == str(my_char):
            counter += 1
        #print("yes")
if counter == 1:
    print(f'{counter} {my_char}') 
else:     
    print(f'{counter} {my_char}\'s')

