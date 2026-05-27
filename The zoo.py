"""print_options function description

    Basic behavior:
        - output a menu of options
        
    Extensions:
        - none
"""

def print_options():
    print()
    print("="*54)
    print("Welcome to the Virtual Zoo! What would you like to do?")
    print("="*54)
    print("1. Add a new type of animal to the zoo")
    print("2. Add a new exhibit to the zoo")
    print("3. Add an animal to an existing exhibit")
    print("4. Remove an animal from an exhibit")
    print("5. Remove an exhibit from the zoo")
    print("6. Display a list of all the animals in the zoo")
    print("7. Display a list of all the exhibits in the zoo")
    print("8. Display a list of animals in a specific exhibit")
    print("9. Quit")
    print()

"""add_animal function description
def animal_function:

    Basic behavior:
        - ask for the name of the animal    
        - ask what exhibit the animal lives in
        - ask how many of the animal to add
        - add the number of animals to the animal's count
        - output message that animal have been added
        
    Extensions:
        - what if the exhibit doesn't exist?
        - what if the animal doesn't exist?
"""

def add_animal(zoo):
    animal = input("Enter the name of the animal: ")
    exhibit = input("Enter the exhibit where the animal will live: ")
    number = int(input(f"Enter the number of {animal}s: "))

    if exhibit not in zoo:
        print("Error: exhibit does not exist.")
        return

    if animal in zoo[exhibit]:
        zoo[exhibit][animal] += number
    else:
        zoo[exhibit][animal] = number

    print(f"{animal} has been added to the {exhibit} exhibit!")

def add_exhibit(zoo):
    exhibit = input("Enter the name of the new exhibit: ")

    if exhibit in zoo:
        print("Error: exhibit already exists.")
        return

    zoo[exhibit] = {}

    print(f"{exhibit} exhibit has been added to the zoo!")


def remove_exhibit(exhibit_del):
    what_to_remove = input("Type the exhibit you wish to remove")
    print(exhibit_del)
    if what_to_remove in exhibit_del:
        del exhibit_del[what_to_remove]
    else:
        print("Exhibit does not exist. Enter a new exhibit.")
    
    return exhibit_del
    
if __name__ == "__main__":
    
    # here's a starter dictionary of dictionaries with 2 exhibits
    the_zoo = {
        "African Savannah": {
            "Lion": 3,
            "Giraffe": 5,
            "Zebra": 10,
        },
        "Amazon Rainforest": {
            "Sloth": 4,
            "Parrot": 8,
        }
    }
    
    while True:
        
        print_options()
        choice = input("Please enter your choice: ")
        while not choice.isdecimal() or int(choice) not in range(1,9):
            choice = input("Please enter your choice: ")
        print()
        
        if choice == "1":
            add_animal(the_zoo)
        elif choice == "2":
            add_exhibit(the_zoo)
        elif choice == "3":
            add_animal_to_exhibit(the_zoo)
        elif choice == "4":
            remove_animal_from_exhibit(the_zoo)
        elif choice == "5":
            remove_exhibit(the_zoo)
        elif choice == "6":
            display_animals(the_zoo)
        elif choice == "7":
            display_exhibits(the_zoo)
        elif choice == "8":
            display_animals_in_exhibit(the_zoo)
        elif choice == "9":
            print("Thank you for visiting the Virtual Zoo!")
            break

"""add_animal_to_exhibit function description

    Basic behavior:
        - ask for the name of the animal    
        - ask what exhibit the animal lives in
        - add one to the animal's count
        - output message that one animal has been added
        
    Extensions:
        - what if the exhibit doesn't exist?
        - what if the animal doesn't exist?

"""

"""remove_animal_from_exhibit function description

    Basic behavior:
        - ask what exhibit the animal lives in
        - ask for the name of the animal
        - subtract one from the animal's count
        - output message that one animal has been removed
        
    Extensions:
        - what if the exhibit doesn't exist?
        - what if the animal doesn't exist?
        - what happens if the animal's count drops to 0?
"""

"""remove_exhibit function description

    Basic behavior:
        - ask what exhibit to remove
        - remove exhibit from the zoo
        
    Extensions:
        - what if the exhibit doesn't exist?
"""

"""display_animals function description

    Basic behavior:
        - display all animals in the zoo by name
        
    Extensions:
        - do you want to alphabetize the list?
        - do you list by exhibit or just all animals?
"""

"""display_exhibits function description

    Basic behavior:
        - list all exhibits in the zoo
        
    Extensions:
        - do you want to alphabetize the list?
"""

"""display_animals_in_exhibit function description

    Basic behavior:
        - ask what exhibit to display
        - list the animals in that exhibit with counts of how many
        
    Extensions:
        - what if the exhibit doesn't exist?
        - do you want to alphabetize the list?
"""