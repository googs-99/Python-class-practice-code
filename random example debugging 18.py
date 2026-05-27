# Three strings are read from input and stored into list employees. Then, three more strings are read from input and stored into list hours. Lastly, string separator_char is read from input. Use four print(f" ") statements and one print() statement to output the following five lines:
# 
# "Employees", with a field width of 35, centered. Then "Hours", with a field width of 35, centered.
# 70 instances of separator_char.
# employees[0], with a field width of 35, centered. Then, hours[0] with a field width of 35, centered.
# employees[1], with a field width of 35, centered. Then, hours[1] with a field width of 35, centered.
# employees[2], with a field width of 35, centered. Then, hours[2] with a field width of 35, centered.
# Click here for example
# Ex: If the input is:
# Darcy Harry Shanice
# 26 28 11
# _
# 
# then the output is:
# 
#              Employees                            Hours               
# ______________________________________________________________________
#                Darcy                               26                 
#                Harry                               28                 
#               Shanice                              11
# print(f"{name:_<16}{goals:0>6}")
#


employees = input().split()
hours = input().split()
separator_char = input()
print(f"{'Emplyees':^35}{'Hours':^35}")
print(separator_char * 70)
print(f"{employees[0]:^35}{hours[0]:^35}")
print(f"{employees[1]:^35}{hours[1]:^35}")
print(f"{employees[2]:^35}{hours[2]:^35}")
