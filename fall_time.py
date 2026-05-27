import constants
import math

height = int(input("Height in meters: "))

if _name_=="_main_":
    print(f'Earth: {math.sqrt (2 * height / constants.earth_g):.2f} seconds')
    print (f"Mars: {math.sqrt (2 * height / constants.mars_g):.2f} seconds")
    