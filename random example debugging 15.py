# Define your function here 
def feet_to_steps(user_feet):
    steps = feet // 2.5
    return int(steps)

if __name__ == '__main__':
    # Type your code here.
    feet = float(input())

    print(feet_to_steps(feet))