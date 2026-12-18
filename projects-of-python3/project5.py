products = ['graphic card' , 'ram' , 'mainboard' , 'cpu' , 'case' , 'fan cpu' , 'hard' ]
name = input("enter a name of product: ")
if name in products:
    print("the product is available")
else:
    print("the product isnt available")