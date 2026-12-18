distances = [9, 7, 3, 2, 5]
ratings = [4.8, 4.9, 4.3, 3.5, 4.7]
available = [1, 1, 1, 1, 1]
for i in range(len(distances)):
    if available[i] == 0:
        continue
    if distances[i] > 5:
        continue
    if ratings[i] < 4:
        continue
    print('driver selected:' , i + 1)
    print('distance:' , distances[i])
    print('rating' , ratings[i])
    break
else:
    print('no suitable diver found')



