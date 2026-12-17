weight = float(input("enter the product weight:"))
if weight < 450 or weight > 550:
    print("serious error")
elif 490 <= weight <= 510:
    print("accepted")
elif 480 <= weight < 490 or 510 < weight <= 520:
    print("needs review")
else:
    print("product rejected")





