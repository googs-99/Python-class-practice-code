# Read input and split input into tokens
tokens = input().split()

raw_list = []
for token in tokens:
    raw_list.append(int(token))

print(f"Raw samples: {raw_list}")

flagged_count = 0
pos = 0
flagged = False
for pos, things in enumerate(raw_list):
    if things >= 55:
        flagged_count += 1
        
        flagged = True
        if flagged:
            flagged = "flagged"
        print(f'Sample {pos} is {flagged}')
    else:
        flagged = "passed"
        
        print(f'Sample {pos} is {flagged}')
    pos += 1
print(f"Total flagged samples: {flagged_count}")