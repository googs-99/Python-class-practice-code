def acronym(all_of):
    
    
    chars = [i for i in all_of]
    splitting = all_of.split()
    
   # only_correct_ones = [x for x in all_of if x.isupper() and 
    
    starter_letters = [x for x in all_of if x.isupper()]
    adding_periods = ".".join(starter_letters)
    for word in splitting:
        print(word)
#     print(chars)
#     print(starter_letters)    
#     print(adding_periods)
#     print(only_correct_ones)
    
    
    return adding_periods

if __name__=='__main__':
    full = input()
    end = acronym(full)
    
    print(end)
    
    