# Define your function here.
def max_magnitude(thing1, thing2, thing3):
    if thing1 > thing2 and thing1 > thing3:
        return thing1
    elif thing2 > thing1 and thing2 > thing3:
        return thing2
    else:
        return thing3
    
if __name__ == '__main__':
    # Type your code here.
    in1 = int(input())
    in2 = int(input())
    in3 = int(input())

    print(max_magnitude(in1, in2, in3))
    