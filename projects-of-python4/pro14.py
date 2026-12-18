daily_total = 0
daily_limit = 10000000
for i in range(5):
    amount = int(input('enter transfer amount:'))
    if amount <= 0:
        print('invalid amount')
        continue
    if daily_total + amount > daily_limit:
        print('transfer rejected')
        continue
    daily_total = daily_total + amount
    print('transfer successful')
    print('daily total:' , daily_total)
    if daily_total == daily_limit:
        print('daily limit reached')
        break
