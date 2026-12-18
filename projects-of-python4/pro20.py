for i in range(8):
    amount = int(input('enter transaction amount:'))
    foreign = int(input('is foreign transaction? 1=yes 0=no:'))
    if amount <= 0:
        continue
    if amount > 20000000 and foreign == 1:
        print('critical risk')
        break
    elif amount > 10000000 or foreign == 1:
        print('review')
    else:
        print('normal')