contacts = {}

data = input("Enter contacts: ")  
# Example: Joe,123-5432 Linda,983-4123 Frank,867-5309
find = input()
pairs = data.split()   # split by spaces → ["Joe,123-5432", "Linda,983-4123", "Frank,867-5309"]

for pair in pairs:
    name, number = pair.split(",")   # split each piece by comma
    contacts[name] = number

print(contacts)


if things in contacts:
    print(contacts[things])
