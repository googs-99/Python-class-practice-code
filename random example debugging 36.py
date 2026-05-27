experimental_data = []
for token in input().split():
	experimental_data.append(int(token))

slice_size = len(experimental_data) // 3
slice_size1 = len(experimental_data) // 3
morning_group = experimental_data[0:slice_size]
slice_size1 = slice_size + slice_size
afternoon_group = experimental_data[]
slice_size2 = slice_size1 + slice_size
evening_group = experimental_data[slice_size2:]

print(f"Number of data in each third: {slice_size}")
print(f"Complete data list: {experimental_data}")
print(f"Morning group: {morning_group}")
print(f"Afternoon group: {afternoon_group}")
print(f"Evening group: {evening_group}")