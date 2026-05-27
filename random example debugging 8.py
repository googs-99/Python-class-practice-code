n = int(input())

while n in range(11,100):
    tens = n // 10
    ones = n % 10
    if tens == ones:
        print(n)
        break
    n -= 1
    print(n)
else:
    print("Input must be 11-99")