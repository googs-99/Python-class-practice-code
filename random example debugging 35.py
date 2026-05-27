num_lines = int(input())
nums_2d = []
for row_index in range(num_lines):
    row_elements = []
    for x in input().split():
        row_elements.append(int(x))
    nums_2d.append(row_elements)

for row in nums_2d:
    print("-".join(map(str,row)))
