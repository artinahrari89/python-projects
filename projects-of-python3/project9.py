orders = [250000 , 800000 , 15000000 , 430000 , 22000000]
review_orders = []
normal_orders = []
for amount in orders:
    if amount > 10000000:
        review_orders.append(amount)
    else:
        normal_orders.append(amount)
print('number of review orders:' , len(review_orders))
print('total of amount:' , sum(review_orders))