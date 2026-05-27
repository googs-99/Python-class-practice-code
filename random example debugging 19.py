# String replacement is read from input. Then, string_twister is read from input. If replacement is in string_twister, then:
# 
# Output "Found at: " followed by the index of the last occurrence.
# Create a string from string_twister with the first occurrence of replacement replaced by "7" and output the new string on a new line.
# 
# Otherwise, output "Not available".
# 
# Click here for example
# Ex: If the input is:
# ee
# She sees cheese.
# then the output is:
# 
# Found at: 11
# She s7s cheese.

replacement = input()
string_twister = input()

found = string_twister.rfind(replacement)

if found == -1:
    print("Not available")
else:
    found = str(found)
    print(f'Found at: {found}')

    rep = string_twister.replace(replacement,"7",1)
    print(rep)
