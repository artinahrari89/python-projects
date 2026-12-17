price = float(input("enter the price:"))
city = str(input("enter your city:"))
sending = 0
packing = 0
if price >= 3000000:
    sending = 0
elif city == "tehran":
    sending = 80000
else:
    sending = 150000
if price < 500000:
    packing = 30000
total = price + sending + packing
print("your sending price:" , sending)
print("your packing price:" , packing )
print("your total price:" , total)

