contacts = {
    'Dillon Guge' : '14406 Boyd plz.', 
    'Druin Guge' : '123 idk st.'
    }
name_searching = input("Type name to search ")

for person_name in contacts:
    print(person_name)
if person_name == name_searching:
    print("YES", person_name)
else:
    print("NO")
    
print(person_name)

for person in contacts:
    print(person)
    if person == name_searching:
        print("YES", person)
    else:
        print("NO", person)