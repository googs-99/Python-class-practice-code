# String string_data is read from input.
# 
# If all the characters in string_data are uppercase, then output "All uppercase".
# Otherwise, if string_data ends with "P", then output "String ends with P".
# If none of the above are true, output "No condition fits".
# Click here for examples
# Ex 1: If the input is DVHXL, then the output is:
# All uppercase
# 
# Ex 2: If the input is MAjWc8P, then the output is:
# 
# String ends with P
# 
# Ex 3: If the input is XoQD, then the output is:
# 
# No condition fits

string_data = input()

if string_data.isupper():
    print("All uppercase")

    
elif string_data.ends_with("P"):
    print("String ends with P")
else:
    print("No condition fits")