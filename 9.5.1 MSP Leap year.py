year = int(input())

div4 = year % 4

div100 = year % 100

div400 = year % 400

if div4 == 0:
    leap = (f'{year} - leap year')
else:
    leap = (f'{year} - not a leap year')
if div100 == 0:
    if not div400 == 0:
        leap = (f'{year} - not a leap year')



print(leap)