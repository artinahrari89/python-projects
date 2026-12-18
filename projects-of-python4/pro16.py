late = 0
on_time = 0
for i in range(6):
    print('package', i + 1)
    delivery_days = int(input('enter delivery days:'))
    if delivery_days < 0:
        print('invalid data')
        continue
    if delivery_days > 3:
        print('late')
        late = late + 1
    else:
        print('on time')
        on_time = on_time + 1
    print('late packages:' ,late)
    print('on time packages:' , on_time) 

