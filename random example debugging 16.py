# Define your function here
def jiffies_to_seconds(num_jiffies):
    seconds = num_jiffies / 100
    return seconds

if __name__ == '__main__':
    # Type your code here. Your code must call the function.


    jiffies = float(input())

    print(f'{jiffies_to_seconds(num_jiffies)}:.3f')