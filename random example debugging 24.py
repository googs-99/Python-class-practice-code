# Strings first_hero and second_hero are read from input. Write an if-else statement that compares the strings:
# 
# If second_hero and first_hero have exactly the same characters, output "Same inputs".
# Otherwise, output the string with the greater ASCII value.
# Click here for example
# Ex: If the input is:
# Peter Parker
# Clark Kent
# then the output is:
# 
# Peter Parker

first_hero = input()
second_hero = input()

if first_hero == second_hero:
    print("Same inputs.")
elif first_hero > second_hero:
    print(first_hero)
else:
    print(second_hero)