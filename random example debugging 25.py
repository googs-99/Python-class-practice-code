# Define your function here.
def swap_values(num1, num2, num3, num4):
    
    return num1, num2, num3, num4

if __name__ == '__main__': 
    # Type your code here. Your code must call the function.

    inp1 = int(input())
    inp2 = int(input())
    inp3 = int(input())
    inp4 = int(input())

    print(*swap_values(num1=inp2,num2=inp1,num3=inp4,num4=inp3))