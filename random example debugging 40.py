def get_num_of_characters(input_str):
    char_num = 0
    for char in input_str:
        char_num += 1

    return char_num


if __name__ == '__main__':
    my_input = input("Enter a sentence or phrase:")
    print(f'You entered:{my_input}')
    num_char = (get_num_of_characters(my_input))
    print(f'Number of characters: {num_char}')
    result = "".join("" if char == " " else char for char in my_input)
    print(f'String with no whitespace: {result}')