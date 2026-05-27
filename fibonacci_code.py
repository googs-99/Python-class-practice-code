def fibonacci(n):
    sequence = [0,1]
    if n < 0:
        return -1
    else:
        while len(sequence) < n + 1:
            next_num = sequence[-1] + sequence[-2]
            sequence.append(next_num)
            print(sequence[-1])
        return sequence[n]  
if __name__ == '__main__':
    start_num = int(input())
    print(f'fibonacci({start_num}) is {fibonacci(start_num)}')
    