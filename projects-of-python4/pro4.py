cpu_usage = [45 , 61 , -1 , 70 , 95 , 50]
for cpu in cpu_usage:
    if cpu < 0:
        print('invalid sensor data')
        continue
    if cpu > 90:
        print('critical cpu')
    elif cpu >= 70:
        print('warning')
    else:
        print('normal')
