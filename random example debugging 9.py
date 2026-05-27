def modify_list(my_list):
    my_list.append(4)

def modify_int(my_int):
    my_int += 1
    print("Inside function:", my_int)

# Mutable
lst = [1, 2, 3]
modify_list(lst)
print("After function (list):", lst)  # Output: [1, 2, 3, 4]

# Immutable
x = 10
modify_int(x)
print("After function (int):", x)     # Output: 10