# Read input and split input into tokens
tokens = input().split()

trend_line = []
for token in tokens:
    trend_line.append(int(token))

print(f"Sequence: {trend_line}")

smallest_diff = None
for pos, num in enumerate(trend_line):
    if pos >= 1:
        # Compute neighbor difference
        neighbor_diff = trend_line[pos - 1] - trend_line[pos]
        
        # Output the calculation
        print(f"{trend_line[pos - 1]} - {trend_line[pos]} = {neighbor_diff}")
        
        # Update smallest_diff
        if smallest_diff is None or neighbor_diff < smallest_diff:
            smallest_diff = neighbor_diff
print(f"The smallest difference between two neighboring values is {smallest_diff}")