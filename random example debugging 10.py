def multiply_nums(list_to_modify, num):
    for i, element in enumerate(list_to_modify):
        list_to_modify[i] = element * num
    print(f"Modified list: {list_to_modify}")

items_to_update = [int(x) for x in input().split()]
modifier_num = int(input())


multiply_nums(items_to_update.copy(), modifier_num)
print(f"Original list: {items_to_update}")

#10 8 9 4 1 6 3 7 5
#80