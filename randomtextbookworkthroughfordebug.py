first_val = int(input())
second_val = int(input())

count = 0
i = 0
while i <= first_val:
    j = 0
    while range(first_val, second_val):
        count += 1
        j += 1
    i += 1

print(f"Inner loop ran {count} times")