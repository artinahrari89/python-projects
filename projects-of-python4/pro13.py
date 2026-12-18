driver_found = False
for i in range(5):
    distance = float(input('enter driver distance:'))
    online = int(input('is driver online? 1 = yes , 0 = no:'))
    rating = float(input('enter driver rating:'))
    if online == 0:
        continue
    if distance > 5:
        continue
    if rating < 4:
        continue
    print('driver selected')
    driver_found = True
    break
if not driver_found:
    print('no suitable driver found')