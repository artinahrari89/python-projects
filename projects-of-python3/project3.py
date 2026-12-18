prices = [1500000 , 1000000 , 450000 , 1800000 , 850000]
for price in prices:
    if price > 1000000:
        final_price = price * 0.9
    else:
        final_price = price
    print("final price" , final_price)


