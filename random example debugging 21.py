# String data_value is read from input with leading and trailing whitespaces. Remove any leading and trailing whitespaces in the string. If data_value contains the string "Paint color:", capitalize the first letter for each word in data_value. Otherwise, capitalize the first character in data_value. Finally, print out the resulting string.
# 
# Click here for examples
# Ex 1: If the input is:
#    Paint color: sienna 
# then the output is:
# 
# Paint Color: Sienna
# 
# Ex 2: If the input is:
# 
#    teal 
# then the output is:
# 
# Teal

data_value = input()

new = data_value.strip()
print(new)
if new == "Paint color":
    Paint_color = new.title()
    print(Paint_color)
data_value = input()

new = data_value.strip()


if "Paint color" in new:
    Paint_color = new.title()
    print(Paint_color)
else:
    Paint_color = new.capitalize()
    print(Paint_color)