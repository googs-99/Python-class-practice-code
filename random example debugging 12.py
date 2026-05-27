def laps_to_miles(num_laps):
    laps_to_miles = 0.25 * num_laps
    return laps_to_miles

if __name__ == '__main__':
    laps = float(input())
    laps_to_miles(laps)
    print(laps_to_miles(laps))
    
    