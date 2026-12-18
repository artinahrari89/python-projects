for i in range(5):
    purchase = int(input('enter purchase amount:'))
    if purchase <= 0:
        continue
    if purchase > 10000000:
        discount = 0.15
    elif purchase > 5000000:
        discount = 0.10
    elif purchase > 1000000:
        discount = 0.05
    else:
        discount = 0
    final_price = purchase - (purchase * discount)  
    print('fianl price' , final_price)
    

