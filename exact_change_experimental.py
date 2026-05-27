#def pennies(change):

def dollars(change):
    dollars = change // 100
    change_left = change % 100
    return dollars, change_left

def quarters(change_left):
    quarters = change_left // 25
    change_left = change_left % 25
    return quarters, change_left

def dimes(change_left):
    dimes = change_left // 10
    change_left = change_left % 10
    return dimes, change_left

def nickles(change_left):
    nickles = change_left // 5
    change_left = change_left % 5
    return nickles, change_left

def pennies(change_left):
    pennies = change_left // 1
    change_left = change_left % 1
    return pennies

def plurals_and_print(name, count):
    irregulars = {
        "Penny": "Pennies"
        }
    if count == 0:
        return ''
    elif count == 1:
        return f"{count} {name}"
    else:
        plural = irregulars.get(name, name + "s")
        return f"{count} {plural}"


        
    
if __name__ == '__main__':
    change = int(input())
    if change > 0:
    
    
        dollars_count, change_left = dollars(change)
    
        quarters_count, change_left = quarters(change_left)
    
        dimes_count, change_left = dimes(change_left)
    
        nickles_count, change_left = nickles(change_left)
    
        pennies_count = pennies(change_left)
        
        outputs = [
            plurals_and_print("Dollar", dollars_count),
            plurals_and_print("Quarter", quarters_count),
            plurals_and_print("Dime", dimes_count), 
            plurals_and_print("Nickle", nickles_count),
            plurals_and_print("Penny", pennies_count)
            ]
        for line in outputs:
            if line:
                print(line)
        
