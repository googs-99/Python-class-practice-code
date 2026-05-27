# Read input and split input into tokens
tokens = input().split()

pressure_samples = []
for token in tokens:
    pressure_samples.append(int(token))

print(f"All data: {pressure_samples}")
sum_accepted = 0

index = 0
for pos, samples in enumerate(pressure_samples):
    if pos % 2 != 0 and samples < 60:
        index += 1
        sum_accepted += samples
        
        print(f'Index {pos}: value is {samples}')



print(f"Sum of selected elements is: {sum_accepted}")