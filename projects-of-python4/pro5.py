orders = [101 , 102 , 103 , 104 , 105]
statuses = [1 , 1 , -1 , 1 , 1]
for i in range(len(orders)):
    order = orders[i]
    status = statuses[i]
    if status == 0:
        continue
    if status == -1 :
        print('critical system error')
        break
    else:
        print('order processed' , order)
