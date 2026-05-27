''' Type your code here. '''

integers = input().split()
integers2 = [int(x) for x in integers]
print(integers)
low = 0
lowest = 0
high = 0
highest = 0
for values in integers:
    
    if integers[0] < integers[1]:
        lowest = integers[1]
    else:
        lowest = integers[0]
print(lowest)
    