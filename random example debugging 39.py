food_to_pick = input().split()
food_to_avoid = input().split()
  
print("Food on menu:", end=" ")
for food in food_to_pick:
    print(food, end=" ")
print()

print("Food allergies:", end=" ")
for food in food_to_avoid:
    print(food, end=" ")
print()

for food in food_to_pick[:]:
    if food in food_to_avoid:
        print(f'{food} avoided')
        food_to_pick.remove(food)

print("Safe to eat:", end=" ")
for food in food_to_pick:
    print(food, end=" ")
print()