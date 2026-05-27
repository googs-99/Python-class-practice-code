# Define your functions here.
def int_to_reverse_binary(integer_value):
    input_string = []
    
    while integer_value > 0:
        
        integer = integer_value % 2
        input_string.append(str(integer))
        integer_value = integer_value // 2
        
    return "".join(input_string)
def string_reverse(input_string):
    return input_string[::-1]


        
        

        


if __name__ == '__main__':
    # Type your code here. 
    # Your code must call int_to_reverse_binary() to get 
    # the binary string of an integer in a reverse order.
    # Then call string_reverse() to reverse the string
    # returned from int_to_reverse_binary().
    my_bi = int(input())

    normal_binary = int_to_reverse_binary(my_bi)
    reverse_binary = string_reverse(normal_binary)
    print("Reverse binary:", reverse_binary)