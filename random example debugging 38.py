data_list = []

tokens = input().split()
for token in tokens:
    data_list.append(int(token))

print("Original samples:", end=" ")
for samples in data_list:
    print(samples, end=" ")
print()

for index, value in enumerate(data_list):
    if value >= 50:
        print(f'{value} excluded')
        data_list[index] = None   # mark it instead of deleting

# Now filter out the marked values
data_list = [x for x in data_list if x is not None]

print("Filtered samples:", end=" ")
for samples in data_list:
    print(samples, end=" ")
print()
