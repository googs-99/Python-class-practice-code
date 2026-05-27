
num_of_nums = float(input())
data = []
length_of_data = len(data)

while length_of_data < num_of_nums:
    data_vals = float(input())
    
    data.append(data_vals)
    length_of_data += 1
    print(data_vals)
print(data)
print(length_of_data)
maximum = max(data)
print(maximum)
for nums in data:
    adjusted = nums / maximum
    print(adjusted)