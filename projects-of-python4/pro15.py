approved = 0
rejected = 0
for i in range(10):
    print('product' , i + 1)
    battery_test = int(input('battery test(1=pass , 0=fail , -1=error):'))
    screen_test = int(input('screen test(1=pass , 0=fail , -1=error):'))
    if battery_test == -1 or screen_test == -1:
        print('emergency stop')
        break
    if battery_test == 0 or screen_test == 0:
        print('rejected')
        rejected = rejected + 1
        continue
    if battery_test ==1 and screen_test == 1:
        approved = approved + 1
print('approved products:' , approved)
print('rejected products' , rejected)


