a = int(input())
b = int(input())
c = int(input())
d = int(input())
e = int(input())
f = int(input())
def solve(a, b, c, d, e, f):
    for x in range(-10,10):
        for y in range(-10,10):
            if (a * x + b * y == c) and (d * x + e * y == f):
                return(x,y)
    return None
   
solution = solve(a,b,c,d,e,f)



if solution is not None:
    x_val, y_val = solution
    print(f'x = {x_val}, y = {y_val}')
else:
    print("There is no solution")