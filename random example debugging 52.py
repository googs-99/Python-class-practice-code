def get_max_int(nums):
    
    #Type your code here. 
    highest = max(nums)
    
    
    return highest
    
    
if __name__ == '__main__':
    #Type your code here.
    the_nums = []
    while True:
        the_in = int(input())
        if the_in < 0:
            break
    
        the_nums.append(the_in)
    get_max_int(the_nums)
    
    
    for vals in the_nums:
        answer = highest - vals
        print(answer)