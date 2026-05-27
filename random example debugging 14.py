# Define your function here.
def driving_cost(miles_per_gal, dol_per_gal, miles_driven):
    gas_used = miles_driven / miles_per_gal
    cost = gas_used * dol_per_gal
    return cost 

if __name__ == '__main__':
    # Type your code here.


    miles_per_gal = float(input())
    dol_per_gal = float(input())


    print(f'{driving_cost(miles_per_gal, dol_per_gal, 10):.2f}')
    print(f'{driving_cost(miles_per_gal, dol_per_gal, 50):.2f}')
    print(f'{driving_cost(miles_per_gal, dol_per_gal, 400):.2f}')
    