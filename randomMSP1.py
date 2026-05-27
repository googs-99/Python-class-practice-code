print("Davy's auto shop services")
print("Oil change -- $35")
print("Tire rotation -- $19")
print("Car wash -- $7")
print("Car wax -- $12\n")

# --- Service variables ---
service_option1 = "Oil change"
service_option2 = "Tire rotation"
service_option3 = "Car wash"
service_option4 = "Car wax"
no_service = "-"

# --- Get user input ---
first_serv = input("Select first service:\n")
second_serv = input("Select second service:\n")

# --- Initialize variables for cost ---
total_cost = 0
service1_cost = 0
service2_cost = 0

print("\nDavy's auto shop invoice\n")

# --- FIRST if/elif block: Check the first service ---
if first_serv == service_option1:
    service1_cost = 35
elif first_serv == service_option2:
    service1_cost = 19
elif first_serv == service_option3:
    service1_cost = 7
elif first_serv == service_option4:
    service1_cost = 12
elif first_serv == no_service:
    service1_cost = 0
else:
    print(f"Service 1: '{first_serv}' is not a valid service")

# --- SECOND if/elif block: Check the second service ---
if second_serv == service_option1:
    service2_cost = 35
elif second_serv == service_option2:
    service2_cost = 19
elif second_serv == service_option3:
    service2_cost = 7
elif second_serv == service_option4:
    service2_cost = 12
elif second_serv == no_service:
    service2_cost = 0
else:
    print(f"Service 2: '{second_serv}' is not a valid service")

# --- Display the selected services and their costs ---
if service1_cost > 0:
    print(f"Service 1: {first_serv}, ${service1_cost}")

if service2_cost > 0:
    print(f"Service 2: {second_serv}, ${service2_cost}")

# --- Calculate and print the final total ---
total_cost = service1_cost + service2_cost
print(f"\nTotal: ${total_cost}")