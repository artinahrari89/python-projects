
total_revenue = 0
for i in range(7):
    hours = int(input("Enter parking hours: "))
    if hours <= 0:
        continue
    if hours <= 2:
        cost = 50000
    elif hours <= 5:
        cost = 100000
    else:
        cost = 200000
    print("Parking cost:", cost, "Toman")
    total_revenue += cost
print("Total daily revenue:", total_revenue, "Toman")

