drivers = ['Ali' , 'Reza' , 'Sara' ,'Amir']
distances = [2 , 8 , 3 , 12]
available = [1 , 1 , 0 , 1]
best_name = None
best_distance = None
for i in range(len(drivers)):
    if available[i] == 1 and distances[i] <= 5:
        if best_name is None or distances[i] < best_distance:
            best_name = drivers[i]
            best_distance = distances[i]
if best_name is None:
    print('no drivers was found')
else:
    print('driver is found:' , best_name)
    print('distance:' , best_distance)