def acronym(all_of):

    chars = [i for i in all_of]
    splitting = all_of.split()
    upper_maybe = []
    for thing in splitting:
        if thing[0].isupper():
            
            upper_maybe.append(thing[0])
    upper_maybe.append("")
    

        
            
    adding_periods = ".".join(upper_maybe)
    
    return adding_periods

if __name__=='__main__':
    full = input()
    end = acronym(full)
    print(end)
    