# # Define your function here.
# def days_in_feb(user_year):
#     if user_year % 100 == 0:
#         if user_year % 4 == 0:
#             days = 
#     elif user_year % 100 == 0 and user_year % 400 == 0:
#        days = 29
#     else:
#         days = 28
#     return days
# 
# 
# if __name__ == '__main__':
#     # Type your code here. Your code must call the function.
#     the_year = int(input())
#     
#     print(f'{the_year} has {days_in_feb(the_year)} days in Febuary.')
#     
#     
#     
    
    
# 1) The year must be divisible by 4
# 
# 2) If the year is a century year (1700, 1800, etc.), the year must be evenly divisible by 400; therefore, both 1700 and 1800 are not leap years
# 
# Some example leap years are 1600, 1712, and 2016.
def days_in_feb(user_year):
    if (user_year % 400 == 0) or (user_year % 4 == 0 and user_year % 100 != 0):
        return 29
    else:
        return 28
if __name__ == '__main__':
#     Type your code here. Your code must call the function.
    the_year = int(input())
    
    print(f'{the_year} has {days_in_feb(the_year)} days in Febuary.')