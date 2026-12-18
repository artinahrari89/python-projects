stock = 12
orders = [3 , 4 , 2 , 5 , 1]
for order in orders:
    if order <= stock:
        stock = stock - order
        print('order approved')
        print('ramaining stock:', stock)
    else:
        print('out of stock')
        break

