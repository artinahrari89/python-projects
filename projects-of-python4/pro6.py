daily_limit = 10000000
total = 0
request = [2000000 , 3000000 , 7000000 , 1000000]
for price in request:
    if price <= 0:
        continue
    if total + price > daily_limit:
        print('limit exceeded')
        continue
    total = total + price
    print('transfer approved' , price)
    print('total' , total)
    if total == daily_limit:
        print('daily limit reached')
        break