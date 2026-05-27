k = int(input())
list_data = []
for elem in input().split():
    list_data.append(int(elem)) # Convert elem to int.
print(list_data[k - 1])