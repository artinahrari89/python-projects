critical_count = 0
for i in range(10):
    cpu = int(input('enter cpu usage percentage:'))
    if cpu < 0 or cpu > 100:
        print('invalid data')
        continue
    if cpu > 90:
        print('critical')
        critical_count = critical_count + 1
    elif cpu >= 70:
        print('warning')
    else:
        print('normal')
    if critical_count == 3:
        print('server emergency')
        break