transaction = [500000 , -200000 , 1500000 , 0 , 3000000]
for price in transaction:
    if price <= 0:
        print('invalid transaction')
        continue
    if price > 2000000:
        print('manual review')
    else:
        print('approved')
