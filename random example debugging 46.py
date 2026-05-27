favorite_food = {}


while True:
    food_name = input().strip()
    if food_name == "done":
        break
    values = food_name.split()
    favorite_food[values[0]] = values[1]
    continue

print("Favorite food:")
print(favorite_food)