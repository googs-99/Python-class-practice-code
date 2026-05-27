num_athletes = int(input())

athletes_list = []
for i in range(num_athletes):
    athletes_list.append(input())
for athletes, position in enumerate(athletes_list):
    print(athletes, position)