for i in range(5):
    stock = int(input('enter product stock:'))
    requested = int(input('enter requested count:'))
    if requested <= 0:
        print('invalid order')
        continue
    if stock >= requested:
        stock = stock - requested
        print('order approved')
    print('remaining stock:', stock)
else:
    print('order rejected')