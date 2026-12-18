products = ['laptop' , 'mouse' , 'keyboard' , 'monitor']
stock = [5 , 20 , 3 , 0]
requested = [2 , 25 , 2 , 1]

successful = []
failed = []
for i in range(len(products)):
    if stock[i] >= requested[i]:
        successful.append(products[i])
        stock[i] -= requested[i]
    else:
        failed.append(products[i])
print('successful requested' , successful)
print('failed requested' , failed)
print('new stocks' , stock)