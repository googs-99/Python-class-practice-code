# Python
my_input = int(input())
y = 5

while y <= my_input:
    if y % 2 == 0:
        # Only print even numbers and increment to skip the next odd number
        print(y)
       
    y += 1  # Original increment outside the if statement remains