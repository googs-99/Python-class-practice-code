data = [[3, 1], [2, 4], [5, 0]]
flat = [x for pair in data for x in pair[::-1]]
flat.sort()
print(flat[:4])
