''' Type your code here. '''
words = input()
list_0f = words.split()
adjusted = [low.lower() for low in list_0f]
numbers_of =[]
for word in adjusted:
    number = (adjusted.count(word))
    numbers_of.append(number)
for word in list_0f:
    for num in numbers_of:
        
        total = (f'{word} {num}')
    print(total)