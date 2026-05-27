highway_number = int(input())
if highway_number > 0 and highway_number < 100:
    highway_type = "primary"
    if highway_number % 2 == 0:
        highway_direction = "east/west"
    else:
        highway_direction = "north/south"
    print(f'I-{highway_number} is {highway_type}, going {highway_direction}.')
elif highway_number > 99 and highway_number < 1000:
    if highway_number % 100 == 0:
        print(f'{highway_number} is not a valid interstate highway number.')
        if highway_number % 2 == 0:
            highway_direction = "east/west"
        else:
            highway_direction = "north/south"
    else:
        if highway_number % 2 == 0:
            highway_direction = "east/west"
        else:
            highway_direction = "north/south"
        serving_highway = highway_number % 100
        highway_type = "auxiliary"
        print(f'I-{highway_number} is {highway_type}, serving I-{serving_highway}, going {highway_direction}.')


else:

    print(f'{highway_number} is not a valid interstate highway number.')

