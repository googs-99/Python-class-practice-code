# Implement Requirement 9, shorten_space() function, here

# Implement Requirement 8, replace_punctuation function, here

# Implement Requirement 7, fix_capitalization() function, here
def fix_capitalization(user_input):
    cap =  [i for i in user_input]
    for pos, punc in enumerate(cap):
        if punc == '.' or punc == '!' or punc == '?':
            print(punc)
            print(pos)
            pos += 2
            print(pos)
            
            pos.capitalize()
            print()

    
# Implement Requirement 6, get_num_of_words() function, here
def get_num_of_words(user_input):
    a_list = user_input.split()
    num_words = 0
    for word in a_list:
        num_words += 1
    return num_words
# Implement Requirement 5, get_num_of_non_WS_characters() function, here
def get_num_of_non_WS_characters(user_input):
    
    non_WS = "".join(user_input.split())
    return len(non_WS)
# Implement Requrement 3, execute_menu() function, here
def execute_menu(user_choice, Test):
    if user_choice == "t":
        print("Function received: THIS IS A TEST\n")
   

# Implement Requirement 2, print_menu() function, here
def print_menu():
    
    Menu = {
        "c": "c - Number of non-whitespace characters",
        "w": "w - Number of words",
        "f": "f - Fix capitalization",
        "r": "r - Replace punctuation",
        "s": "s - Shorten spaces",
        "q": "q - Quit"

            }
    formatted = Menu['c'] + '\n' + Menu['w'] + '\n' + Menu['f'] + '\n' + Menu['r'] + '\n' + Menu['s'] + '\n' + Menu['q'] + '\n'
    
    
    return formatted


if __name__ == '__main__':
    # Impelement Requirement 1 Here
    my_require_one = input("Enter a sample text:\n")
    print(f'\nYou entered: {my_require_one}\n')
    

    # Implement Requirement 4, menu looping, here
    Menu = (print_menu())
    print("MENU")
    print(Menu)
    print("Choose an option:")
    inn = input()
    accepted = ["c", "w", "f", "r", "s", "q"]
    while inn in accepted:
        
        if inn not in accepted:   
           inn = input("Choose input in while loop")
            #
            
            
                                                               

            if inn == 'c':
                print(f'Number of non-whitespace characters: {get_num_of_non_WS_characters(my_require_one)}\n')
            elif inn == 'w':
                print(f'Number of words: {get_num_of_words(my_require_one)}')
            elif inn == 'f':
                print(fix_capitalization(my_require_one))
            #elif inn == 'q':
                #print(f'You entered: {my_require_one}')
                
        inn = input("Choose an option:\n")
        
        
