distances = [3 , 8 , 12 , 5 , 20]
busy = [0,1,1,0,1 ]
base_fare = 30000
price_km = 10000
fares = []
for i in range(len(distances)):
    fare = base_fare + distances[i] * price_km
    if busy[i] == 1:
        fare = fare * 1.5
    fares.append(fare)
total = sum(fares)
print('final fares is:' , fares)
print(f'total income: {total}')
